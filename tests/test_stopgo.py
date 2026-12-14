"""Tests for `skillbook.py stopgo` (REQ-F21). Contract: .engineering/requirements/F21/spec.md rev 3."""
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SCRIPT = os.path.join(REPO, "scripts", "skillbook.py")
sys.path.insert(0, os.path.join(REPO, "scripts"))
sys.path.insert(0, HERE)
import skillbook as sb  # noqa: E402
from test_measure import HDR, OHDR, PRICES, row  # noqa: E402

CAT_ROOT = os.path.join(HERE, "fixtures", "catalog")  # has skills a-b, a1, ab, c1, d1, d2, d3
PULSE_OK = "week,sent,responses,used_yes\n1,10,6,3\n2,10,6,3\n3,10,6,3\n4,10,6,3\n"
EVID_OK = ("item,value\nnoncoauthor_merged_prs,3\nfindings_reported,0\nfindings_contained_2_days,0\n"
           "findings_reached_outside_pilot,0\nsponsor_accepted,yes\n")


def pass_tasks(skills):
    """Each task: 8 pairs, skill cheaper in all, so PASS; overhead row maps task -> skill."""
    rows, orows = [HDR], [OHDR]
    for i, skill in enumerate(skills):
        task = "t%d" % i
        for p in range(1, 9):
            rows += [row(task, p, "prompt", "1", 1000000), row(task, p, "skill", "2", 0)]
        orows.append("%s,%s,1,10,0" % (task, skill))
    return "\n".join(rows) + "\n", "\n".join(orows) + "\n"


class Set:
    def __init__(self, tc, pulse=PULSE_OK, evidence=EVID_OK, skills=("a-b", "a1", "ab", "c1"), pairs=None, overhead=None):
        self.d = tempfile.mkdtemp(prefix="sbs_")
        tc.addCleanup(shutil.rmtree, self.d, True)
        p, o = pass_tasks(skills)
        self.files = {"pulse": pulse, "evidence": evidence, "pairs": pairs or p, "prices": PRICES, "overhead": overhead or o}
        for k, v in self.files.items():
            with open(os.path.join(self.d, k + ".csv"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(v)

    def argv(self, *extra):
        a = ["stopgo"]
        for k in ("pulse", "evidence", "pairs", "prices", "overhead"):
            a += ["--" + k, os.path.join(self.d, k + ".csv")]
        return a + ["--root", CAT_ROOT] + list(extra)


def run(st, *extra):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = sb.main(st.argv(*extra))
    return code, out.getvalue(), err.getvalue()


def pulse(*weeks):
    return "week,sent,responses,used_yes\n" + "".join("%d,%d,%d,%d\n" % w for w in weeks)


class TestVerdicts(unittest.TestCase):
    def test_go(self):
        code, out, err = run(Set(self))
        self.assertEqual(code, 0, err)
        self.assertTrue(out.startswith("GO: all five criteria met.\n"))
        self.assertNotIn("Rerun", out)

    def test_each_criterion_alone_gives_no_go(self):
        cases = {
            "Weekly use": dict(pulse=pulse((1, 10, 6, 3), (2, 10, 6, 2), (3, 10, 6, 2), (4, 10, 6, 3))),
            "Outside contributions": dict(evidence=EVID_OK.replace("prs,3", "prs,2")),
            "Measured savings": dict(skills=("a-b", "a1", "ab")),
            "Findings contained": dict(evidence=EVID_OK.replace("findings_reported,0", "findings_reported,1")),
            "Sponsor": dict(evidence=EVID_OK.replace("accepted,yes", "accepted,no")),
        }
        for name, kw in cases.items():
            with self.subTest(name=name):
                code, out, err = run(Set(self, **kw))
                self.assertEqual(code, 0, err)
                self.assertTrue(out.startswith("NO-GO: failed %s.\n" % name), out.split("\n")[0])
                self.assertIn("Rerun weeks 1-4 once", out)

    def test_not_ready(self):
        code, out, err = run(Set(self, pulse=pulse((1, 10, 6, 3), (2, 10, 6, 3), (3, 10, 6, 3))))
        self.assertTrue(out.startswith("NOT READY: decide at week 4 (the pulse has weeks up to 3).\n"))
        self.assertNotIn("NO-GO", out)
        self.assertNotIn("Rerun", out)
        self.assertIn("PASS Sponsor", out)  # criteria 2-5 still printed


class TestWeeklyUse(unittest.TestCase):
    def crit(self, weeks):
        out = run(Set(self, pulse=pulse(*weeks)))[1]
        return [l for l in out.splitlines() if l.split(" ", 1)[0] in ("PASS", "FAIL", "NOT") and "Weekly use" in l][0], out

    def test_boundaries(self):
        base = [(1, 10, 6, 3)]
        for wk, expect in [((10, 5, 3), "met"), ((10, 5, 2), "not met"), ((12, 6, 4), "met"), ((12, 5, 4), "not met"),
                           ((7, 4, 4), "fewer than 5 responses")]:
            with self.subTest(wk=wk):
                weeks = base + [(2,) + wk, (3, 10, 0, 0), (4, 10, 0, 0)]
                line, out = self.crit(weeks)
                self.assertIn("  week 2: %s" % expect, out)

    def test_window_rules(self):
        M, N = (10, 6, 3), (10, 6, 0)
        cases = [
            ([(1,) + N, (2,) + M, (3,) + N, (4,) + M], "PASS", None),
            ([(1,) + M, (2,) + M, (3,) + N, (4,) + N], "FAIL", None),
            ([(1,) + N, (2,) + M, (4,) + M], "PASS", "  week 3: no row"),
            ([(1,) + M, (2,) + N, (4,) + M], "FAIL", None),
            ([(2,) + N, (3,) + N, (4,) + M, (1,) + M], "FAIL", None),
            ([(1,) + N, (2,) + M, (3,) + N, (4,) + N], "FAIL", None),
        ]
        for weeks, verdict, extra in cases:
            with self.subTest(weeks=weeks):
                line, out = self.crit(weeks)
                self.assertTrue(line.startswith(verdict + " Weekly use"), line)
                if extra:
                    self.assertIn(extra, out)

    def test_privacy_default_shows_no_numbers(self):
        weeks = [(1, 89, 50, 40), (2, 97, 89, 83), (3, 101, 79, 71), (4, 113, 4, 3)]
        out = run(Set(self, pulse=pulse(*weeks)))[1]
        for n in ("97", "89", "83", "101", "79", "71", "113"):
            self.assertNotIn(n, out)
        self.assertNotIn("%", out)
        self.assertIn("  week 4: fewer than 5 responses", out)
        out = run(Set(self, pulse=pulse(*weeks)), "--counts")[1]
        self.assertIn("team totals: pilot channel only", out)
        for n in ("97", "89", "83", "101", "79", "71"):
            self.assertIn(n, out)
        self.assertNotIn("113", out)


class TestMeasuredSavings(unittest.TestCase):
    def test_distinct_skills(self):
        st = Set(self, skills=("a-b", "a1", "ab", "c1", "c1"))
        self.assertIn("PASS Measured savings: 4 skills", run(st)[1])
        st = Set(self, skills=("a-b", "a1", "ab", "ab"))
        self.assertIn("FAIL Measured savings: 3 skills", run(st)[1])

    def test_not_counted_cases(self):
        p, o = pass_tasks(("a-b", "a1", "ab", "c1"))
        o_zero = o.replace("t3,c1,1,10,0", "t3,c1,0,0,0")          # net exactly 0
        self.assertIn("3 skills", run(Set(self, overhead=o_zero))[1])
        o_missing = "\n".join(l for l in o.splitlines() if not l.startswith("t3,")) + "\n"
        self.assertIn("3 skills", run(Set(self, overhead=o_missing))[1])


class TestEvidenceGrammar(unittest.TestCase):
    def err(self, evidence):
        code, out, err = run(Set(self, evidence=evidence))
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        return err

    def test_rules(self):
        self.assertIn("evidence.csv:7: noncoauthor_merged_prs: listed twice", self.err(EVID_OK + "noncoauthor_merged_prs,4\n"))
        self.assertIn("evidence.csv:0: file: missing item sponsor_accepted",
                      self.err("\n".join(EVID_OK.splitlines()[:-1]) + "\n"))
        for bad in ("Yes", "YES", "true", "yes "):
            self.assertIn("must be yes or no (lowercase)", self.err(EVID_OK.replace("accepted,yes", "accepted," + bad)))
        for bad in ("03", "-1", "3.0"):
            self.assertIn("noncoauthor_merged_prs:", self.err(EVID_OK.replace("prs,3", "prs," + bad)))
        e = ("item,value\nfindings_contained_2_days,2\nnoncoauthor_merged_prs,3\nfindings_reported,1\n"
             "findings_reached_outside_pilot,0\nsponsor_accepted,yes\n")
        self.assertIn("evidence.csv:2: findings_contained_2_days: greater than findings_reported", self.err(e))

    def test_sentinel_never_echoed(self):
        s = "SENTINEL9F3"
        for ev in (EVID_OK + s + ",1\n", EVID_OK.replace("accepted,yes", "accepted," + s)):
            self.assertNotIn(s, self.err(ev))
        for i in range(4):
            cells = ["4", "10", "6", "3"]
            cells[i] = s
            code, out, err = run(Set(self, pulse="week,sent,responses,used_yes\n" + ",".join(cells) + "\n"))
            self.assertEqual(code, 2)
            self.assertNotIn(s, out + err)

    def test_pulse_rules_and_file_order(self):
        for p, frag in [(pulse((5, 10, 6, 3)), "week:"), (pulse((4, 10, 6, 3), (4, 10, 6, 3)), "listed twice"),
                        (pulse((4, 10, 11, 3)), "greater than sent"), (pulse((4, 10, 6, 7)), "greater than responses"),
                        (pulse((4, 0, 0, 0)), "at least 1")]:
            code, out, err = run(Set(self, pulse=p))
            self.assertEqual(code, 2)
            self.assertIn(frag, err)
        code, out, err = run(Set(self, pulse=pulse((5, 1, 1, 1)), evidence="bad\n"))
        self.assertIn("pulse.csv", err)  # PULSE checked before EVIDENCE


class TestTemplateGolden(unittest.TestCase):
    def test_template_no_go_golden(self):
        T, M = os.path.join(REPO, "templates", "stopgo"), os.path.join(REPO, "templates", "measurements")
        p = subprocess.run([sys.executable, SCRIPT, "stopgo", "--pulse", os.path.join(T, "pulse-example.csv"),
                            "--evidence", os.path.join(T, "evidence-example.csv"), "--pairs", os.path.join(M, "pairs.csv"),
                            "--prices", os.path.join(M, "prices.csv"), "--overhead", os.path.join(M, "overhead.csv")],
                           capture_output=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        gpath = os.path.join(HERE, "golden", "stopgo_template.txt")
        if os.environ.get("UPDATE_GOLDEN") == "1":
            old = open(gpath, "rb").read() if os.path.exists(gpath) else None
            if old != p.stdout:
                with open(gpath, "wb") as fh:
                    fh.write(p.stdout)
                self.fail("golden rewritten; review the diff, then rerun without UPDATE_GOLDEN")
        with open(gpath, "rb") as fh:
            self.assertEqual(p.stdout, fh.read())

    def test_gitignore_keeps_real_pulse_out(self):
        lines = open(os.path.join(REPO, ".gitignore"), encoding="utf-8").read().splitlines()
        self.assertIn("pulse.csv", lines)
        self.assertIn("measurements/pulse.csv", lines)



def golden_check(tc, name, data):
    gpath = os.path.join(HERE, "golden", name)
    if os.environ.get("UPDATE_GOLDEN") == "1":
        old = open(gpath, "rb").read() if os.path.exists(gpath) else None
        if old != data:
            with open(gpath, "wb") as fh:
                fh.write(data)
            tc.fail("golden %s rewritten; review the diff, then rerun without UPDATE_GOLDEN" % name)
    with open(gpath, "rb") as fh:
        tc.assertEqual(data, fh.read())


class TestAuditGaps(unittest.TestCase):
    def cli(self, st, *extra):
        return subprocess.run([sys.executable, SCRIPT] + st.argv(*extra), capture_output=True)

    def test_go_and_not_ready_goldens_and_exit_codes(self):
        p = self.cli(Set(self))
        self.assertEqual(p.returncode, 0, p.stderr)
        golden_check(self, "stopgo_go.txt", p.stdout)
        p = self.cli(Set(self, pulse=pulse((1, 10, 6, 3), (2, 10, 6, 3), (3, 10, 6, 3))))
        self.assertEqual(p.returncode, 0, p.stderr)
        golden_check(self, "stopgo_not_ready.txt", p.stdout)
        p = self.cli(Set(self, evidence="item,value\n"))
        self.assertEqual(p.returncode, 2)
        self.assertNotIn(b"Traceback", p.stderr)
        p = subprocess.run([sys.executable, SCRIPT, "stopgo"], capture_output=True)
        self.assertEqual(p.returncode, 2)

    def test_no_token_claim_never_counts(self):
        p, o = pass_tasks(("a-b", "a1", "ab"))
        rows = [l for l in p.splitlines()]
        rows += [row("nt", i, a, od, None) for i in range(1, 9) for a, od in (("prompt", "1"), ("skill", "2"))]
        o += "nt,c1,1,10,0\n"
        out = run(Set(self, pairs="\n".join(rows) + "\n", overhead=o))[1]
        self.assertIn("FAIL Measured savings: 3 skills", out)

    def test_file_order_across_all_inputs(self):
        bad = "garbage\n"
        order = [("pulse", "pulse.csv"), ("evidence", "evidence.csv"), ("pairs", "pairs.csv"), ("prices", "prices.csv"),
                 ("overhead", "overhead.csv")]
        for i, (key, fname) in enumerate(order):
            kw = {k: bad for k, _ in order[i:]}
            st = Set(self, **{k: v for k, v in kw.items() if k in ("pulse", "evidence", "pairs", "overhead")})
            if "prices" in kw:
                with open(os.path.join(st.d, "prices.csv"), "w", newline="\n") as fh:
                    fh.write(bad)
            code, out, err = run(st)
            self.assertEqual(code, 2)
            self.assertIn(fname + ":", err, key)

    def test_outside_reach_fails_criterion_4(self):
        ev = EVID_OK.replace("findings_reported,0", "findings_reported,1").replace("contained_2_days,0", "contained_2_days,1") \
            .replace("outside_pilot,0", "outside_pilot,1")
        self.assertIn("NO-GO: failed Findings contained.", run(Set(self, evidence=ev))[1])

    def test_unknown_item_and_outside_greater_than_reported(self):
        code, out, err = run(Set(self, evidence=EVID_OK + "colour,1\n"))
        self.assertEqual(code, 2)
        self.assertIn("evidence.csv:7: item: unknown item", err)
        ev = EVID_OK.replace("outside_pilot,0", "outside_pilot,1")
        code, out, err = run(Set(self, evidence=ev))
        self.assertIn("findings_reached_outside_pilot: greater than findings_reported", err)

    def test_non_utf8_skill_md_is_exit_2(self):
        root = tempfile.mkdtemp(prefix="sbroot_")
        self.addCleanup(shutil.rmtree, root, True)
        shutil.copytree(os.path.join(CAT_ROOT, "skills"), os.path.join(root, "skills"))
        with open(os.path.join(root, "skills", "c1", "SKILL.md"), "wb") as fh:
            fh.write(b"\xff\xfe")
        st = Set(self)
        a = st.argv()
        a[a.index("--root") + 1] = root
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = sb.main(a)
        self.assertEqual(code, 2)
        self.assertIn("cannot be read as UTF-8", err.getvalue())


if __name__ == "__main__":
    unittest.main()
