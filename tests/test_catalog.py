"""Tests for `skillbook.py catalog` (REQ-F12). Contract: .engineering/requirements/F12/spec.md rev 4.

Tests whose names carry a tag (DROPSKILL, DROPDOMAIN, SORT, GATE, CHECK, CFG) are the killers
for the named mutants in test_catalog_mutation.py.
"""
import io
import os
import random
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SCRIPT = os.path.join(REPO, "scripts", "skillbook.py")
sys.path.insert(0, os.path.join(REPO, "scripts"))
sys.path.insert(0, HERE)
import skillbook as sb  # noqa: E402
from test_lint import REG, Repo, good_files  # noqa: E402

FIXTURE = os.path.join(HERE, "fixtures", "catalog")
URL = "https://github.example.com/org/skills"
FIXTURE_NAMES = ["a-b", "a1", "ab", "c1", "d1", "d2", "d3"]
FIXTURE_DOMAINS = ["code-review", "data-analysis", "it-and-admin", "writing"]


# --------------------------------------------------------------------------- independent reference model
def split_cells(line):
    """Left-to-right scanner: '\\x' is a pair; an unescaped '|' separates cells."""
    cells, cur, i = [], [], 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line):
            cur.append(line[i:i + 2])
            i += 2
            continue
        if c == "|":
            cells.append("".join(cur))
            cur = []
        else:
            cur.append(c)
        i += 1
    cells.append("".join(cur))
    return [c.strip() for c in cells[1:-1]]


def unescape(cell):
    out, i = [], 0
    while i < len(cell):
        if cell[i] == "\\" and i + 1 < len(cell):
            out.append(cell[i + 1])
            i += 2
        else:
            out.append(cell[i])
            i += 1
    return "".join(out)


ACTIVE = set("\\`*_[]<>|~&")


def unescaped_active(cell):
    """Active characters not preceded by a pairing backslash (scanner, no lookbehind)."""
    bad, i = [], 0
    while i < len(cell):
        if cell[i] == "\\" and i + 1 < len(cell):
            i += 2
            continue
        if cell[i] in ACTIVE:
            bad.append(cell[i])
        i += 1
    return bad


def table_rows(text):
    rows = []
    for line in text.split("\n"):
        if line.startswith("| [") or line.startswith("| \\"):
            rows.append(split_cells(line))
    return rows


def source_values(root):
    """Independent reading of the source files (not via skillbook's collect)."""
    vals = {}
    for n in sorted(os.listdir(os.path.join(root, "skills"))):
        md = open(os.path.join(root, "skills", n, "SKILL.md"), encoding="utf-8").read()
        desc = re.search(r"^description: (.*)$", md, re.M).group(1).strip()
        reg = dict(l.split(":", 1) for l in open(os.path.join(root, "registry", n + ".yaml"), encoding="utf-8")
                   .read().splitlines() if l and not l.startswith("#"))
        reg = {k.strip(): v.strip() for k, v in reg.items()}
        vals[n] = dict(description=" ".join(desc.split()), owner=reg["owner"], domain=reg["domain"].lower(), reg=reg)
    return vals


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = sb.main(argv)
    return code, err.getvalue()


def cli(args):
    p = subprocess.run([sys.executable, SCRIPT] + args, capture_output=True)
    return p.returncode, p.stderr


def build(root, *extra):
    code, err = run(["catalog", root] + list(extra))
    path = os.path.join(root, "CATALOG.md")
    return code, err, (open(path, "rb").read() if os.path.exists(path) else None)


def fixture_copy(testcase):
    d = tempfile.mkdtemp(prefix="sbcat_")
    shutil.rmtree(d)
    shutil.copytree(FIXTURE, d)
    testcase.addCleanup(shutil.rmtree, d, True)
    return d


def golden(name, actual):
    path = os.path.join(HERE, "golden", name)
    old = open(path, "rb").read() if os.path.exists(path) else None
    if os.environ.get("UPDATE_GOLDEN") == "1" and old != actual:
        with open(path, "wb") as fh:
            fh.write(actual)
        raise AssertionError("golden %s rewritten; review the diff, then rerun without UPDATE_GOLDEN" % name)
    return old


# --------------------------------------------------------------------------- escaping
class TestEscaping(unittest.TestCase):
    VECTORS = [("\\", "\\\\"), ("\\\\", "\\\\\\\\"), ("\\|", "\\\\\\|"), ("\\*", "\\\\\\*"), ("a\\", "a\\\\"),
               ("|\\", "\\|\\\\"), ("a  b\tc", "a b c"), ("x & y", "x \\& y"), ("[x](y)", "\\[x\\](y)"),
               ("<b>", "\\<b\\>"), ("~_*`", "\\~\\_\\*\\`"), ("plain-text. (ok) #1", "plain-text. (ok) #1"),
               ("O'Neil", "O'Neil"), ("Zoë", "Zoë")]

    def test_literal_vectors(self):
        for raw, want in self.VECTORS:
            with self.subTest(raw=raw):
                self.assertEqual(sb.md_escape(raw), want)

    def test_property_round_trip_and_no_active(self):
        alphabet = list("\\|` *_[]<>~&abc-.()#!") + [" ", "\t"]
        for seed in range(1, 201):
            rnd = random.Random(seed)
            for force in ("", "first", "last"):
                s = "".join(rnd.choice(alphabet) for _ in range(rnd.randint(0, 30)))
                s = "\\" + s if force == "first" else s + "\\" if force == "last" else s
                e = sb.md_escape(s)
                with self.subTest(seed=seed, force=force):
                    self.assertEqual(unescape(e), re.sub(r"[ \t]+", " ", s.strip()))
                    self.assertEqual(unescaped_active(e), [])
                    self.assertEqual(len(split_cells("| " + e + " | x |")), 2)


# --------------------------------------------------------------------------- page content
class TestPage(unittest.TestCase):
    def setUp(self):
        self.root = fixture_copy(self)

    def page(self, *extra):
        code, err, data = build(self.root, *extra)
        self.assertEqual(code, 0, err)
        return data.decode("utf-8")

    def test_DROPSKILL_bijection_names_and_fields(self):
        text = self.page()
        rows = table_rows(text)
        names = [re.match(r"\[([a-z0-9-]+)\]", r[0]).group(1) for r in rows]
        self.assertEqual(sorted(names), FIXTURE_NAMES)
        src = source_values(self.root)
        for r in rows:
            n = re.match(r"\[([a-z0-9-]+)\]", r[0]).group(1)
            self.assertEqual(len(r), 6)
            self.assertEqual(unescape(r[1]), src[n]["description"])
            self.assertEqual(unescape(r[2]), src[n]["owner"])
            for cell in r[1:3]:
                self.assertEqual(unescaped_active(cell), [])

    def test_DROPDOMAIN_index_headings_sources_agree(self):
        text = self.page()
        headings = re.findall(r"^## ([a-z-]+)$", text, re.M)
        index = re.findall(r"\[([a-z-]+)\]\(#\1\)", text.split("\n## ", 2)[1].split("\n")[-1] if False else
                           [l for l in text.split("\n") if l.startswith("Domains: ")][0])
        self.assertEqual(headings, FIXTURE_DOMAINS)
        self.assertEqual(index, FIXTURE_DOMAINS)
        self.assertEqual(sorted({v["domain"] for v in source_values(self.root).values()}), FIXTURE_DOMAINS)

    def test_SORT_order_within_and_across_domains(self):
        names = [re.match(r"\[([a-z0-9-]+)\]", r[0]).group(1) for r in table_rows(self.page())]
        self.assertEqual(names, ["c1", "d1", "d2", "d3", "a-b", "a1", "ab"])

    def test_verified_and_capabilities_columns(self):
        rows = {re.match(r"\[([a-z0-9-]+)\]", r[0]).group(1): r for r in table_rows(self.page())}
        self.assertEqual(rows["a1"][3], "cursor, 2026-12-01")
        self.assertEqual(rows["ab"][3], "not yet")
        self.assertEqual(rows["c1"][4], "reads untrusted input")
        self.assertEqual(rows["d1"][4], "outbound: files, runs scripts")
        self.assertEqual(rows["d2"][4], "outbound: network")
        self.assertEqual(rows["d3"][4], "outbound: mcp, runs shell")
        self.assertEqual(rows["a-b"][4], "none")

    def test_feedback_without_and_with_repo(self):
        rows = table_rows(self.page())
        self.assertEqual(rows[0][5], 'open an issue titled "skill: c1"')
        rows = table_rows(self.page("--repo-url", URL + "/"))
        self.assertEqual(rows[0][5], "[rate or review](%s/issues/new?template=skill-feedback.md&title=skill%%3A%%20c1), "
                                     "[see reviews](%s/issues?q=is%%3Aissue+in%%3Atitle+%%22skill%%3A+c1%%22)" % (URL, URL))

    def test_link_rule_count_and_targets(self):
        for extra, per_skill in [((), 1), (("--repo-url", URL), 3)]:
            text = self.page(*extra)
            n, d = len(FIXTURE_NAMES), len(FIXTURE_DOMAINS)
            self.assertEqual(text.count("]("), n * per_skill + d)
            for target in re.findall(r"\]\(([^)]*)\)", text):
                ok = re.fullmatch(r"skills/[a-z0-9-]+/SKILL\.md|#[a-z-]+", target) or (
                    re.fullmatch(re.escape(URL) + r"/issues/new\?template=skill-feedback\.md&title=skill%3A%20[a-z0-9-]+",
                                 target) or
                    re.fullmatch(re.escape(URL) + r"/issues\?q=is%3Aissue\+in%3Atitle\+%22skill%3A\+[a-z0-9-]+%22", target))
                self.assertTrue(ok, target)
            self.assertNotRegex(text, r"<[a-zA-Z/!]")

    def test_line_patterns(self):
        allowed = [r"", r"# Skill catalog", r"## [a-z-]+", r"## Before you build a new skill", r"- .+", r"\| Skill \| What it is for \| Owner \| Verified \| Capabilities \| Feedback \|",
                   r"\|---\|---\|---\|---\|---\|---\|", r"\| \[[a-z0-9-]+\]\(skills/[a-z0-9-]+/SKILL\.md\) \|.*\|",
                   r"Domains: .+", r"Skills shared by colleagues .+", r"This page lists skills in this repo\..+",
                   r"AI agents: .+", r"Generated by skillbook\.py catalog \(lint 1\.0, rules 2\)\..+", r"No skills yet\."]
        for line in self.page().split("\n"):
            self.assertTrue(any(re.fullmatch(p, line) for p in allowed), line)

    def test_static_text_and_footer(self):
        text = self.page()
        for phrase in ["## Before you build a new skill", "Search this page (Ctrl+F)", "flags skills whose descriptions",
                       "by pull request instead of copying", "Skills published straight from Cursor's UI are not listed",
                       "the page is stale", "AI agents: read the `description:` line",
                       "Generated by skillbook.py catalog (lint 1.0, rules 2). Do not edit by hand"]:
            self.assertIn(phrase, text)

    def test_determinism_bytes(self):
        data = self.page().encode("utf-8")
        self.assertNotIn(b"\r", data)
        self.assertTrue(data.endswith(b"`.\n") and not data.endswith(b"\n\n"))
        self.assertFalse(data.startswith(b"\xef\xbb\xbf"))
        code, err = cli(["catalog", self.root])
        self.assertEqual(open(os.path.join(self.root, "CATALOG.md"), "rb").read(), data)
        real = os.listdir
        sb.os.listdir = lambda p: list(reversed(sorted(real(p))))
        try:
            self.assertEqual(self.page().encode("utf-8"), data)
        finally:
            sb.os.listdir = real

    def test_goldens(self):
        for name, extra in [("catalog_fixture.md", ()), ("catalog_fixture_repo.md", ("--repo-url", URL))]:
            with self.subTest(name=name):
                data = self.page(*extra).encode("utf-8")
                self.assertEqual(data, golden(name, data))

    def test_empty_skills(self):
        r = Repo(skills={}, registry={})
        self.addCleanup(r.cleanup)
        code, err, data = build(r.root)
        self.assertEqual(code, 0, err)
        self.assertIn(b"No skills yet.", data)
        shutil.rmtree(os.path.join(r.root, "registry"))
        self.assertEqual(build(r.root)[0], 0)


# --------------------------------------------------------------------------- refusals
class TestRefusals(unittest.TestCase):
    def repo(self, desc=None, reg=None):
        files = good_files(desc=desc) if desc else good_files()
        r = Repo({"s1": files}, {"s1": reg or REG})
        self.addCleanup(r.cleanup)
        return r.root

    def test_GATE_lint_errors_block_and_keep_old_page(self):
        root = self.repo(desc="Produces a list.")  # E-DESC
        with open(os.path.join(root, "CATALOG.md"), "wb") as fh:
            fh.write(b"old\n")
        code, err, data = build(root)
        self.assertEqual(code, 1)
        self.assertIn("lint reports", err)
        self.assertEqual(data, b"old\n")

    def test_F010_each_trigger_each_field(self):
        triggers = ["see https://x", "www.x.org", "WWW.X.ORG", "a@b", "item (#12)"]
        for t in triggers:
            for field in ("description", "owner", "verified_tool", "verified_date"):
                with self.subTest(t=t, field=field):
                    if field == "description":
                        root = self.repo(desc="Use when %s matters." % t)
                    elif field == "verified_date":
                        root = self.repo(reg=REG.replace("2026-12-14", "2026-12-14 " + t))
                    else:
                        root = self.repo(reg=REG.replace({"owner": "alice", "verified_tool": "cursor"}[field] + "\n",
                                                         t + "\n", 1) if field == "owner" else
                                         REG.replace("verified_tool: cursor", "verified_tool: " + t))
                    code, err, data = build(root)
                    self.assertEqual(code, 1, err)
                    self.assertIsNone(data)
                    self.assertIn("lint reports", err)  # CR1: lint now stops these first (E-CATALOGTEXT)
                    self.assertNotIn(t, err)

    def test_backstop_refusals_still_work(self):
        base = dict(name="s1", description="Use when x.", owner="o", verified_tool="", verified_date="")
        for field, value in [("description", "a@b"), ("owner", "www.x"), ("verified_tool", "t #1"),
                             ("verified_date", "2026/1/1")]:
            with self.subTest(field=field):
                probs = sb.catalog_refusals([dict(base, **{field: value})])
                self.assertEqual({p[:2] for p in probs}, {("s1", field)})

    def test_lint_clean_implies_catalog_builds(self):
        """Property: random values in all four fields; lint 0 errors => catalog exit 0 (CR1 rule 2)."""
        safe = ["a", "b", "C", "x_y", "v2", ".", "-", " "]
        risky = ["@", "www.", "://", "#1", "#", "C#", "10%", "\uff20", "\uff11"]
        checked = 0
        for seed in range(1, 301):
            rnd = random.Random(seed)
            pick = lambda n: "".join(rnd.choice(safe if rnd.random() < 0.8 else risky) for _ in range(n))  # noqa: E731
            desc = ("Use when " + pick(rnd.randint(1, 5)) + " matters.").replace("  ", " ")
            owner = pick(rnd.randint(1, 4)).strip() or "x"
            tool = pick(rnd.randint(0, 4)).strip()
            date = rnd.choice(["2026-12-14"] * 4 + ["", "2026-1-1", "\uff12026-12-14", "2026-12-14" + pick(1).strip()])
            reg = (REG.replace("owner: alice", "owner: " + owner).replace("verified_tool: cursor", "verified_tool: " + tool)
                   .replace("verified_date: 2026-12-14", "verified_date: " + date))
            root = self.repo(desc=desc, reg=reg)
            if not any(f[0] == "ERROR" for f in sb.lint_repo(root)[0]):
                checked += 1
                with self.subTest(seed=seed, desc=desc, owner=owner, tool=tool, date=date):
                    self.assertEqual(build(root)[0], 0)
        self.assertGreaterEqual(checked, 30, "too few lint-clean cases to test the property")

    def test_backstop_cli_path_never_echoes(self):
        root = self.repo(reg=REG.replace("owner: alice", "owner: pat.secret@corp"))
        with mock.patch.object(sb, "catalog_gate", lambda r: None):  # reach the backstop past lint
            code, err, data = build(root)
        self.assertEqual(code, 1)
        self.assertIn("catalog refused: skills/s1 owner", err)
        self.assertNotIn("pat.secret", err)

    def test_verified_formats(self):
        for reg in [REG.replace("2026-12-14", "14/12/2026"), REG.replace("verified_tool: cursor", "verified_tool: " + "x" * 41)]:
            self.assertEqual(build(self.repo(reg=reg))[0], 1)

    def test_verified_cell_escaped_and_all_cells_clean(self):
        root = self.repo(reg=REG.replace("verified_tool: cursor", "verified_tool: my_tool v1.2"))
        code, err, data = build(root)
        self.assertEqual(code, 0, err)
        row = table_rows(data.decode("utf-8"))[0]
        self.assertEqual(row[3], "my\\_tool v1.2, 2026-12-14")
        for cell in row[1:5]:
            self.assertEqual(unescaped_active(cell), [])

    def test_C_sharp_and_plain_hash_allowed(self):
        self.assertEqual(build(self.repo(desc="Use when reviewing C# style."))[0], 0)


# --------------------------------------------------------------------------- CLI, cfg, --check, write
class TestCli(unittest.TestCase):
    def setUp(self):
        self.root = fixture_copy(self)

    def test_repo_url_validation(self):
        for bad in ["http://github.com/o/r", "javascript:alert(1)", URL + "?x=1", "https://a b/c", "https://u@h/o/r",
                    "https://h" + "/x" * 7, "", "https://github.com/org/..", "https://github.com/./r",
                    "https://h:99999/o/r"]:
            with self.subTest(bad=bad):
                self.assertEqual(cli(["catalog", self.root, "--repo-url", bad])[0], 2)

    def test_CFG_repo_url_from_file_and_flag_override(self):
        with open(os.path.join(self.root, "skillbook.cfg"), "w", newline="\n") as fh:
            fh.write("# comment\nrepo_url: %s\n" % URL)
        code, err, data = build(self.root)
        self.assertEqual(code, 0, err)
        self.assertIn(URL.encode() + b"/issues/new", data)
        self.assertEqual(cli(["catalog", self.root, "--check"])[0], 0)
        self.assertEqual(cli(["catalog", self.root, "--check", "--repo-url", "https://github.example.com/o/other"])[0], 1)

    def test_bad_cfg_exit_two(self):
        for content in [b"repo_url: %s\ncolour: blue\n" % URL.encode(), b"\xff\xfe", b"  repo_url: x\n"]:
            with self.subTest(content=content[:12]):
                with open(os.path.join(self.root, "skillbook.cfg"), "wb") as fh:
                    fh.write(content)
                self.assertEqual(cli(["catalog", self.root])[0], 2)

    def test_CHECK_states(self):
        path = os.path.join(self.root, "CATALOG.md")
        self.assertEqual(cli(["catalog", self.root, "--check"])[0], 1)  # missing
        self.assertEqual(run(["catalog", self.root, "--check"])[0], 1)  # same, in-process
        self.assertEqual(cli(["catalog", self.root])[0], 0)
        good = open(path, "rb").read()
        listing = sorted(os.listdir(self.root))
        self.assertEqual(cli(["catalog", self.root, "--check"])[0], 0)
        self.assertEqual(sorted(os.listdir(self.root)), listing)
        for bad in [good.replace(b"\n", b"\r\n"), b"\xef\xbb\xbf" + good, good[:-1], good + b"\n"]:
            with open(path, "wb") as fh:
                fh.write(bad)
            with self.subTest(n=len(bad)):
                self.assertEqual(cli(["catalog", self.root, "--check"])[0], 1)
                self.assertEqual(run(["catalog", self.root, "--check"])[0], 1)
                self.assertEqual(open(path, "rb").read(), bad)
        with open(path, "wb") as fh:
            fh.write(good)
        self.assertEqual(cli(["catalog", self.root, "--check", "--repo-url", URL])[0], 1)

    def test_CHECK_fails_on_lint_error_or_refusal(self):
        cli(["catalog", self.root])
        stray = os.path.join(self.root, "skills", "stray.md")
        open(stray, "w").close()
        self.assertEqual(cli(["catalog", self.root, "--check"])[0], 1)
        self.assertEqual(run(["catalog", self.root, "--check"])[0], 1)
        os.remove(stray)
        reg = os.path.join(self.root, "registry", "ab.yaml")
        text = open(reg, encoding="utf-8").read()
        with open(reg, "w", newline="\n") as fh:
            fh.write(text.replace("owner: owner-ab", "owner: me@x"))
        self.assertEqual(cli(["catalog", self.root, "--check"])[0], 1)

    def test_catalog_is_directory_or_link(self):
        os.makedirs(os.path.join(self.root, "CATALOG.md"))
        self.assertEqual(cli(["catalog", self.root])[0], 1)
        self.assertEqual(cli(["catalog", self.root, "--check"])[0], 1)
        shutil.rmtree(os.path.join(self.root, "CATALOG.md"))
        target = os.path.join(self.root, "elsewhere.md")
        open(target, "w").close()
        try:
            os.symlink(target, os.path.join(self.root, "CATALOG.md"))
        except (OSError, NotImplementedError):
            self.skipTest("symlinks not permitted (recorded skip)")
        self.assertEqual(cli(["catalog", self.root])[0], 1)
        self.assertEqual(open(target, "rb").read(), b"")

    def test_permission_error_message(self):
        path = os.path.join(self.root, "CATALOG.md")
        with open(path, "wb") as fh:
            fh.write(b"old\n")
        os.chmod(path, stat.S_IREAD)
        self.addCleanup(os.chmod, path, stat.S_IWRITE | stat.S_IREAD)
        code, err = cli(["catalog", self.root])
        if code == 0:
            self.skipTest("running with rights that ignore read-only (recorded skip)")
        self.assertEqual(code, 1)
        self.assertIn(b"close it in other programs", err)
        self.assertEqual(open(path, "rb").read(), b"old\n")

    def test_exit_codes(self):
        self.assertEqual(cli(["catalog", os.path.join(REPO, "nope")])[0], 2)
        self.assertEqual(cli(["catalog", self.root])[0], 0)

    def test_crash_fails_closed(self):
        wrapper = ("import sys; sys.path.insert(0, %r); import skillbook as s\n"
                   "def boom(*a, **k): raise RuntimeError('x')\n"
                   "s.render_catalog = boom\nsys.exit(s.main(['catalog', %r]))\n") % (os.path.dirname(SCRIPT), self.root)
        p = subprocess.run([sys.executable, "-c", wrapper], capture_output=True)
        self.assertEqual(p.returncode, 1)
        self.assertIn(b"catalog crashed", p.stderr)


# --------------------------------------------------------------------------- repo files
class TestRepoFiles(unittest.TestCase):
    def test_gitattributes_keeps_catalog_lf(self):
        self.assertIn("CATALOG.md text eol=lf", open(os.path.join(REPO, ".gitattributes")).read().splitlines())

    def test_templates_present(self):
        t = open(os.path.join(REPO, ".github", "ISSUE_TEMPLATE", "skill-feedback.md"), encoding="utf-8").read()
        self.assertIn("labels: skill-feedback", t)
        self.assertIn('title: "skill: "', t)
        p = open(os.path.join(REPO, ".github", "pull_request_template.md"), encoding="utf-8").read()
        self.assertIn("catalog --check", p)

    def test_live_catalog_is_current(self):
        self.assertEqual(cli(["catalog", REPO, "--check"])[0], 0)


if __name__ == "__main__":
    unittest.main()
