"""Content tests for repo templates (REQ-F08 and later document features)."""
import fnmatch
import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*parts):
    with open(os.path.join(REPO, *parts), encoding="utf-8") as fh:
        return fh.read()


def playbook_reviewer_bullets():
    text = read("docs", "PLAYBOOK.md")
    block = text.split("**Reviewer checklist**", 1)[1].split("\n4. ", 1)[0]
    return [l.strip()[2:] for l in block.splitlines() if l.strip().startswith("- ")]


# PLAYBOOK §7a.3 bullet (start) -> phrase that must appear in a PR-template checkbox
MAPPING = {
    "Subject is in an open lane": "Subject is in an open lane",
    "No customer, partner, foundry": "No customer, partner, foundry or project names",
    "No content copied": "No content copied from documents the author did not write",
    "Example inputs are synthetic": "Example inputs are synthetic and their source is stated",
    "No hostnames, paths": "No hostnames, paths, IPs, usernames, emails, tickets or license-server details",
    "No credentials, tokens": "No credentials, tokens or keys, even fake-looking ones",
    "Capability fields match": "Capability fields match the body and obey the capability rule",
    "No instruction from the": "No instruction from the \"instructions are code\" list",
    "The skill does not direct": "The skill does not direct the agent to data the user's AI tool is not approved for",
    "I read every file": "I read every file in the skill folder, not just the diff",
}


class TestPrTemplate(unittest.TestCase):
    def setUp(self):
        self.t = read(".github", "pull_request_template.md")
        self.boxes = [l for l in self.t.splitlines() if l.startswith("- [ ] ")]

    def test_every_playbook_reviewer_item_has_a_checkbox(self):
        bullets = playbook_reviewer_bullets()
        self.assertEqual(len(bullets), len(MAPPING), "PLAYBOOK §7a.3 changed: update the PR template and MAPPING")
        for b in bullets:
            key = next((k for k in MAPPING if b.startswith(k)), None)
            self.assertIsNotNone(key, "no mapping for PLAYBOOK bullet: " + b)
            self.assertTrue(any(MAPPING[key] in box for box in self.boxes), MAPPING[key])

    def test_blocking_rule_and_reviewer_runs_gate_from_main(self):
        self.assertIn('any "no" or "unsure" blocks the merge', self.t)
        self.assertTrue(any("from `origin/main` against this pull request's head" in b for b in self.boxes))
        self.assertTrue(any("Every lint FLAG is explained" in b for b in self.boxes))
        self.assertTrue(any("security contact" in b for b in self.boxes))

    def test_author_checks(self):
        for phrase in ["skillbook.py lint` exits 0", "catalog --check` exits 0", "`verified_tool`, `verified_model`, `verified_date`"]:
            self.assertTrue(any(phrase in b for b in self.boxes), phrase)

    def test_playbook_says_gate_runs_from_main(self):
        self.assertIn("from `origin/main` against the PR head", read("docs", "PLAYBOOK.md"))


class TestCodeowners(unittest.TestCase):
    def setUp(self):
        self.rules = []
        for line in read(".github", "CODEOWNERS").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                pattern, *owners = line.split()
                self.rules.append((pattern, owners))

    def owners_for(self, path):
        """GitHub semantics: the last matching rule wins."""
        hit = None
        for pattern, owners in self.rules:
            p = pattern.lstrip("/")
            if pattern == "*" or fnmatch.fnmatch(path, p + "*") or fnmatch.fnmatch(path, p):
                hit = (pattern, owners)
        return hit

    def test_rules_have_owners(self):
        self.assertTrue(self.rules)
        for pattern, owners in self.rules:
            self.assertTrue(owners and all(re.fullmatch(r"@[A-Za-z0-9-]+(/[A-Za-z0-9-]+)?", o) for o in owners), pattern)

    def test_protected_paths(self):
        self.assertEqual(self.owners_for("README.md")[0], "*")
        self.assertEqual(self.owners_for("scripts/skillbook.py")[0], "/scripts/")
        self.assertEqual(self.owners_for("tests/test_lint.py")[0], "/tests/")
        self.assertEqual(self.owners_for("tooling/gen_hidden_ranges.py")[0], "/tooling/")
        self.assertEqual(self.owners_for("skills/x/scripts/run.py")[0], "/skills/*/scripts/")
        self.assertEqual(self.owners_for("skills/x/SKILL.md")[0], "*")


if __name__ == "__main__":
    unittest.main()
