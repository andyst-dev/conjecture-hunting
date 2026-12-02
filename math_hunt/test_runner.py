"""End-to-end checks for a custom target, output integrity and failure handling."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = """statement = 'Fixture: n < 3'
source = 'runner regression test'
scope = 'positive integers through the bound'
def controls(): assert 1 < 3
def samples(through): return range(1, through+1)
def violation(n): return {'n': n} if n >= 3 else None
"""


class RunnerTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.target = Path(tmp.name) / 'target.py'
        self.report = Path(tmp.name) / 'out.jsonl'
        self.target.write_text(FIXTURE)

    def cli(self, command, *extra):
        return subprocess.run([sys.executable, '-m', 'math_hunt', command,
                               str(self.target), str(self.report), *extra],
                              cwd=ROOT, capture_output=True, text=True)

    def test_replay_and_immutable_output(self):
        self.assertEqual(self.cli('run','--through','4').returncode, 0)
        original = self.report.read_text()
        rows = list(map(json.loads, original.splitlines()))
        self.assertEqual([r['sample'] for r in rows if r['type']=='candidate'], [3,4])
        self.assertEqual(self.cli('replay').returncode, 0)
        self.assertNotEqual(self.cli('run','--through','3').returncode, 0)
        self.assertEqual(self.report.read_text(), original)
        for damaged in [original.replace('"n": 3','"n": 0'), original.rsplit('\n',2)[0], original+'{}\n']:
            self.report.write_text(damaged)
            self.assertNotEqual(self.cli('replay').returncode, 0)

    def test_failed_runs_never_publish(self):
        for broken in ['def controls(): raise ValueError("bad control")',
                       'def samples(through): return []',
                       'def violation(n): return True',
                       'def samples(through):\n    yield 3\n    raise ArithmeticError("interrupted")']:
            self.target.write_text(FIXTURE + '\n' + broken)
            self.assertNotEqual(self.cli('run','--through','4').returncode, 0)
            self.assertEqual(list(self.target.parent.iterdir()), [self.target])
