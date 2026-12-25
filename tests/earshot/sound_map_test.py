"""The sound map: kinds of sound, faults with evidence, a reference, and sounds against the picture. Generated audio."""
import array
import hashlib
import json
import math
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import wave

SCRIPTS = Path(__file__).resolve().parents[2] / 'plugins/toolbox/capabilities/earshot/scripts'
sys.path.insert(0, str(SCRIPTS))
import sound_map as sm  # noqa: E402

RATE = 16000
# FrameCut owns music_map.py (0.4.0, commit 4e600d5). Change it there first, then copy it here and update this hash.
SHARED = '5382a7b818fe0f0a870edc76d854dcf7abdb7ff18cc4a9e02f613eed7e033e4a'


def voice(seconds, seed=1, level=.35):
    """A stand-in for speech: a gliding buzz in syllables, with a pause after every few of them."""
    r, out, phase = random.Random(seed), array.array('f', [0]) * int(seconds * RATE), 0.0
    at = .2
    while at < seconds - 1:
        for _ in range(r.randint(3, 7)):
            length, low, high, tone = r.uniform(.12, .22), r.uniform(95, 125), r.uniform(125, 180), r.uniform(400, 900)
            first, n = int(at * RATE), int(length * RATE)
            for i in range(min(n, len(out) - first)):
                part = i / n
                phase += (low + (high - low) * part) / RATE
                buzz = sum(math.sin(2 * math.pi * phase * k) / (1 + abs(k * 130 - tone) / 200) for k in range(1, 14))
                out[first + i] = level * .3 * buzz * math.sin(math.pi * part) ** .5
            at += length + r.uniform(.01, .05)
        at += r.uniform(.3, .6)
    return out


def song(seconds, level=.5):
    """Held chords with a kick on every half second."""
    out = array.array('f', [0]) * int(seconds * RATE)
    for i in range(len(out)):
        t = i / RATE
        chord = ((220, 330, 554.4), (196, 293.7, 493.9), (174.6, 261.6, 440), (196, 293.7, 587.3))[int(t / 2) % 4]
        since = t % .5
        out[i] = level * (.13 * sum(math.sin(2 * math.pi * f * t) for f in chord) + .6 * math.sin(2 * math.pi * 55 * since) * math.exp(-since * 18))
    return out


def noise(seconds, level, seed=2):
    r = random.Random(seed)
    return array.array('f', (r.gauss(0, level) for _ in range(int(seconds * RATE))))


def add(*tracks):
    return array.array('f', (sum(v) for v in zip(*tracks)))


class Spectra(unittest.TestCase):
    def test_pairs_partial_batches_and_no_numpy(self):
        signal = noise(10, .1)
        for length in (0, sm.SIZE, sm.SIZE + sm.HOP, sm.SIZE + sm.HOP + 1, sm.SIZE + 3 * sm.HOP, len(signal)):
            x = signal[:length]
            with mock.patch.dict(sys.modules, numpy=None):
                expected = sm.spectra(x)
            self.assertEqual(len(expected), len(range(0, length - sm.SIZE, sm.HOP)) // 2 * 2)
            actual = sm.spectra(x)
            self.assertEqual(len(actual), len(expected))
            for a, b in zip(actual, expected):
                self.assertEqual(len(a), sm.SIZE // 2)
                self.assertLess(max(abs(x - y) for x, y in zip(a, b)), 1e-9)


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'needs FFmpeg')
class SoundMap(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.speech = voice(16)

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def save(self, name, *channels):
        path = self.folder / name
        with wave.open(str(path), 'wb') as w:
            w.setnchannels(len(channels)), w.setsampwidth(2), w.setframerate(RATE)
            flat = (max(-32767, min(32767, int(32767 * v))) for frame in zip(*channels) for v in frame)
            w.writeframes(array.array('h', flat).tobytes())
        return path

    def faults(self, *channels):
        found = sm.sound_map(self.save('take.wav', *channels), 'never')
        return found, {f['id']: f for f in found['problems']}

    def test_the_music_map_is_frame_cuts_own_file(self):
        self.assertEqual(hashlib.sha256((SCRIPTS / 'music_map.py').read_bytes()).hexdigest(), SHARED)

    def test_coverage_and_end_are_distinct(self):
        path = self.save('song.wav', song(5))
        cues = [{'t': t} for t in (2, 3.5, 6)]
        report = sm.check_cues(path, cues, max_seconds=2)
        self.assertEqual(report['analyzed_seconds'], 2)
        self.assertEqual([row['status'] for row in report['cues']], ['outside_coverage', 'outside_coverage', 'after_the_end'])
        with mock.patch.object(sm, 'probe', return_value={'duration_s': 0}):
            self.assertEqual(sm.check_cues(path, cues, max_seconds=2)['cues'][1]['status'], 'unknown_duration')
        result = subprocess.run([sys.executable, str(SCRIPTS / 'sound_map.py'), 'cues', str(path),
                                 '--cues', '3.5', '--max-seconds', '5', '--json'], check=True, capture_output=True)
        self.assertEqual(json.loads(result.stdout)['cues'][0]['status'], 'on')

    def test_voice_then_silence_then_music(self):
        track = self.speech + array.array('f', [0]) * (3 * RATE) + song(16)
        found = sm.sound_map(self.save('mixed.wav', track))
        self.assertEqual(found['schema'], 'framecore-sound-map/1')
        order = [k['kind'] for k in found['kinds'] if k['end'] - k['start'] > 2]
        self.assertEqual(order, ['voice', 'silence', 'music'])
        gap = next(k for k in found['kinds'] if k['kind'] == 'silence' and k['end'] - k['start'] > 2)
        self.assertAlmostEqual(gap['end'], 19, delta=.1)
        self.assertTrue(all(k['confidence'] in ('clear', 'likely', 'uncertain') for k in found['kinds'] if k['kind'] != 'silence'))
        self.assertEqual(found['music']['schema'], 'framecore-music-map/1')

    def test_noise_is_neither_voice_nor_music(self):
        found = sm.sound_map(self.save('rain.wav', noise(8, .05)))
        self.assertEqual(found['summary'], {'noise': 1.0})
        self.assertIsNone(found['music'])
        self.assertIsNone(found['noise'])

    def test_a_clean_voice_has_no_faults(self):
        found, faults = self.faults(add(self.speech, noise(16, .0004)))
        self.assertEqual(faults, {})
        self.assertGreater(found['noise']['voice_over_noise_db'], 30)

    def test_noise_under_a_voice_gets_a_measured_repair(self):
        _, faults = self.faults(add(self.speech, noise(16, .012)))
        self.assertIn('noise', faults)
        self.assertIn(faults['noise']['severity'], ('medium', 'high'))
        self.assertRegex(faults['noise']['ffmpeg'], r'^afftdn=nr=\d+:nf=-\d+$')

    def test_clipping_is_found_after_it_was_turned_down(self):
        _, faults = self.faults(array.array('f', (.3 * max(-1, min(1, 6 * v)) for v in self.speech)))
        self.assertIn('clipping', faults)
        self.assertTrue(faults['clipping']['where'])

    def test_mains_hum_and_its_notches(self):
        hum = array.array('f', (sum(a * math.sin(2 * math.pi * 50 * k * i / RATE) for k, a in ((1, .008), (2, .006), (3, .004))) for i in range(16 * RATE)))
        found, faults = self.faults(add(self.speech, hum))
        self.assertIn('bandreject=f=50', faults['hum']['ffmpeg'])
        self.assertEqual(found['kinds'][0]['kind'], 'voice')

    def test_every_repair_is_a_filter_ffmpeg_accepts(self):
        hum = array.array('f', (.02 * math.sin(2 * math.pi * 60 * i / RATE) + .02 * math.sin(2 * math.pi * 120 * i / RATE) for i in range(16 * RATE)))
        left = add(array.array('f', (max(-.2, min(.2, 3 * v)) for v in self.speech)), hum, noise(16, .01))
        path = self.save('bad.wav', left, array.array('f', (-v for v in left)))
        found = sm.sound_map(path, 'never')
        self.assertLessEqual({'clipping', 'hum', 'out_of_phase'}, {f['id'] for f in found['problems']})
        for f in found['problems']:
            if 'ffmpeg' in f:
                sm.run(path, '-af', f['ffmpeg'], '-t', '1', '-f', 'null', '-')

    def test_holes_in_running_sound(self):
        track = song(8)
        for at in (2.1, 5.3):
            track[int(at * RATE):int((at + .03) * RATE)] = array.array('f', [0]) * int(.03 * RATE)
        _, faults = self.faults(track)
        self.assertEqual([round(a, 1) for a, _ in faults['dropouts']['where']], [2.1, 5.3])

    def test_one_microphone_on_a_stereo_track(self):
        _, faults = self.faults(self.speech, array.array('f', [0]) * len(self.speech))
        self.assertEqual(faults['one_sided']['ffmpeg'], 'pan=stereo|c0=c0|c1=c0')

    def test_silent_short_long_and_missing_files(self):
        self.assertIn('silent', sm.sound_map(self.save('none.wav', array.array('f', [0]) * RATE * 4))['warnings'][0])
        self.assertTrue(any(w.startswith('too_short') for w in sm.sound_map(self.save('hit.wav', song(1)))['warnings']))
        cut = sm.sound_map(self.save('long.wav', song(9)), 'never', 6)
        self.assertTrue(cut['warnings'][0].startswith('partial'))
        self.assertEqual(sm.main(['map', str(self.folder / 'gone.wav')]), 1)

    def test_hits_are_on_time(self):
        found = sm.find_hits(sm.band_levels(self.save('song.wav', song(6)), 60))
        for beat in range(1, 11):
            self.assertLess(min(abs(h['t'] - beat * .5) for h in found), .02)

    def test_reference_names_what_differs(self):
        plain = self.save('ref.wav', add(song(6), noise(6, .02)))
        bright = self.folder / 'bright.wav'
        sm.run(plain, '-af', 'treble=g=9:f=4000,volume=-6dB', str(bright))
        found = sm.compare(bright, plain)
        self.assertGreater(found['tone_difference_db']['presence'], 2.5)
        self.assertRegex(found['ffmpeg_start'], r'equalizer=f=\d+:.*g=-')
        self.assertEqual(sm.compare(plain, plain)['advice'], [])

    def test_cues_on_late_and_without_a_hit(self):
        track = array.array('f', [0]) * (6 * RATE)
        hit = array.array('f', (.8 * math.sin(2 * math.pi * 180 * i / RATE) * math.exp(-i / 1500) for i in range(6000)))
        for at in (1.0, 2.1):
            track[int(at * RATE):int(at * RATE) + len(hit)] = hit
        cues, fps = sm.read_cues('{"fps": 30, "events": [{"f": 30, "id": "logo"}, {"t": 2.0}, {"t": 4.0}]}')
        found = sm.check_cues(self.save('film.wav', track), cues, fps)
        self.assertEqual([r['status'] for r in found['cues']], ['on', 'late', 'no_hit'])
        self.assertAlmostEqual(found['cues'][1]['offset_ms'], 100, delta=12)
        with self.assertRaisesRegex(sm.SoundMapError, 'fps'):
            sm.read_cues('[{"f": 30}]')

    def test_effect_tail_and_cover(self):
        n = int(1.5 * RATE)
        ring = array.array('f', [0]) * 1600 + array.array('f', (.5 * math.sin(2 * math.pi * 700 * i / RATE) * math.exp(-i / 6000) for i in range(n)))
        path = self.save('ring.wav', ring)
        fits = sm.check_effect(path, 3.0)
        self.assertEqual((fits['shape'], fits['verdict']), ('hit', 'fits'))
        self.assertAlmostEqual(fits['place_at_s'], 2.9, delta=.012)
        long = sm.check_effect(path, 3.0, 3.4)
        self.assertTrue(long['findings'][0].startswith('tail_too_long'))
        covered = sm.check_effect(path, 3.0, None, self.save('bed.wav', noise(6, .8)))
        self.assertTrue(covered['findings'][0].startswith('covered'))

    def test_the_command_writes_the_map(self):
        out = self.folder / 'map.json'
        done = subprocess.run([sys.executable, str(SCRIPTS / 'sound_map.py'), 'map', str(self.save('v.wav', self.speech)), '--out', str(out)], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(out.read_text())['file']['name'], 'v.wav')
        self.assertIn('voice', done.stdout)


if __name__ == '__main__':
    unittest.main()
