"""Mutation qualification for REQ-F05 (contract item 7).

For each finding code, the mutant drops every emit of that code. The directed, pattern,
hidden, platform-fake and sample test classes run in a nested runner; the mutant is
killed only if a test whose name carries the code fails with AssertionError.
Slow (about 2-4 minutes): run with  python -m unittest tests.test_lint_mutation
"""
import io
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_lint as T  # noqa: E402

CLASSES = [T.TestDirected, T.TestPatterns, T.TestPatternVariants, T.TestHidden, T.TestPlatformFakes, T.TestSample]
SLOW = {"test_E_HIDDEN_oracle_all_code_points", "test_E_HIDDEN_property_random", "test_clean_random_texts_have_no_hidden"}


def suite_for(tag):
    loader = unittest.TestLoader()
    s = unittest.TestSuite()
    for cls in CLASSES:
        for name in loader.getTestCaseNames(cls):
            if tag in name and name not in SLOW:
                s.addTest(cls(name))
    return s


class TestMutants(unittest.TestCase):
    def test_every_code_has_a_killing_test(self):
        survivors = []
        real_emit = T.sb.Lint.emit
        for code in sorted(T.EXPECTED_CODES):
            tag = code.replace("-", "_")
            suite = suite_for(tag)
            if suite.countTestCases() == 0:
                survivors.append((code, "no test named for it"))
                continue

            def mutant(self, c, *a, _drop=code, **k):
                if c != _drop:
                    real_emit(self, c, *a, **k)
            with mock.patch.object(T.sb.Lint, "emit", mutant):
                res = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
            if not res.failures:
                survivors.append((code, "%d errors, 0 assertion failures" % len(res.errors)))
        self.assertEqual(survivors, [])


if __name__ == "__main__":
    unittest.main()
