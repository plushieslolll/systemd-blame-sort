import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('systemd-blame-sort.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_regression(self):
        self.check([], '16min 40.001s slow.service\n150us fast.service',
                   '1000001 ms slow.service\n0.15 ms fast.service')

    def test_examples(self):
        self.check(['100'], '1min 2s foo\n25ms bar', '62000 ms foo')
        self.check(['5'], 'bad foo\n4ms bar', '')

if __name__ == '__main__':
    unittest.main()
