"""Offline checks of the rife-interpolate launcher: pins, consent and frame math."""
import importlib.util
import io
import json
import os
import tempfile
import unittest
from unittest import mock
from contextlib import redirect_stdout
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins/rife-interpolate'
spec = importlib.util.spec_from_file_location('rife', PLUGIN / 'skills/rife-interpolate/scripts/rife.py')
rife = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rife)


class RifeLauncherTest(unittest.TestCase):
    def test_pins_match_upstream_note_and_review(self):
        upstream = (PLUGIN / 'UPSTREAM.md').read_text()
        review = (ROOT / 'reviews/rife-interpolate.md').read_text()
        self.assertIn(rife.COMMIT, upstream)
        self.assertIn('Commit: ' + rife.COMMIT, review)
        for asset in rife.ASSETS.values():
            self.assertRegex(asset['sha256'], r'^[0-9a-f]{64}$')
            self.assertIn(asset['sha256'], upstream)
            self.assertIn(asset['sha256'], review)

    def test_install_needs_yes_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ['FRAMECORE_RIFE_HOME'] = tmp
            try:
                args = type('A', (), {'yes': False, 'models': None})()
                out = io.StringIO()
                with redirect_stdout(out):
                    code = rife.cmd_install(args)
            finally:
                del os.environ['FRAMECORE_RIFE_HOME']
            self.assertEqual(code, 4)
            self.assertEqual(json.loads(out.getvalue())['status'], 'needs_consent')
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_target_frames_keep_duration(self):
        self.assertEqual(rife.target_frames(48, Fraction(24), fps=60), 120)
        self.assertEqual(rife.target_frames(30, Fraction(30000, 1001), fps=60), 60)
        self.assertEqual(rife.target_frames(10, Fraction(24), factor=4), 40)
        self.assertEqual(rife.target_frames(10, Fraction(24)), 20)

    def test_lower_or_equal_rates_stop_before_extracting_any_frames(self):
        for rate in (30, 60, 0, -1):
            with self.subTest(rate=rate), self.assertRaises(ValueError):
                rife.target_frames(120, Fraction(60), fps=rate)
        model = rife.DEFAULT_MODELS[0]
        with mock.patch.object(rife, 'read_receipt', return_value={'models': [model]}), \
             mock.patch.object(rife, 'vulkan_ready', return_value=True), mock.patch.object(rife.shutil, 'which', return_value='tool'), \
             mock.patch.object(rife, 'probe', return_value=(Fraction(60), 160, 90, True)), mock.patch.object(rife.tempfile, 'mkdtemp') as work:
            for rate in ('30', '60/1'):
                log = io.StringIO()
                with mock.patch('sys.argv', ['rife', 'run', 'in.mp4', 'out.mp4', '--fps', rate]), redirect_stdout(log):
                    self.assertEqual(rife.main(), 2)
                self.assertIn('higher', json.loads(log.getvalue())['reason'])
            work.assert_not_called()

    def test_exact_fraction_reaches_the_encoder_rate_calculation(self):
        with mock.patch('sys.argv', ['rife', 'run', 'in.mp4', 'out.mp4', '--fps', '60000/1001']), \
             mock.patch.object(rife, 'cmd_run') as run:
            rife.main()
        fps = run.call_args.args[0].fps
        self.assertEqual(fps, Fraction(60000, 1001))
        self.assertFalse(rife.ratio_needs_v4(Fraction(30000, 1001), fps))
        self.assertEqual(rife.target_frames(30000, Fraction(30000, 1001), fps=fps), 60000)

    def test_only_power_of_two_multiples_work_without_v4(self):
        self.assertTrue(rife.ratio_needs_v4(Fraction(24), 60))
        self.assertTrue(rife.ratio_needs_v4(Fraction(30), 90))
        self.assertFalse(rife.ratio_needs_v4(Fraction(30), 60))
        self.assertFalse(rife.ratio_needs_v4(Fraction(15), 60))
        self.assertFalse(rife.ratio_needs_v4(Fraction(24)))

    def test_never_uses_the_broken_cpu_switch(self):
        source = (PLUGIN / 'skills/rife-interpolate/scripts/rife.py').read_text()
        self.assertNotIn('"-g", "-1"', source)
        self.assertEqual(source.count('["ffmpeg", "-nostdin"'), source.count('["ffmpeg"'))

    def test_extract_works_with_current_ffmpeg(self):
        # ffmpeg 8 and later reject -vsync; -fps_mode exists since 5.1.
        source = (PLUGIN / 'skills/rife-interpolate/scripts/rife.py').read_text()
        self.assertNotIn('"-vsync"', source)
        self.assertIn('"-fps_mode", "passthrough"', source)

    def test_model_names_cannot_escape_the_cache(self):
        with self.assertRaises(SystemExit), redirect_stdout(io.StringIO()):
            rife.parse_models('../etc')


if __name__ == '__main__':
    unittest.main()
