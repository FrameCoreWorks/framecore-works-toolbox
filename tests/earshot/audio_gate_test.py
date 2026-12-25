"""audio_gate.py: sound-effect screen and master loudness gate, measured with ffmpeg on generated audio. No network."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

TOOLBOX = Path(__file__).resolve().parents[2] / 'plugins' / 'toolbox'
spec = importlib.util.spec_from_file_location('toolbox_audio_gate', TOOLBOX / 'capabilities/earshot/scripts/audio_gate.py')
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

HAS_FFMPEG = bool(shutil.which('ffmpeg'))


def make(path, source, af=None, seconds=0.5):
    """Write a 48 kHz mono WAV from an ffmpeg lavfi source."""
    cmd = ['ffmpeg', '-hide_banner', '-nostdin', '-v', 'error', '-y', '-f', 'lavfi', '-i', source, '-t', str(seconds)]
    if af:
        cmd += ['-af', af]
    subprocess.run(cmd + ['-ar', '48000', '-ac', '1', str(path)], check=True)
    return path


def call(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = gate.main(argv)
    return code, out.getvalue(), err.getvalue()


class ParseTest(unittest.TestCase):
    def test_loudnorm_json_is_the_last_block(self):
        log = 'noise\n[Parsed_loudnorm_0 @ 0x1] \n{\n "input_i" : "-20.0",\n "normalization_type" : "dynamic"\n}\n'
        self.assertEqual(gate.parse_loudnorm(log)['normalization_type'], 'dynamic')
        self.assertIsNone(gate.parse_loudnorm('no json here'))

    def test_verdict_flags_are_named(self):
        flags = gate.sfx_flags({'duration_s': 3.0, 'active_s': 2.9, 'low_share': 0.7, 'high_share': 0.5,
                                'true_peak_db': 0.2, 'rms_peak_db': -50.0}, max_len=1.5)
        self.assertEqual(set(flags), {'boomy', 'hissy', 'too_long', 'clipping', 'too_quiet'})
        self.assertEqual(gate.sfx_flags({'duration_s': 0.4, 'active_s': 0.4, 'low_share': 0.1, 'high_share': 0.05,
                                         'true_peak_db': -3.0, 'rms_peak_db': -12.0}, max_len=1.5), [])

    def test_whoosh_names_get_the_short_limit(self):
        self.assertEqual(gate.max_length('whoosh_fast.wav', None), gate.WHOOSH_MAX_S)
        self.assertEqual(gate.max_length('Riser-01.wav', None), gate.WHOOSH_MAX_S)
        self.assertEqual(gate.max_length('door_slam.wav', None), gate.ONESHOT_MAX_S)
        self.assertEqual(gate.max_length('whoosh.wav', 0.8), 0.8)

    def test_duration_and_silence_are_different(self):
        self.assertEqual(gate.active_length('silence_start: 0', 4), 0)
        self.assertIsNone(gate.active_length('', None))
        gap = 'silence_start: 0.1 silence_end: 2.2 '
        self.assertEqual(gate.active_length(gap, 4), 4)
        self.assertEqual(gate.active_length(gap + 'silence_start: 3 silence_end: 4', 4.03, 4), 3)
        self.assertEqual(gate.active_length(gap + 'silence_start: 3 silence_end: 3.998', 4), 4)

    def test_nonfinite_master_levels_cannot_pass(self):
        for field in ('integrated_lufs', 'true_peak_db'):
            reading = {'integrated_lufs': -14, 'true_peak_db': -2, field: float('nan')}
            self.assertEqual(gate.master_verdict(reading, -14, 1, -1)['verdict'], 'FAIL')

    def test_nonfinite_thresholds_cannot_disable_the_gate(self):
        for text in ('nan', 'inf', '-1'):
            with self.assertRaises(SystemExit) as error:
                call(['master', 'unused.wav', '--tolerance', text])
            self.assertEqual(error.exception.code, 2)
        reading = {'integrated_lufs': -42, 'true_peak_db': -20}
        self.assertEqual(gate.master_verdict(reading, -14, float('nan'), -1)['verdict'], 'FAIL')

    def test_master_verdict(self):
        ok = gate.master_verdict({'integrated_lufs': -14.3, 'true_peak_db': -1.2}, target=-14.0, tolerance=1.0, tp_max=-1.0)
        self.assertEqual(ok['verdict'], 'PASS')
        bad = gate.master_verdict({'integrated_lufs': -21.8, 'true_peak_db': 0.4}, target=-14.0, tolerance=1.0, tp_max=-1.0)
        self.assertEqual(bad['verdict'], 'FAIL')
        self.assertEqual({p.split(':')[0] for p in bad['problems']}, {'too_quiet', 'true_peak_over'})


@unittest.skipUnless(HAS_FFMPEG, 'ffmpeg not installed')
class FfmpegTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def test_screen_sorts_clean_boomy_hissy_and_long(self):
        sfx = self.dir / 'sfx'
        sfx.mkdir()
        make(sfx / 'clean_hit.wav', 'sine=frequency=1000', 'volume=-6dB,afade=t=out:st=0.1:d=0.3', 0.4)
        make(sfx / 'boom.wav', 'sine=frequency=50', 'volume=-3dB,afade=t=out:st=0.1:d=0.3', 0.4)
        make(sfx / 'hiss.wav', 'anoisesrc=color=white:amplitude=0.5', 'highpass=f=9000', 0.4)
        make(sfx / 'whoosh_long.wav', 'sine=frequency=800', 'volume=-6dB', 2.5)
        code, out, err = call(['screen', str(sfx), '--json'])
        self.assertEqual(code, 1, err)
        rows = {Path(r['file']).name: r for r in json.loads(out)['sounds']}
        self.assertEqual(rows['clean_hit.wav']['verdict'], 'keep', rows['clean_hit.wav'])
        self.assertIn('boomy', rows['boom.wav']['flags'])
        self.assertIn('hissy', rows['hiss.wav']['flags'])
        self.assertIn('too_long', rows['whoosh_long.wav']['flags'])
        self.assertEqual(rows['boom.wav']['verdict'], 'reject')

    def test_padded_silent_and_short_sounds(self):
        padded = make(self.dir / 'pad.wav', 'sine=d=0.3:r=48000', 'apad', 4)
        silent = make(self.dir / 'empty.wav', 'anullsrc=r=48000:cl=mono', seconds=4)
        tick = make(self.dir / 'tick.wav', 'sine=r=48000', seconds=.02)
        for path, active in ((padded, .3), (silent, 0), (tick, .02)):
            measured = gate.measure_sfx(path)
            self.assertAlmostEqual(measured['active_s'], active, places=3)
            self.assertNotIn('too_long', gate.sfx_flags(measured, 1.2))
        self.assertIn('too_quiet', gate.sfx_flags(gate.measure_sfx(silent), 1.2))

    def test_digital_silence_is_not_a_gain_repair(self):
        silent = make(self.dir / 'empty.wav', 'anullsrc=r=48000:cl=mono', seconds=3)
        quiet = make(self.dir / 'soft.wav', 'sine=r=48000', 'volume=-36dB')
        code, out, err = call(['screen', str(silent), str(quiet), '--json'])
        self.assertEqual(code, 1, err)
        data = json.loads(out, parse_constant=self.fail)
        self.assertEqual([r['verdict'] for r in data['sounds']], ['reject', 'fix_gain'])
        self.assertIn('silent', data['sounds'][0]['flags'])
        self.assertIsNone(data['sounds'][0]['rms_db'])

    def test_split_bands_and_unlabelled_fallback_agree_on_the_first_track(self):
        path = self.dir / 'two.mkv'
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'sine=f=50:r=48000:d=1',
                        '-f', 'lavfi', '-i', 'sine=f=2000:r=48000:d=1', '-map', '0:a', '-map', '1:a', '-ac:a:1', '2',
                        '-disposition:a:0', '0', '-disposition:a:1', 'default', '-c:a', 'pcm_s16le', str(path)], check=True)
        measured = gate.measure_sfx(path)
        self.assertIn('boomy', gate.sfx_flags(measured, 2))
        real = gate.analysis_log
        def unlabelled(path, *args):
            return 'no filter labels' if '-filter_complex' in args else real(path, *args)
        with mock.patch.object(gate, 'analysis_log', side_effect=unlabelled) as calls:
            self.assertEqual(gate.measure_sfx(path), measured)
            self.assertEqual(calls.call_count, 4)

    def test_screen_sets_gain_against_the_bed(self):
        bed = make(self.dir / 'bed.wav', 'sine=frequency=440', 'volume=-20dB', 3.0)
        hit = make(self.dir / 'hit.wav', 'sine=frequency=1000', 'volume=-6dB,afade=t=out:st=0.1:d=0.3', 0.4)
        code, out, err = call(['screen', str(hit), '--bed', str(bed), '--over-bed', '6', '--json'])
        self.assertEqual(code, 0, err)
        report = json.loads(out)
        row = report['sounds'][0]
        # hit RMS peak ~ -9 dBFS, bed RMS ~ -23 dBFS: hit should come down to bed + 6 = -17, so about -8 dB
        self.assertAlmostEqual(row['gain_db'], (report['bed']['rms_db'] + 6) - row['rms_peak_db'], places=1)
        self.assertLess(row['gain_db'], -5)

    def test_screen_optimization_does_not_switch_the_master_track(self):
        path = self.dir / 'master.mkv'
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'sine=f=1000:r=48000:d=4',
                        '-f', 'lavfi', '-i', 'sine=f=500:r=48000:d=4', '-map', '0:a', '-map', '1:a',
                        '-filter:a:0', 'volume=7dB', '-filter:a:1', 'volume=-23dB', '-ac:a:1', '2',
                        '-disposition:a:0', '0', '-disposition:a:1', 'default', '-c:a', 'pcm_s16le', str(path)], check=True)
        code, out, err = call(['master', str(path), '--json'])
        self.assertEqual(code, 1, err)
        self.assertLess(json.loads(out)['integrated_lufs'], -40)

    def test_master_pass_and_fail_with_loudnorm_mode(self):
        loud = make(self.dir / 'loud.wav', 'anoisesrc=color=pink:amplitude=0.3', 'loudnorm=I=-14:TP=-2:linear=false', 12)
        code, out, err = call(['master', str(loud), '--json'])
        report = json.loads(out)
        self.assertIn(report['verdict'], ('PASS', 'FAIL'))
        self.assertIn(report['linear_possible'], (True, False))
        self.assertIn('normalization_type', report['loudnorm'])
        quiet = make(self.dir / 'quiet.wav', 'sine=frequency=440', 'volume=-40dB', 6)
        code, out, err = call(['master', str(quiet), '--json'])
        self.assertEqual(code, 1)
        self.assertIn('too_quiet', ' '.join(json.loads(out)['problems']))

    def test_loudnorm_check_flags_dynamic_fallback(self):
        log = self.dir / 'pass2.log'
        log.write_text('{\n "input_i" : "-30.0",\n "normalization_type" : "dynamic",\n "target_offset" : "0.5"\n}\n')
        code, out, err = call(['loudnorm-check', str(log)])
        self.assertEqual(code, 1)
        self.assertIn('dynamic', out)
        log.write_text('{\n "input_i" : "-14.5",\n "normalization_type" : "linear"\n}\n')
        self.assertEqual(call(['loudnorm-check', str(log)])[0], 0)


if __name__ == '__main__':
    unittest.main()
