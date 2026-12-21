import json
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

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        result = subprocess.run(
            [sys.executable, SCRIPT, *['nan']], input='1s a.service',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['-1']], input='1s a.service',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')
        self.check(['0.5'], '500us a.service', '0.5 ms a.service')

    def test_json_lines(self):
        args = ['--jsonl', '150']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='149ms x.service\n1.5s test.service',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'unit': 'test.service', 'milliseconds': 1500}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['100'], '1min 2s foo\n25ms bar', '62000 ms foo')
        self.check(['5'], 'bad foo\n4ms bar', '')

if __name__ == '__main__':
    unittest.main()
