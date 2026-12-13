"""Mutation qualification for REQ-F12 (spec rev 4 amendment 6: six structural mutants).

Each mutant patches one catalog helper; it is killed only if a test whose name carries its tag
fails with AssertionError (not an error). Unmutated, the same tests must pass.
"""
import io
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_catalog as C  # noqa: E402

sb = C.sb
real_collect, real_sort_key = sb.collect, sb.sort_key


def drop_last(root):
    return real_collect(root)[:-1]


def drop_domain(root):
    skills = real_collect(root)
    first = sorted(s["domain"] for s in skills)[:1]
    return [s for s in skills if s["domain"] not in first]


def reversed_names(s):
    return (s["domain"], [-ord(c) for c in s["name"]])


MUTANTS = {
    "DROPSKILL": ("collect", drop_last),
    "DROPDOMAIN": ("collect", drop_domain),
    "SORT": ("sort_key", reversed_names),
    "GATE": ("catalog_gate", lambda root: None),
    "CHECK": ("check_catalog", lambda root, data: True),
    "CFG": ("load_cfg", lambda root: {}),
}
# GATE, CHECK and CFG killers drive the tool through subprocesses for some assertions; the in-process
# path (sb.main) is what the mutant can affect, so those killers also call run()/build() in-process.
CLASSES = [C.TestPage, C.TestRefusals, C.TestCli]


def suite_for(tag):
    loader = unittest.TestLoader()
    s = unittest.TestSuite()
    for cls in CLASSES:
        for name in loader.getTestCaseNames(cls):
            if tag in name:
                s.addTest(cls(name))
    return s


class TestCatalogMutants(unittest.TestCase):
    def test_every_mutant_killed_and_clean_passes(self):
        survivors = []
        for tag, (attr, fn) in MUTANTS.items():
            suite = suite_for(tag)
            self.assertGreater(suite.countTestCases(), 0, tag)
            clean = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite_for(tag))
            self.assertTrue(clean.wasSuccessful(), "%s killers fail without mutation" % tag)
            with mock.patch.object(sb, attr, fn):
                res = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
            if not res.failures:
                survivors.append((tag, len(res.errors)))
        self.assertEqual(survivors, [])


if __name__ == "__main__":
    unittest.main()
