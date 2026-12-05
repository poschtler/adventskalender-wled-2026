"""Tests ohne angeschlossene Hardware: keine echten Schreibvorgänge."""
import importlib.util
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace

spec = importlib.util.spec_from_file_location('flasher', Path(__file__).with_name('wled-flashen.py'))
f = importlib.util.module_from_spec(spec)
spec.loader.exec_module(f)
GOOD = 'Chip type: ESP32-C3 (QFN32)\nDetected flash size: 4MB\nMAC: 01:23:45:67:89:ab'

class FlasherTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.image = Path(self.tmp.name) / 'master.bin'
        self.image.write_bytes(bytes(4 * 1024 * 1024))
        self.profile = {'image': str(self.image), 'sha256': hashlib.sha256(self.image.read_bytes()).hexdigest()}

    def test_only_c3_with_4mb(self):
        self.assertEqual(f.hardware_from_output(GOOD), '01:23:45:67:89:ab')
        for bad in [GOOD.replace('ESP32-C3', 'ESP32-S3'), GOOD.replace('4MB', '8MB'), '']:
            self.assertIsNone(f.hardware_from_output(bad))

    def test_bad_image_rejected(self):
        self.assertEqual(f.verified_image(self.profile), self.image)
        with self.assertRaises(ValueError):
            f.verified_image({**self.profile, 'sha256': 'f' * 64})
        self.image.write_bytes(b'OTA firmware')
        with self.assertRaises(ValueError):
            f.verified_image(self.profile)

    def run_session(self, output=GOOD, protected=(), answers=('', 'q'), results=(0, 0)):
        config = Path(self.tmp.name) / 'config.json'
        config.write_text(json.dumps({'profiles': {'1': self.profile}, 'protected_macs': list(protected)}))
        calls = []
        codes = iter(results)
        def execute(args, **kwargs):
            calls.append(args)
            if 'flash-id' in args:
                return SimpleNamespace(returncode=0, stdout=output, stderr='')
            return SimpleNamespace(returncode=next(codes))
        with patch.object(f.shutil, 'which', return_value='mock-esptool'), patch.object(f.glob, 'glob', return_value=['/dev/cu.usbmodem-test']), patch.object(f.subprocess, 'run', side_effect=execute), patch('builtins.input', side_effect=answers), patch('builtins.print'):
            f.main(['1', '--config', str(config)])
        return calls

    def test_protected_master_and_wrong_chip_never_written(self):
        for args in [{'protected': ['01:23:45:67:89:ab']}, {'output': GOOD.replace('4MB', '8MB')}]:
            calls = self.run_session(**args)
            self.assertFalse(any('write-flash' in c for c in calls))

    def test_write_verify_then_skip_same_device(self):
        calls = self.run_session(answers=('', '', 'q'))
        self.assertEqual(sum('write-flash' in c for c in calls), 1)
        self.assertEqual(sum('verify-flash' in c for c in calls), 1)

    def test_failed_write_never_marked_finished(self):
        calls = self.run_session(answers=('', '', 'q'), results=(1, 0, 0))
        self.assertEqual(sum('write-flash' in c for c in calls), 2)
        self.assertEqual(sum('verify-flash' in c for c in calls), 1)

if __name__ == '__main__':
    unittest.main()
