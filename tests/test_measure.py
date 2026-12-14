"""Tests for `skillbook.py measure` (REQ-F10/F11). Contract: .engineering/requirements/F10/spec.md rev 4.

Expected values are literals computed by hand, not by calling the tool's helpers.
"""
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
import skillbook as sb  # noqa: E402

HDR = "task,pair,arm,order,model,input_tokens,output_tokens,cache_write_tokens,cache_read_tokens,checks_passed,checks_total,human_turns"
PHDR = "model,input,output,cache_write,cache_read,price_date"
OHDR = "task,skill,sessions_per_week,uses_per_week,mistrigger_body_tokens_per_week"
PRICES = PHDR + "\nm1,3,15,3.75,0.30,2026-12-01\n"
SIGN_TABLE = ["1/1", "255/256", "247/256", "219/256", "163/256", "93/256", "37/256", "9/256", "1/256"]


def row(task, pair, arm, order, inp, out=0, cw=0, cr=0, cp=4, ct=4, turns=1, model="m1"):
    toks = ",".join(str(x) for x in (inp, out, cw, cr)) if inp is not None else ",,,"
    return "%s,%d,%s,%s,%s,%s,%d,%d,%d" % (task, pair, arm, order, model, toks, cp, ct, turns)


def pairs_from_d(d_list, task="t1"):
    """Build pairs whose paired difference in input tokens gives cost d (input price 3/M): d = (prompt - skill) * 3e-6."""
    rows = [HDR]
    for i, d in enumerate(d_list, 1):
        rows.append(row(task, i, "prompt", "1", 1000000 + d))
        rows.append(row(task, i, "skill", "2", 1000000))
    return "\n".join(rows) + "\n"


class Files:
    def __init__(self, tc, pairs, prices=PRICES, overhead=None):
        self.d = tempfile.mkdtemp(prefix="sbm_")
        tc.addCleanup(shutil.rmtree, self.d, True)
        self.pairs = self.w("pairs.csv", pairs)
        self.prices = self.w("prices.csv", prices)
        self.overhead = self.w("overhead.csv", overhead) if overhead is not None else None

    def w(self, name, content):
        p = os.path.join(self.d, name)
        with open(p, "wb") as fh:
            fh.write(content if isinstance(content, bytes) else content.encode("utf-8"))
        return p

    def argv(self):
        a = ["measure", self.pairs, "--prices", self.prices, "--root", REPO]
        return a + (["--overhead", self.overhead] if self.overhead else [])


def run(files):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = sb.main(files.argv())
    return code, out.getvalue(), err.getvalue()


def block(text, task):
    lines = text.split("\n")
    i = lines.index(next(l for l in lines if l.startswith("task %s:" % task)))
    j = next((k for k in range(i + 1, len(lines)) if lines[k] == ""), len(lines))
    return "\n".join(lines[i:j])


class TestSignTest(unittest.TestCase):
    def test_literal_table_wins_0_to_8(self):
        for wins in range(9):
            d = [3] * wins + [-3] * (8 - wins)
            code, out, err = run(Files(self, pairs_from_d(d)))
            self.assertEqual(code, 0, err)
            self.assertIn("sign test p = %s (" % SIGN_TABLE[wins], out, wins)

    def test_ties_are_non_wins(self):
        out = run(Files(self, pairs_from_d([3] * 6 + [0, 0])))[1]
        self.assertIn("task t1: FAIL", out)
        self.assertIn("p = 37/256", out)
        out = run(Files(self, pairs_from_d([3] * 7 + [0])))[1]
        self.assertIn("task t1: PASS", out)
        self.assertIn("p = 9/256", out)

    def test_two_sided_and_off_by_one_vectors(self):
        self.assertIn("task t1: PASS", run(Files(self, pairs_from_d([3] * 7 + [-3])))[1])   # not 9/128
        self.assertIn("task t1: FAIL", run(Files(self, pairs_from_d([3] * 6 + [-3] * 2)))[1])  # not 9/256

    def test_insufficient(self):
        out = run(Files(self, pairs_from_d([3] * 5)))[1]
        self.assertIn("task t1: INSUFFICIENT", out)
        self.assertIn("p = n/a", out)
        self.assertIn("INSUFFICIENT: 5 of 8 pairs recorded.", out)


class TestPrices(unittest.TestCase):
    def one(self, cols):
        rows = [HDR]
        for i in range(1, 9):
            rows.append(row("t1", i, "prompt", "1", *cols))
            rows.append(row("t1", i, "skill", "2", 0, 0, 0, 0))
        return run(Files(self, "\n".join(rows) + "\n"))[1]

    def test_each_category_priced_by_its_column(self):
        for cols, usd in [((1000000, 0, 0, 0), "3.000000"), ((0, 1000000, 0, 0), "15.000000"),
                          ((0, 0, 1000000, 0), "3.750000"), ((0, 0, 0, 1000000), "0.300000")]:
            with self.subTest(cols=cols):
                self.assertIn("saving per use USD: median %s, mean %s" % (usd, usd), self.one(cols))

    def test_price_per_model(self):
        prices = PHDR + "\nm1,3,15,3.75,0.30,2026-12-01\nm2,1,5,1.25,0.10,2026-12-02\n"
        rows = [HDR]
        for i in range(1, 9):
            rows += [row("a", i, "prompt", "1", 1000000), row("a", i, "skill", "2", 0),
                     row("b", i, "prompt", "1", 1000000, model="m2"), row("b", i, "skill", "2", 0, model="m2")]
        out = run(Files(self, "\n".join(rows) + "\n", prices))[1]
        self.assertIn("median 3.000000", block(out, "a"))
        self.assertIn("median 1.000000", block(out, "b"))
        self.assertIn("m1 (2026-12-01), m2 (2026-12-02)", out)

    def test_price_grammar(self):
        for good, usd in [("3", "3.000000"), ("3.00", "3.000000")]:
            p = PHDR + "\nm1,%s,15,3.75,0.30,2026-12-01\n" % good
            self.assertIn("median %s" % usd, run(Files(self, pairs_from_d([0] * 8).replace("1000000,", "1000000,", 1), p))[1]
                          if False else self.one_with(p, (1000000, 0, 0, 0)))
        for bad in ["1e-3", "1/3", "-1", "+3", " 3", "1_000", ".5", "3.", "NaN", "", "٣"]:
            with self.subTest(bad=bad):
                p = PHDR + "\nm1,%s,15,3.75,0.30,2026-12-01\n" % bad
                code, out, err = run(Files(self, pairs_from_d([3] * 8), p))
                self.assertEqual(code, 2)
                self.assertIn("prices.csv:2: input:", err)
                self.assertEqual(out, "")

    def one_with(self, prices, cols):
        rows = [HDR]
        for i in range(1, 9):
            rows += [row("t1", i, "prompt", "1", *cols), row("t1", i, "skill", "2", 0, 0, 0, 0)]
        return run(Files(self, "\n".join(rows) + "\n", prices))[1]

    def test_duplicate_model_and_missing_price(self):
        p = PRICES + "m1,3,15,3.75,0.30,2026-12-01\n"
        self.assertEqual(run(Files(self, pairs_from_d([3] * 8), p))[0], 2)
        rows = pairs_from_d([3] * 8).replace(",m1,", ",m9,")
        code, out, err = run(Files(self, rows))
        self.assertEqual(code, 2)
        self.assertIn("no price row", err)


class TestMedianAndChecks(unittest.TestCase):
    def test_asymmetric_median_and_mean(self):
        out = run(Files(self, pairs_from_d([100, -1, 4, -3, 20, 1, 10, 2])))[1]
        # costs: d tokens * 3e-6 -> median 3 tokens = 0.000009, mean 133/8 tokens = 0.000049875 -> 0.000050 (half-even)
        self.assertIn("median 0.000009, mean 0.000050", out)

    def test_odd_insufficient_median(self):
        out = run(Files(self, pairs_from_d([1000000, -1000000, 2000000])))[1]
        self.assertIn("median 3.000000", out)  # middle of (-3, 3, 6) USD

    def test_turn_median_half(self):
        rows = [HDR]
        for i in range(1, 9):
            rows += [row("t1", i, "prompt", "1", 10, turns=2 if i <= 4 else 1), row("t1", i, "skill", "2", 5, turns=1)]
        self.assertIn("human turns saved (median) 0.5", run(Files(self, "\n".join(rows) + "\n"))[1])

    def test_checks_not_lower_rule(self):
        rows = [HDR]
        for i in range(1, 9):
            rows += [row("t1", i, "prompt", "1", 10), row("t1", i, "skill", "2", 5 if i <= 7 else 20)]
        self.assertIn("task t1: PASS", run(Files(self, "\n".join(rows) + "\n"))[1])  # equal checks
        rows[-1] = row("t1", 8, "skill", "2", 20, cp=3, turns=5)
        out = run(Files(self, "\n".join(rows) + "\n"))[1]
        self.assertIn("task t1: FAIL", out)
        self.assertIn("FAIL: checks lower (skill 31, prompt 32).", out)
        self.assertIn("capped and failed prompt 0, skill 1", out)


class TestOverhead(unittest.TestCase):
    def test_net_arithmetic_and_estimate_label(self):
        # meeting-notes-to-actions description length -> tokens via ceil(len/4); compute independently here
        desc = open(os.path.join(REPO, "skills", "meeting-notes-to-actions", "SKILL.md"), encoding="utf-8").read() \
            .split("description: ", 1)[1].split("\n", 1)[0].strip()
        tok = -(-len(desc) // 4)
        prices = PHDR + "\nm1,2,10,3.75,0.30,2026-12-01\n"  # input != output price
        d = 500000  # tokens per pair -> d = 1.000000 USD at input 2/M
        o = OHDR + "\nt1,meeting-notes-to-actions,10,3,1000\n"
        out = run(Files(self, pairs_from_d([d] * 8), prices, o))[1]
        overhead_usd = (tok * 10 + 1000) * 2 / 1000000
        net = 3 * 1.0 - overhead_usd
        self.assertIn("net weekly saving USD (estimate: input price, once per session, chars/4): median %.6f" % net, out)
        self.assertIn("-> POSITIVE", out)
        self.assertIn("token PASS with net POSITIVE: 1 of 1 tasks", out)

    def test_net_zero_is_not_positive(self):
        o = OHDR + "\nt1,meeting-notes-to-actions,0,0,0\n"
        out = run(Files(self, pairs_from_d([3] * 8), PRICES, o))[1]
        self.assertIn("median 0.000000, mean 0.000000 -> NOT POSITIVE", out)
        self.assertIn("token PASS with net POSITIVE: 0 of 1 tasks", out)

    def test_bad_skill_names(self):
        for bad in ["../x", "..\\x", "/abs", "C:x", ".", "Meeting-Notes-To-Actions", "nope"]:
            with self.subTest(bad=bad):
                o = OHDR + "\nt1,%s,1,1,0\n" % bad
                code, out, err = run(Files(self, pairs_from_d([3] * 8), PRICES, o))
                self.assertEqual(code, 2)
                self.assertIn("overhead.csv:2: skill:", err)

    def test_overhead_task_must_exist_and_be_unique(self):
        self.assertEqual(run(Files(self, pairs_from_d([3] * 8), PRICES, OHDR + "\nzz,meeting-notes-to-actions,1,1,0\n"))[0], 2)
        o = OHDR + "\nt1,meeting-notes-to-actions,1,1,0\nt1,meeting-notes-to-actions,1,1,0\n"
        self.assertEqual(run(Files(self, pairs_from_d([3] * 8), PRICES, o))[0], 2)


class TestNoTokenClaim(unittest.TestCase):
    def test_all_empty_tokens(self):
        rows = [HDR] + [row("t1", i, a, o, None) for i in range(1, 9) for a, o in (("prompt", "1"), ("skill", "2"))]
        code, out, err = run(Files(self, "\n".join(rows) + "\n", PHDR + "\n" + "zz,1,1,1,1,2026-12-01\n"))
        self.assertEqual(code, 0, err)
        self.assertIn("task t1: NO TOKEN CLAIM", out)
        self.assertIn("cost: n/a (no token claim)", out)
        self.assertIn("prices as entered by the measurer: none used", out)

    def test_partial_or_mixed_tokens_error(self):
        rows = [HDR, "t1,1,prompt,1,m1,5,,,,4,4,1"]
        self.assertEqual(run(Files(self, "\n".join(rows) + "\n"))[0], 2)
        rows = [HDR, row("t1", 1, "prompt", "1", None), row("t1", 1, "skill", "2", 5)]
        code, out, err = run(Files(self, "\n".join(rows) + "\n"))
        self.assertEqual(code, 2)
        self.assertIn("every row or on none", err)


class TestStructureErrors(unittest.TestCase):
    def expect(self, pairs, where, prices=PRICES):
        code, out, err = run(Files(self, pairs, prices))
        self.assertEqual(code, 2, (pairs[-80:], err))
        self.assertEqual(out, "")
        self.assertIn(where, err)

    def test_pair_rules(self):
        base = pairs_from_d([3] * 8)
        self.expect(base + row("t1", 9, "prompt", "1", 1), "pairs.csv:18: pair:")
        self.expect(base.replace("t1,1,prompt", "t1,0,prompt", 1), "pairs.csv:2: pair:")
        self.expect(base + row("t1", 1, "prompt", "1", 1) + "\n", "pair already has this arm")
        self.expect(HDR + "\n" + row("t1", 1, "prompt", "1", 5) + "\n" + row("t1", 1, "skill", "1", 5) + "\n", "same order")
        self.expect(HDR + "\n" + row("t1", 1, "prompt", "1", 5) + "\n", "missing its other run")
        self.expect(base.replace("t1,8,skill,2,m1", "t1,8,skill,2,m2"), "changes within the task")
        self.expect(base.replace(",4,4,1\n", ",4,5,1\n", 1).replace(",4,5,1\n", ",4,5,5\n", 1), "checks_total")

    def test_turn_and_check_rules(self):
        self.expect(HDR + "\n" + row("t1", 1, "prompt", "1", 5, turns=0) + "\n", "human_turns: must be 1 to 5")
        self.expect(HDR + "\n" + row("t1", 1, "prompt", "1", 5, turns=6) + "\n", "human_turns: must be 1 to 5")
        self.expect(HDR + "\n" + row("t1", 1, "prompt", "1", 5, cp=3, turns=2) + "\n", "below 5")
        self.expect(HDR + "\n" + row("t1", 1, "prompt", "1", 5, cp=5) + "\n", "greater than checks_total")

    def test_integer_grammar(self):
        for bad in ["01", "1,000", "+5", " 5", "1_000", "-1", "٣"]:
            with self.subTest(bad=bad):
                text = HDR + "\nt1,1,prompt,1,m1,%s,0,0,0,4,4,1\n" % bad
                code, out, err = run(Files(self, text))
                self.assertEqual(code, 2)
                self.assertEqual(out, "")

    def test_csv_dialect(self):
        good = pairs_from_d([3] * 8)
        self.assertEqual(run(Files(self, b"\xef\xbb\xbf" + good.encode()))[0], 0)          # BOM ok
        self.assertEqual(run(Files(self, good.replace("\n", "\r\n")))[0], 0)               # CRLF ok
        self.expect(good.replace(HDR, HDR.replace(",", ";")), "semicolon-separated")
        self.expect(good + '"t1",1,prompt,1,m1,1,0,0,0,4,4,1\n', "quoted field")
        self.expect(good.replace("\n", ",\n", 2).split("\n", 1)[1] and HDR + "\n" + row("t1", 1, "prompt", "1", 5) + ",\n", "expected 12 fields")
        self.expect(good + "\n", "blank line")
        self.expect(HDR + "\n", "no data rows")
        self.expect(HDR + "\n" + HDR + "\n", "pairs.csv:2: pair:")  # "task" is a valid id; pair fails first
        self.expect("", "file is empty")
        code, out, err = run(Files(self, b"\xff\xfe"))
        self.assertEqual(code, 2)
        self.assertIn("not valid UTF-8", err)
        self.expect(good, "use YYYY-MM-DD", PHDR + "\nm1,3,15,3.75,0.30,01/12/2026\n")

    def test_errors_never_echo_cell_text(self):
        s = "SENTINEL9F3"
        cases = [
            (HDR + "\n" + "%s,1,prompt,1,m1,1,0,0,0,4,4,1\n" % s, PRICES),
            (HDR + "\n" + "t1,%s,prompt,1,m1,1,0,0,0,4,4,1\n" % s, PRICES),
            (HDR + "\n" + "t1,1,%s,1,m1,1,0,0,0,4,4,1\n" % s, PRICES),
            (HDR + "\n" + "t1,1,prompt,%s,m1,1,0,0,0,4,4,1\n" % s, PRICES),
            (HDR + "\n" + "t1,1,prompt,1,m1,%s,0,0,0,4,4,1\n" % s, PRICES),
            (pairs_from_d([3] * 8).replace(",m1,", ",%s," % s), PRICES),
            (pairs_from_d([3] * 8), PHDR + "\nm1,%s,15,1,1,2026-12-01\n" % s),
            (HDR.replace("task", s) + "\n", PRICES),
        ]
        for pairs, prices in cases:
            code, out, err = run(Files(self, pairs, prices))
            self.assertEqual(code, 2)
            self.assertNotIn(s, out + err)
        o = OHDR + "\nt1,%s,1,1,0\n" % s
        code, out, err = run(Files(self, pairs_from_d([3] * 8), PRICES, o))
        self.assertEqual(code, 2)
        self.assertNotIn(s, out + err)


class TestFormatting(unittest.TestCase):
    def test_half_even_and_signs(self):
        from fractions import Fraction as F
        self.assertEqual(sb.fmt(F(1, 2000000)), "0.000000")   # 0.0000005 -> even
        self.assertEqual(sb.fmt(F(3, 2000000)), "0.000002")   # 0.0000015 -> even
        self.assertEqual(sb.fmt(F(-1, 3)), "-0.333333")
        self.assertEqual(sb.fmt(F(9, 256)), "0.035156")
        self.assertEqual(sb.fmt(F(-1, 10 ** 9)), "0.000000")  # no -0.000000


class TestTemplateAndCli(unittest.TestCase):
    T = os.path.join(REPO, "templates", "measurements")

    def cli(self, *extra):
        return subprocess.run([sys.executable, SCRIPT, "measure", os.path.join(self.T, "pairs.csv"), "--prices",
                               os.path.join(self.T, "prices.csv"), "--overhead", os.path.join(self.T, "overhead.csv")]
                              + list(extra), capture_output=True)

    def test_template_golden_and_exit(self):
        p = self.cli()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertNotIn(b"\r", p.stdout)
        gpath = os.path.join(HERE, "golden", "measure_template.txt")
        if os.environ.get("UPDATE_GOLDEN") == "1":
            old = open(gpath, "rb").read() if os.path.exists(gpath) else None
            if old != p.stdout:
                with open(gpath, "wb") as fh:
                    fh.write(p.stdout)
                self.fail("golden rewritten; review the diff, then rerun without UPDATE_GOLDEN")
        self.assertEqual(p.stdout, open(gpath, "rb").read())
        self.assertIn(b"PASS: skill cheaper in 7 of 8 paired runs (3.5% likely by chance alone; exact 9/256); checks not lower.", p.stdout)

    def test_usage_errors(self):
        self.assertEqual(subprocess.run([sys.executable, SCRIPT, "measure"], capture_output=True).returncode, 2)
        p = subprocess.run([sys.executable, SCRIPT, "measure", "nope.csv", "--prices", "nope2.csv"], capture_output=True)
        self.assertEqual(p.returncode, 2)
        self.assertNotIn(b"Traceback", p.stderr)



class TestHowTo(unittest.TestCase):
    def test_measure_doc_covers_the_method(self):
        t = open(os.path.join(REPO, "docs", "MEASURE.md"), encoding="utf-8").read()
        for phrase in ["Flip a coin", "new session for every run", "restart the whole set", "NO TOKEN CLAIM",
                       "commit it before the first run", "subtract them", "write 5 if the checks never all passed",
                       "Never paste prompts", "admin usage API", "a tie counts as not cheaper",
                       "python scripts/skillbook.py measure measurements/pairs.csv", "templates/measurements/"]:
            self.assertIn(phrase, t)
        self.assertLessEqual(len(t.splitlines()), 60)


class TestAuditGaps(unittest.TestCase):
    def test_skill_first_count(self):
        rows = [HDR]
        for i in range(1, 9):
            so, po = ("1", "2") if i <= 6 else ("2", "1")
            rows += [row("t1", i, "prompt", po, 10), row("t1", i, "skill", so, 5)]
        self.assertIn("skill ran first in 6/8", run(Files(self, "\n".join(rows) + "\n"))[1])

    def test_n1_median_and_negative_net(self):
        out = run(Files(self, pairs_from_d([-1000000])))[1]
        self.assertIn("median -3.000000", out)
        o = OHDR + "\nt1,meeting-notes-to-actions,0,4,0\n"
        out = run(Files(self, pairs_from_d([-1000000] * 8), PRICES, o))[1]
        self.assertIn("median -12.000000", out)
        self.assertIn("NOT POSITIVE", out)

    def test_no_token_claim_prints_na_lines(self):
        rows = [HDR] + [row("t1", i, a, o, None) for i in range(1, 9) for a, o in (("prompt", "1"), ("skill", "2"))]
        o = OHDR + "\nt1,meeting-notes-to-actions,1,1,0\n"
        out = run(Files(self, "\n".join(rows) + "\n", PRICES, o))[1]
        self.assertIn("sign test p = n/a", out)
        self.assertIn("net weekly saving: n/a (no token claim)", out)

    def test_error_order_prices_before_overhead_and_rows_before_pairs(self):
        bad_over = OHDR + "\nt1,nope,1,1,0\n"
        code, out, err = run(Files(self, pairs_from_d([3] * 8).replace(",m1,", ",m9,"), PRICES, bad_over))
        self.assertIn("pairs.csv:2: model: no price row", err)
        text = HDR + "\n" + row("t1", 1, "prompt", "1", 5) + "\nt1,2,prompt,1,m1,01,0,0,0,4,4,1\n"
        code, out, err = run(Files(self, text))
        self.assertIn("pairs.csv:3: input_tokens:", err)  # row error before the incomplete pair 1

    def test_overhead_root_problems_are_exit_2(self):
        f = Files(self, pairs_from_d([3] * 8), PRICES, OHDR + "\nt1,meeting-notes-to-actions,1,1,0\n")
        empty = tempfile.mkdtemp(prefix="sbroot_")
        self.addCleanup(shutil.rmtree, empty, True)
        a = f.argv()
        a[a.index("--root") + 1] = empty
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = sb.main(a)
        self.assertEqual(code, 2)
        self.assertIn("overhead.csv:2: skill:", err.getvalue())
        os.makedirs(os.path.join(empty, "skills", "meeting-notes-to-actions"))
        with redirect_stdout(io.StringIO()), redirect_stderr(err):
            self.assertEqual(sb.main(a), 2)

    def test_oversize_file_rejected(self):
        big = pairs_from_d([3] * 8) + ("t9,1,prompt,1,m1,1,0,0,0,4,4,1\n" * 160000)
        code, out, err = run(Files(self, big))
        self.assertEqual(code, 2)
        self.assertIn("larger than 4 MB", err)

    def test_impossible_date(self):
        code, out, err = run(Files(self, pairs_from_d([3] * 8), PHDR + "\nm1,3,15,3.75,0.30,2026-99-99\n"))
        self.assertEqual(code, 2)
        self.assertIn("not a real date", err)

    def test_sentinel_every_pairs_cell(self):
        s = "SENTINEL9F3"
        cols = HDR.split(",")
        good = "t1,1,prompt,1,m1,1,0,0,0,4,4,1".split(",")
        for i in range(len(cols)):
            cells = list(good)
            cells[i] = s
            code, out, err = run(Files(self, HDR + "\n" + ",".join(cells) + "\n"))
            with self.subTest(col=cols[i]):
                self.assertEqual(code, 2)
                self.assertNotIn(s, out + err)


if __name__ == "__main__":
    unittest.main()
