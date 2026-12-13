"""Deterministic sign-off validator for REQ-F12 (adapted from F05). Run from the repo root:
    python .engineering/requirements/F05/signoff.py
Writes .engineering/requirements/F05/evidence.json and prints PASS, CONDITIONAL or FAIL.
CONDITIONAL = every mandatory gate passes, but ledger items are pending outside approval.
"""
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = os.getcwd()
REQ = os.path.join(ROOT, ".engineering", "requirements", "F12")


def sha(path):
    with open(os.path.join(ROOT, path), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def run(args):
    p = subprocess.run([sys.executable] + args, capture_output=True, text=True, cwd=ROOT)
    return p.returncode, p.stdout + p.stderr


gates, pending = [], []


def gate(name, ok, detail=""):
    gates.append({"gate": name, "pass": bool(ok), "detail": detail})


spec = open(os.path.join(REQ, "spec.md"), encoding="utf-8").read()
gate("spec frozen at rev 4", "Spec revision: 4 — FROZEN" in spec)

code, out = run(["-m", "unittest", "tests.test_catalog", "tests.test_lint"])
m = re.search(r"Ran (\d+) tests", out)
skips = re.search(r"skipped=(\d+)", out)
gate("catalog suite + lint regression", code == 0,
     "%s tests, %s skipped" % (m.group(1) if m else "?", skips.group(1) if skips else "0"))

code, out = run(["-m", "unittest", "tests.test_catalog_mutation", "tests.test_lint_mutation"])
gate("mutation qualification (6 catalog mutants + 35 lint codes killed)", code == 0)

code, out = run(["scripts/skillbook.py", "catalog", "--check"])
gate("live CATALOG.md is current (catalog --check exit 0)", code == 0, out.strip())
code, out = run(["scripts/skillbook.py", "lint"])
gate("live skills/: lint exit 0", code == 0, out.strip().splitlines()[-1] if out.strip() else "")

ledger = open(os.path.join(REQ, "review-ledger.md"), encoding="utf-8").read()
rows = [r for r in ledger.splitlines() if re.match(r"\| R\d-\d\d ", r)]
bad = [r.split("|")[1].strip() for r in rows if not re.search(r"ACCEPTED|REJECTED_WITH_EVIDENCE|DEFERRED|BLOCKED", r)]
gate("review ledger: every finding dispositioned (%d findings)" % len(rows), not bad, ", ".join(bad))
for r in rows:
    if "pending" in r or "PARTIAL" in r or "BLOCKED" in r:
        pending.append(r.split("|")[1].strip() + ": " + r.split("|")[5].strip())

defects = open(os.path.join(REQ, "defects.md"), encoding="utf-8").read()
open_defects = [r.split("|")[1].strip() for r in defects.splitlines() if re.match(r"\| [DTQ]-", r) and "fixed" not in r]
gate("no open defects", not open_defects, ", ".join(open_defects))

dirty = subprocess.run(["git", "status", "--porcelain", "scripts", "tests", "CATALOG.md"], capture_output=True, text=True, cwd=ROOT).stdout
gate("evidence matches committed code (scripts/, tests/ clean)", not dirty.strip(), dirty.strip())

ok = all(g["pass"] for g in gates)
verdict = "FAIL" if not ok else ("CONDITIONAL" if pending else "PASS")
evidence = {
    "requirement": "F12",
    "python": sys.version.split()[0],
    "hashes": {p: sha(p) for p in ["scripts/skillbook.py", "tests/test_catalog.py", "tests/test_catalog_mutation.py", "CATALOG.md"]},
    "gates": gates, "pending_outside_approval": pending, "verdict": verdict,
}
with open(os.path.join(REQ, "evidence.json"), "w", encoding="utf-8") as fh:
    json.dump(evidence, fh, indent=1, sort_keys=True)
for g in gates:
    print("%s  %s  %s" % ("PASS" if g["pass"] else "FAIL", g["gate"], g["detail"]))
for p in pending:
    print("PENDING  " + p)
print("VERDICT: " + verdict)
sys.exit(0 if ok else 1)
