"""Content tests for repo templates (REQ-F08 and later document features)."""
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


def norm(s):
    return re.sub(r"\s+", " ", s.replace("`", "").strip(" .;").lower())


# Deliberate rewordings: PLAYBOOK clause -> wording used in the template
REWORDED = {
    "i read every file in the folder, not just the diff": "i read every file in the skill folder, not just the diff",
    "for lane b, every technical claim traces to a public source in references/":
        "every technical claim traced to a public source in references/",
    "allowed-tools read-only": "allowed-tools is read-only",
}


class TestPrTemplate(unittest.TestCase):
    def setUp(self):
        self.t = read(".github", "pull_request_template.md")
        self.boxes = [norm(l[6:]) for l in self.t.splitlines() if l.startswith("- [ ] ")]

    def test_every_clause_of_every_playbook_reviewer_item_is_in_a_checkbox(self):
        bullets = playbook_reviewer_bullets()
        self.assertEqual(len(bullets), 10, "PLAYBOOK §7a.3 changed: update the PR template and this test")
        for b in bullets:
            for clause in (norm(c) for c in b.split(";")):
                want = REWORDED.get(clause, clause)
                self.assertTrue(any(want in box for box in self.boxes), "missing clause: " + clause)

    def test_instructions_are_code_box_is_complete(self):
        box = next(b for b in self.boxes if "instructions are code" in b)
        for word in ["install", "fetch", "send data out", "permissions", "settings", "hooks", "other skills",
                     "confirmations", "hide actions", "body, references, examples and frontmatter"]:
            self.assertIn(word, box)

    def test_reviewer_evidence_rules(self):
        self.assertIn('any "no" or "unsure" blocks the merge', self.t)
        first = next(b for b in self.boxes if "secret scanner" in b)
        self.assertIn("from origin/main against this pull request's head", first)
        self.assertIn("an approval without that output is invalid", first)
        self.assertIn("into your approving review, not this description", self.t)
        self.assertTrue(any("every lint flag is explained" in b for b in self.boxes))

    def test_script_conditions_box(self):
        box = next(b for b in self.boxes if "if the skill has scripts/" in b)
        for phrase in ["standard library only", "pinned with hashes", "sca", "no network", "no install at runtime",
                       "stated output folder", "no obfuscation", "under 300 lines", "security contact and one co-author"]:
            self.assertIn(phrase, box)

    def test_author_checks(self):
        for phrase in ["skillbook.py lint exits 0", "catalog --check exits 0", "verified_tool, verified_model, verified_date"]:
            self.assertTrue(any(phrase in b for b in self.boxes), phrase)

    def test_playbook_says_gate_runs_from_main(self):
        self.assertIn("from `origin/main` against the PR head", read("docs", "PLAYBOOK.md"))


def codeowners_regex(pattern):
    """GitHub CODEOWNERS (gitignore-style) subset: leading / anchors, * = one segment part, trailing / = directory."""
    anchored = pattern.startswith("/") or "/" in pattern.rstrip("/")
    p = pattern.strip("/")
    rx = re.escape(p).replace(r"\*\*", ".*").replace(r"\*", "[^/]*")
    if pattern == "*":
        return re.compile(r".*")
    if pattern.endswith("/"):
        rx += r"/.*"
    else:
        rx += r"(/.*)?"
    return re.compile(rx if anchored else r"(.*/)?" + rx)


class TestCodeowners(unittest.TestCase):
    def setUp(self):
        self.rules = []
        for line in read(".github", "CODEOWNERS").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                pattern, *owners = line.split()
                self.rules.append((pattern, owners))

    def owners_for(self, path):
        hit = None
        for pattern, owners in self.rules:  # last match wins
            if codeowners_regex(pattern).fullmatch(path):
                hit = (pattern, owners)
        return hit

    def test_matcher_semantics(self):
        self.assertTrue(codeowners_regex("/skills/*/scripts/").fullmatch("skills/a/scripts/sub/x.py"))
        self.assertFalse(codeowners_regex("/skills/*/scripts/").fullmatch("skills/a/b/scripts/x.py"))
        self.assertFalse(codeowners_regex("/skills/*/scripts/").fullmatch("skills/a/Scripts/x.py"))
        self.assertFalse(codeowners_regex("/scripts/").fullmatch("skills/a/scripts/x.py"))

    def test_rules_have_owners(self):
        self.assertTrue(self.rules)
        for pattern, owners in self.rules:
            self.assertTrue(owners and all(re.fullmatch(r"@[A-Za-z0-9-]+(/[A-Za-z0-9-]+)?", o) for o in owners), pattern)

    def test_protected_paths(self):
        cases = {"README.md": "*", "scripts/skillbook.py": "/scripts/", "tests/test_lint.py": "/tests/",
                 "tooling/gen_hidden_ranges.py": "/tooling/", ".github/CODEOWNERS": "/.github/",
                 "skills/x/scripts/run.py": "/skills/*/scripts/", "skills/x/scripts/sub/y.py": "/skills/*/scripts/",
                 "skills/x/SKILL.md": "*"}
        for path, rule in cases.items():
            self.assertEqual(self.owners_for(path)[0], rule, path)

    @unittest.expectedFailure
    def test_default_rule_has_two_distinct_owners(self):
        """Expected to fail until the pilot co-authors' handles are confirmed (an author cannot approve their own PR)."""
        self.assertGreaterEqual(len(set(self.owners_for("README.md")[1])), 2)


if __name__ == "__main__":
    unittest.main()


class TestContributing(unittest.TestCase):
    def setUp(self):
        self.t = read("CONTRIBUTING.md")
        self.low = norm(self.t.replace("**", ""))

    def test_sections(self):
        for h in ["## What you may write about", "## Never include", "## Write it", "## Instructions are code",
                  "## Check it", "## Open a pull request", "## After it is merged"]:
            self.assertIn(h, self.t)

    def test_every_playbook_section6_rule_is_covered(self):
        sec = read("docs", "PLAYBOOK.md").split("## 6. Authoring standard", 1)[1].split("\n## 7.", 1)[0]
        rules = re.findall(r"^\d+\. (.+)$", sec, re.M)
        self.assertEqual(len(rules), 8, "PLAYBOOK §6 changed: update CONTRIBUTING and this test")
        anchors = ["one job per skill", "the description says when to use it", "body: numbered steps",
                   "scripts only if", "one worked example", "capability fields", "stay in an open lane",
                   "owner and backup owner"]
        guide_rules = re.findall(r"^\d+\. \*\*(.+?)\*\*", self.t, re.M)
        self.assertEqual(len(guide_rules), 8)
        for a in anchors:
            self.assertIn(a, self.low)

    def test_lanes_export_and_prohibited(self):
        for phrase in ["lane a (open now)", "lane b (only once approved in writing; not open yet", "closed:",
                       "export control", "credentials, tokens or keys", "source: synthetic", "no @, no email"]:
            self.assertIn(phrase, self.low)

    def test_safety_rules(self):
        for phrase in ["install software", "fetch urls", "send data anywhere", "change permissions, settings, hooks or other skills",
                       "turn off confirmations", "hide anything", "outbound: none", "executes: no",
                       "touches_private_data: customer is never allowed"]:
            self.assertIn(phrase, self.low)

    def test_commands_and_flows(self):
        for cmd in ["python scripts/skillbook.py lint --skill skills/<name>", "python scripts/skillbook.py lint ",
                    "python scripts/skillbook.py catalog ", "python scripts/skillbook.py catalog --check"]:
            self.assertIn(cmd, self.t)
        for phrase in ["labelled `incident`", "skill: <name>", "verified_date", "copy `templates/skill/` to `skills/<name>/`",
                       "`registry/<name>.yaml`", "Do not publish a skill directly from Cursor", "`reads_untrusted_input: yes`",
                       "under 300 characters", "no obfuscation", "security contact and a co-author must both approve"]:
            self.assertIn(phrase, self.t)

    def test_one_page(self):
        self.assertLessEqual(len(self.t.splitlines()), 130)

    def test_commands_in_guide_actually_work(self):
        import subprocess, sys
        script = os.path.join(REPO, "scripts", "skillbook.py")
        for args in (["lint"], ["lint", "--skill", os.path.join(REPO, "skills", "meeting-notes-to-actions")], ["catalog", "--check"]):
            self.assertEqual(subprocess.run([sys.executable, script] + args, capture_output=True, cwd=REPO).returncode, 0, args)


class TestPulseDoc(unittest.TestCase):
    def setUp(self):
        self.t = read("docs", "PULSE.md")

    def test_questions_and_notice_verbatim(self):
        for phrase in ["Did you use a skill from the pilot this week? (yes / no)",
                       "Roughly how many minutes did skills save you this week? (0, 1–15, 16–60, more than 60)",
                       "Do not include names, customer or project information.",
                       "It is voluntary and does not ask for your name or email",
                       "The form tool may still record technical details we cannot switch off",
                       "Answers are never used to assess individuals", "Raw answers are deleted by [date]",
                       "Questions: [pilot lead], [privacy contact]"]:
            self.assertIn(phrase, self.t)

    def test_contract_with_stopgo(self):
        src = read("scripts", "skillbook.py")
        header = re.search(r'PULSE_HEADER = "([^"]+)"', src).group(1)
        self.assertIn("\n   " + header + "\n", self.t)

    def test_privacy_rules(self):
        for phrase in ["never committed", "at least 5 responses", "fewer than 5 responses", "privacy contact",
                       "Delete the raw responses", "not** sent the form", "never used for go/no-go", "--counts",
                       "DPIA screening", "not the line manager or sponsor", "not counted in `sent`",
                       "everyone answers the same way", "Never export raw responses", "report only the count in each band"]:
            self.assertIn(phrase, self.t)

    def test_length(self):
        self.assertLessEqual(len(self.t.splitlines()), 80)


class TestIncidents(unittest.TestCase):
    def setUp(self):
        self.tpl = read(".github", "ISSUE_TEMPLATE", "incident.md")
        self.doc = read("docs", "INCIDENTS.md")

    def test_template(self):
        self.assertIn("labels: incident", self.tpl)
        self.assertIn('title: "incident: "', self.tpl)
        self.assertIn("Do NOT put sensitive content", self.tpl)
        self.assertIn("security contact and a co-author directly, the same day", self.tpl)
        self.assertIn("While this repo is public", self.tpl)
        self.assertIn("name the file and line only", self.tpl)
        self.assertIn("Has it reached anyone outside the pilot?", self.tpl)

    def test_playbook_7c_steps(self):
        for phrase in ["Anyone may report", "never penalised", "Within 1 working day", "Within 2 working days",
                       "same day", "rotates any exposed credential", "purge the content from history, forks and caches",
                       "record in the issue that the purge was done", "Post-incident note", "which control failed",
                       "skills/<name>/", "registry/<name>.yaml", "python scripts/skillbook.py catalog",
                       "While this repo is public, do not open an issue", "`taking this`", "the security contact owns it",
                       "`confirmed` or `not a finding`", "Only confirmed findings count", "start at the **first report**",
                       "**Contained** = the skill is gone", "The credential's owner rotates", "Search `skills/` for the skill's name",
                       "do not apply to Cursor installs (ADR-004)"]:
            self.assertIn(phrase, self.doc)

    def test_cursor_steps(self):
        for phrase in ["Cursor admin", "remove or block the skill in the team marketplace", "uninstall",
                       "published straight from Cursor's UI", "CURSOR_QUESTIONS D4"]:
            self.assertIn(phrase, self.doc)

    def test_evidence_items_match_stopgo(self):
        src = read("scripts", "skillbook.py")
        items = re.search(r'EVIDENCE_INTS = \(([^)]*)\)', src).group(1)
        for name in ("findings_reported", "findings_contained_2_days", "findings_reached_outside_pilot"):
            self.assertIn('"%s"' % name, items)
            self.assertIn("`%s`" % name, self.doc)

    def test_length(self):
        self.assertLessEqual(len(self.doc.splitlines()), 70)


class TestInstall(unittest.TestCase):
    def setUp(self):
        self.t = read("INSTALL.md")

    def test_matrix_columns_match_playbook(self):
        self.assertIn("| Tool | Supports Agent Skills? | User path | Project path | Shows token usage? | Verified by and date |", self.t)
        pb = read("docs", "PLAYBOOK.md")
        self.assertIn("tool | supports Agent Skills? | user path | project path | shows token usage? | verified by and date", pb)
        self.assertIn("| Cursor (Teams/Enterprise, team marketplace) |", self.t)

    def test_cursor_steps_marked_confirm(self):
        for qid in ("B7", "B5", "D2", "D4", "E5"):
            self.assertIn(qid, self.t)
        for line in self.t.splitlines():
            if "Cursor" in line and any(w in line for w in ("menu", "path", "labels", "update")):
                self.assertIn("Confirm", line, line)

    def test_rules_and_links(self):
        for phrase in ["Do not use Cursor's Publish button", "docs/MEASURE.md", "CONTRIBUTING.md", "docs/CURSOR_QUESTIONS.md",
                       "docs/INCIDENTS.md", "NO TOKEN CLAIM", "Install only the skills you use", "proposed until the hands-on check",
                       "Cursor enters pilot scope when", "name the skill in your request", "Paste `tests/example-input.md`",
                       "`verified_tool`, `verified_model`, `verified_date`"]:
            self.assertIn(phrase, self.t)
        self.assertNotIn("e.g. a `skills` folder", self.t)
        qs = read("docs", "CURSOR_QUESTIONS.md")
        self.assertIn("| B7 |", qs)
        for phrase in []:
            self.assertIn(phrase, self.t)

    def test_contributing_link_resolves(self):
        self.assertIn("INSTALL.md", read("CONTRIBUTING.md"))
        self.assertTrue(os.path.exists(os.path.join(REPO, "INSTALL.md")))


class TestSeedSkills(unittest.TestCase):
    """REQ-F16: 15 Lane A seed skills; lint clean apart from expected flags."""

    def test_count_lanes_and_flags(self):
        import subprocess, sys, json
        names = sorted(os.listdir(os.path.join(REPO, "skills")))
        self.assertGreaterEqual(len(names), 15)
        script = os.path.join(REPO, "scripts", "skillbook.py")
        p = subprocess.run([sys.executable, script, "lint", "--json"], capture_output=True, cwd=REPO)
        self.assertEqual(p.returncode, 0)
        doc = json.loads(p.stdout)
        unexpected = [f for f in doc["findings"] if f["code"] not in ("F-PLACEHOLDER", "F-UNVERIFIED", "I-TOKENS")
                      and not (f["code"] == "F-INJECT" and f["path"] == "skills/pr-description-from-diff/tests/example-input.md")]
        self.assertEqual(unexpected, [])
        for n in names:
            reg = read("registry", n + ".yaml")
            dom = re.search(r"^domain: (\S+)", reg, re.M).group(1)
            self.assertIn(dom, {"writing", "code-review", "scripting", "data-analysis", "it-and-admin"}, n)  # Lane A only
            exp = read("skills", n, "tests", "expected.md")
            self.assertGreaterEqual(exp.count("- [ ] "), 4, n)
            self.assertTrue(read("skills", n, "tests", "example-input.md").startswith("Source: synthetic"), n)


class TestSignoffPackage(unittest.TestCase):
    def setUp(self):
        self.t = read("docs", "SIGNOFF_PACKAGE.md")

    def test_all_phase2_sections(self):
        for h in ["## 1. What we ask for", "## 2. Results (measured, not self-reported)", "## 3. Adoption (self-reported)",
                  "## 4. Architecture", "## 5. Threat model and controls", "## 6. Data rules and the product-flow request",
                  "## 7. Export control", "## 8. Privacy", "## 9. Hosting and use-existing-vs-build", "## 10. Support model and governance",
                  "## 11. Exit plan"]:
            self.assertIn(h, self.t)

    def test_results_slots_name_the_tools(self):
        self.assertIn("python scripts/skillbook.py measure", self.t)
        self.assertIn("python scripts/skillbook.py stopgo", self.t)
        self.assertIn("[fill from pilot:", self.t)
        self.assertIn("self-reported", self.t)

    def test_controls_and_exit(self):
        for phrase in ["Instructions treated as code", "Capability rule", "from `main`", "docs/INCIDENTS.md",
                       "plain SKILL.md folders in Git", "Owner:** the pilot's sponsor", "Confirm"]:
            self.assertIn(phrase, self.t)
        self.assertNotIn("TODO", self.t)
        # review F22: no overclaims
        self.assertNotIn("visible only to named members", self.t)
        self.assertNotIn("cannot weaken its own gate", self.t)
        self.assertNotIn("anonymous", self.t.lower())
        for phrase in ["public on GitHub.com", "Required code-owner review", "**not yet set**", "Known limits", "| Status |",
                       "Not in place; no waiver yet", "| Decision | Approver | Preconditions | Options |", "As of:**"]:
            self.assertIn(phrase, self.t)
        self.assertLessEqual(len(self.t.splitlines()), 120)


class TestGuides(unittest.TestCase):
    """Agent and human guides: present, linked, and carrying the hard rules."""

    def test_agents_md_hard_rules(self):
        t = read("AGENTS.md")
        # only the rules whose loss would be unsafe; wording elsewhere may change freely
        for phrase in ["Never push to `main`", "Never use `--no-verify`", "Do only the task in your brief",
                       "do not create `.session-lock`"]:
            self.assertIn(phrase, t)

    def test_paths_named_in_agents_md_exist(self):
        t = read("AGENTS.md")
        for path in re.findall(r"`((?:docs|scripts|tests|tooling|\.github|dashboard)/[A-Za-z0-9_./-]+|[A-Z_]+\.md)`", t):
            if "<" in path or path in ("SKILL.md", "tests/example-input.md", "tests/expected.md"):  # per-skill names
                continue
            self.assertTrue(os.path.exists(os.path.join(REPO, path.rstrip("/"))), path)

    def test_cursor_rule_points_to_agents_md(self):
        t = read(".cursor", "rules", "skillbook.mdc")
        self.assertTrue(t.startswith("---\n"))
        self.assertIn("alwaysApply: true", t)
        self.assertIn("AGENTS.md", t)

    def test_readme_and_maintaining_link_everything(self):
        r = read("README.md")
        for f in ["CATALOG.md", "INSTALL.md", "CONTRIBUTING.md", "docs/INCIDENTS.md", "docs/MAINTAINING.md", "AGENTS.md", "docs/PLAYBOOK.md"]:
            self.assertIn(f, r)
            self.assertTrue(os.path.exists(os.path.join(REPO, f)), f)
        m = read("docs", "MAINTAINING.md")
        self.assertIn("AGENTS.md", m)
        self.assertTrue(os.path.exists(os.path.join(REPO, "dashboard", "README.md")))


class TestSnpsHandoff(unittest.TestCase):
    """The handoff form asks every open question, and keeps confidential detail out of what comes back."""

    def test_every_cursor_question_is_asked(self):
        h = read("docs", "SNPS_HANDOFF.md")
        ids = re.findall(r"^\| ([A-H][0-9]+) \|", read("docs", "CURSOR_QUESTIONS.md"), re.M)
        self.assertGreaterEqual(len(ids), 36)
        for qid in ids:
            self.assertRegex(h, r"(?m)(^| / |^- )" + qid + r" ", qid)
        for n in range(1, 11):
            self.assertIn("- P%d " % n, h)

    def test_privacy_and_no_push_rules(self):
        h = read("docs", "SNPS_HANDOFF.md")
        for phrase in ["never push to github.com from this network", "INTERNAL_NOTES.md", "Never guess", "by role"]:
            self.assertIn(phrase, h)
