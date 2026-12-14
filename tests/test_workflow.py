"""REQ-F14: the CI workflow equals its reviewed golden copy (regression guard; spec rev 4)."""
import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WF = os.path.join(REPO, ".github", "workflows", "gate.yml")
GOLDEN = os.path.join(REPO, "tests", "golden", "gate.yml")


class TestWorkflow(unittest.TestCase):
    def setUp(self):
        with open(WF, "rb") as fh:
            self.raw = fh.read()
        self.text = self.raw.decode("utf-8").replace("\r\n", "\n")

    def test_equals_reviewed_golden(self):
        with open(GOLDEN, "rb") as fh:
            golden = fh.read().decode("utf-8").replace("\r\n", "\n")
        self.assertEqual(self.text, golden, "gate.yml changed: update tests/golden/gate.yml in the same reviewed PR")

    def test_check_names_contract(self):
        self.assertIn("\n  gate:\n", self.text)
        self.assertIn("\n  tests:\n", self.text)
        self.assertIn("os: [ubuntu-latest, windows-latest]", self.text)

    def test_security_essentials(self):
        self.assertNotIn("pull_request_target", self.text)
        self.assertNotIn("secrets.", self.text)
        self.assertIn("\npermissions:\n  contents: read\n", self.text)
        self.assertEqual(self.text.count("persist-credentials: false"), self.text.count("uses: actions/checkout@"))
        for uses in re.findall(r"uses: (\S+)", self.text):
            self.assertRegex(uses, r"@[0-9a-f]{40}$", uses)
        self.assertIn("python gate/scripts/skillbook.py lint pr", self.text)
        self.assertIn("python gate/scripts/skillbook.py catalog pr --check", self.text)
        for line in self.text.splitlines():
            if line.strip().startswith("run:"):
                self.assertNotIn("${{", line)
