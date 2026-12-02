import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(ROOT / 'domain.py'), *args],
        capture_output=True, text=True, check=False,
    )


class DomainTests(unittest.TestCase):
    def test_unicode_and_whitespace(self):
        result = run_cli('  BÜCHER.Example  ')
        self.assertEqual((result.returncode, result.stdout), (0, 'xn--bcher-kva.example\n'))

    def test_decomposed_unicode(self):
        result = run_cli('BU\u0308CHER.Example')
        self.assertEqual((result.returncode, result.stdout), (0, 'xn--bcher-kva.example\n'))

    def test_invalid_domains(self):
        for value in ('', 'bad label.example', 'example.com.', 'example.com。'):
            with self.subTest(value=value):
                result = run_cli(value)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, '')

    def test_version(self):
        result = run_cli('--version')
        self.assertEqual((result.returncode, result.stdout), (0, '0.1.0\n'))
