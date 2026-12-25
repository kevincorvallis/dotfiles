"""Behavioral tests for obsidian-sync; each run uses throwaway repos and a fake osascript.

Run from the repository root with:
    python3 -m unittest discover -s tests -p 'test_obsidian_sync.py' -v
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "bin" / "obsidian-sync"


@unittest.skipUnless(shutil.which("zsh"), "zsh not installed")
class ObsidianSyncTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name).resolve()
        self.vault = self.home / "vault"
        self.gitdir = self.home / "vault.git"
        self.origin = self.home / "origin.git"
        self.banner = self.home / "banner"
        config = self.home / "gitconfig"
        config.write_text("[user]\nname = t\nemail = t@example.com\n[init]\ndefaultBranch = main\n")
        self.env = {
            "HOME": str(self.home),
            "PATH": os.environ["PATH"],
            "GIT_CONFIG_GLOBAL": str(config),
            "GIT_CONFIG_SYSTEM": "/dev/null",
            "OBSIDIAN_VAULT": str(self.vault),
            "OBSIDIAN_GIT_DIR": str(self.gitdir),
        }
        fake = self.home / ".local" / "bin" / "osascript"
        fake.parent.mkdir(parents=True)
        fake.write_text(f'#!/bin/sh\nfor a; do :; done\nprintf "%s\\n" "$a" >> "{self.banner}"\n')
        fake.chmod(0o755)
        self.vault.mkdir()
        self.git("init", "-q", "--bare", str(self.origin))
        self.git("init", "-q", f"--separate-git-dir={self.gitdir}", str(self.vault))
        (self.vault / ".git").unlink()  # like the real vault: its own .git is not the one in use
        self.write("note.md", "one\n")
        self.vgit("remote", "add", "origin", str(self.origin))
        self.vgit("add", "-A")
        self.vgit("commit", "-qm", "base")
        self.vgit("push", "-qu", "origin", "main")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args, cwd=None):
        run = subprocess.run(["git", *args], cwd=cwd, env=self.env, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        return run.stdout.strip()

    def vgit(self, *args):
        return self.git(f"--git-dir={self.gitdir}", f"--work-tree={self.vault}", *args, cwd=self.vault)

    def write(self, name, text):
        (self.vault / name).write_text(text)

    def push_from_elsewhere(self, name, text):
        other = self.home / "other"
        self.git("clone", "-q", str(self.origin), str(other))
        (other / name).write_text(text)
        self.git("add", "-A", cwd=other)
        self.git("commit", "-qm", "elsewhere", cwd=other)
        self.git("push", "-q", cwd=other)

    def sync(self):
        return subprocess.run(["zsh", "-f", str(SCRIPT)], env=self.env, capture_output=True, text=True)

    def assert_failed(self, run, text):
        self.assertEqual(run.returncode, 1, run.stdout + run.stderr)
        self.assertIn(text, run.stdout)
        self.assertNotIn("vault clean", run.stdout)
        self.assertIn(text, self.banner.read_text())

    def on_origin(self, name):
        return self.git(f"--git-dir={self.origin}", "show", f"main:{name}")

    def test_new_and_edited_notes_reach_the_remote(self):
        self.write("note.md", "two\n")
        self.write('new "quoted" note.md', "new\n")
        run = self.sync()
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertEqual(self.on_origin("note.md"), "two")
        self.assertEqual(self.on_origin('new "quoted" note.md'), "new")
        self.assertFalse(self.banner.exists())

    def test_clean_vault_exits_zero(self):
        run = self.sync()
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertIn("vault clean", run.stdout)

    def test_remote_commits_merge_without_touching_local_notes(self):
        self.push_from_elsewhere("theirs.md", "theirs\n")
        self.write("mine.md", "mine\n")
        before = (self.vault / "mine.md").stat()
        run = self.sync()
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        after = (self.vault / "mine.md").stat()
        self.assertEqual((before.st_ino, before.st_mtime_ns), (after.st_ino, after.st_mtime_ns))
        self.assertEqual((self.vault / "theirs.md").read_text(), "theirs\n")
        self.assertEqual(self.on_origin("mine.md"), "mine")
        self.assertEqual(self.on_origin("theirs.md"), "theirs")

    def test_conflict_changes_no_note_and_keeps_the_commit(self):
        self.push_from_elsewhere("note.md", "theirs\n")
        self.write("note.md", "mine\n")
        self.assert_failed(self.sync(), "merge conflict with GitHub, no note changed: note.md")
        self.assertEqual((self.vault / "note.md").read_text(), "mine\n")
        self.assertEqual(self.vgit("show", "HEAD:note.md"), "mine")
        self.assertEqual(self.vgit("status", "--porcelain"), "")
        self.assertEqual(self.on_origin("note.md"), "theirs")

    def test_large_file_stops_before_the_commit(self):
        with open(self.vault / 'big "clip".mp4', "wb") as f:
            f.truncate(51_000_000)
        self.write("small.md", "small\n")
        head = self.vgit("rev-parse", "HEAD")
        self.assert_failed(self.sync(), 'Move or ignore: big "clip".mp4')
        self.assertEqual(self.vgit("rev-parse", "HEAD"), head)

    def add_ignore_rules(self):
        self.write(".gitignore", "*.key\n")
        self.vgit("add", "-A")
        self.vgit("commit", "-qm", "rules")
        self.vgit("push", "-q")
        self.write("server.key", "secret\n")
        self.write("note.md", "two\n")

    def test_unreadable_ignore_file_stops_before_the_commit(self):
        # iCloud can offload .gitignore; git then drops every rule and says nothing.
        self.add_ignore_rules()
        (self.vault / ".gitignore").chmod(0)
        head = self.vgit("rev-parse", "HEAD")
        self.assert_failed(self.sync(), "cannot read .gitignore")
        self.assertEqual(self.vgit("rev-parse", "HEAD"), head)

    def test_committed_ignore_rules_hold_without_the_vault_copy(self):
        self.add_ignore_rules()
        (self.vault / ".gitignore").unlink()
        run = self.sync()
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertNotIn("server.key", self.vgit("ls-tree", "--name-only", "HEAD"))
        self.assertEqual(self.on_origin("note.md"), "two")

    def test_failed_git_status_is_not_a_clean_vault(self):
        self.write("note.md", "two\n")
        (self.gitdir / "index").write_bytes(b"not an index")
        self.assert_failed(self.sync(), "git status")

    def test_missing_git_folder_fails(self):
        shutil.rmtree(self.gitdir)
        self.assert_failed(self.sync(), "git folder not found")

    def test_unreachable_remote_fails_and_keeps_the_commit(self):
        self.write("note.md", "two\n")
        self.origin.rename(self.home / "gone.git")
        self.assert_failed(self.sync(), "git fetch")
        self.assertEqual(self.vgit("show", "HEAD:note.md"), "two")

    def test_rejected_push_fails(self):
        hook = self.origin / "hooks" / "pre-receive"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        self.write("note.md", "two\n")
        self.assert_failed(self.sync(), "git push")


if __name__ == "__main__":
    unittest.main()
