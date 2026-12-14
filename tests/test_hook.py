"""FIX-HOOK: the state-system hook must judge the commit being made, not the previous one.

Each test builds a throwaway Git repository, installs tooling/commit-msg and makes real commits.
"""
import os
import shutil
import subprocess
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
HOOK = os.path.join(REPO, "tooling", "commit-msg")


@unittest.skipUnless(shutil.which("git"), "git not installed")
class TestCommitMsgHook(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.git("init", "-q")
        for name, text in [("STATUS.md", "status\n"), ("MEMORY.md", "memory\n"), ("BLOCKERS.md", "No active blockers\n"),
                           (".gitignore", ".session-lock\n"), ("a.txt", "a\n")]:
            self.write(name, text)
        self.git("add", "-A")
        self.assertEqual(self.commit("init").returncode, 0)  # before the hook is installed
        hooks = os.path.join(self.d, ".git", "hooks")
        shutil.copy(HOOK, os.path.join(hooks, "commit-msg"))
        os.chmod(os.path.join(hooks, "commit-msg"), 0o755)

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def write(self, name, text):
        with open(os.path.join(self.d, name), "w", newline="\n") as f:
            f.write(text)

    def git(self, *args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                               "-c", "core.autocrlf=false", *args], cwd=self.d, capture_output=True, text=True)

    def commit(self, msg):
        return self.git("commit", "-q", "-m", msg)

    def change(self, name):
        self.write(name, name + " " + str(time.time()) + "\n")
        self.git("add", name)

    def test_docs_commit_after_step_commit_is_not_blocked(self):
        self.change("STATUS.md")
        self.assertEqual(self.commit("step: X-001 a step").returncode, 0)
        self.change("a.txt")
        r = self.commit("docs: a doc change")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_step_commit_without_state_files_is_blocked(self):
        self.change("a.txt")
        r = self.commit("docs: first")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.change("a.txt")
        r = self.commit("step: X-002 forgot the state files")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("MEMORY.md or STATUS.md", r.stdout + r.stderr)

    def test_step_commit_with_status_staged_passes(self):
        self.change("a.txt")
        self.change("STATUS.md")
        r = self.commit("wip: X-003 with state")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_feat_commit_with_stale_status_is_blocked(self):
        old = time.time() - 2 * 3600
        os.utime(os.path.join(self.d, "STATUS.md"), (old, old))
        self.change("a.txt")
        r = self.commit("feat: X stale status")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("STATUS.md not updated", r.stdout + r.stderr)

    def test_staged_session_lock_is_blocked(self):
        self.write(".session-lock", "lock\n")
        self.git("add", "-f", ".session-lock")
        self.change("STATUS.md")
        r = self.commit("wip: X-004 lock staged")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn(".session-lock is staged", r.stdout + r.stderr)

    def test_blocked_message_never_suggests_bypass(self):
        self.change("a.txt")
        r = self.commit("step: X-005 blocked")
        self.assertNotEqual(r.returncode, 0)
        self.assertNotIn("--no-verify", r.stdout + r.stderr)
        with open(HOOK, encoding="utf-8") as f:
            self.assertNotIn("--no-verify to override", f.read())


if __name__ == "__main__":
    unittest.main()
