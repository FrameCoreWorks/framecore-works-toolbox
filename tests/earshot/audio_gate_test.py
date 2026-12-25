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

    def test_nonfinite_master_levels_cannot_pass(self):
        for field in ('integrated_lufs', 'true_peak_db'):
            reading = {'integrated_lufs': -14, 'true_peak_db': -2, field: float('nan')}
            self.assertEqual(gate.master_verdict(reading, -14, 1, -1)['verdict'], 'FAIL')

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
