"""Behavioral tests for skill-check; each run uses a throwaway HOME.

Run from the repository root with:
    python3 -m unittest discover -s tests -p 'test_skill_check.py' -v
"""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
RUNNER = REPO / "bin" / "skill-check"
GOOD = "---\ndescription: Use when a test needs a good skill.\n---\nDo the thing.\n"


class SkillCheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name).resolve() / "home"
        self.project = Path(self.tmp.name).resolve() / "vault"
        (self.home / ".claude").mkdir(parents=True)
        (self.project / ".claude").mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, root, rel, text=GOOD):
        path = root / ".claude" / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def check(self, *args):
        env = dict(os.environ, HOME=str(self.home))
        return subprocess.run([sys.executable, "-B", str(RUNNER), *args],
                              capture_output=True, text=True, env=env)

    def assertClean(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def assertFault(self, result, kind, *words):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        lines = [l for l in result.stdout.splitlines() if ": " + kind + ": " in l]
        self.assertTrue(lines, "no %s in: %s" % (kind, result.stdout))
        for word in words:
            self.assertIn(word, lines[0])

    # ---------- hidden copies ----------

    def test_personal_command_hides_a_different_project_command(self):
        self.write(self.home, "commands/log.md")
        self.write(self.project, "commands/log.md", GOOD + "Newer rule.\n")
        self.assertFault(self.check("--project", str(self.project)), "hidden", "log", str(self.project))

    def test_personal_skill_hides_a_project_command(self):
        self.write(self.home, "skills/log/SKILL.md")
        self.write(self.project, "commands/log.md", GOOD + "Newer rule.\n")
        self.assertFault(self.check("--project", str(self.project)), "hidden", "log")

    def test_identical_copies_are_not_a_fault(self):
        self.write(self.home, "commands/log.md")
        self.write(self.project, "commands/log.md")
        self.assertClean(self.check("--project", str(self.project)))

    def test_personal_command_that_defers_to_the_project_copy_is_fine(self):
        self.write(self.home, "commands/log.md", GOOD + "If `.claude/commands/log.md` exists here, follow it.\n")
        self.write(self.project, "commands/log.md", GOOD + "Newer rule.\n")
        self.assertClean(self.check("--project", str(self.project)))

    def test_deferring_to_another_command_does_not_count(self):
        self.write(self.home, "commands/log.md", GOOD + "See `.claude/commands/blog.md`.\n")
        self.write(self.project, "commands/log.md", GOOD + "Newer rule.\n")
        self.assertFault(self.check("--project", str(self.project)), "hidden", "log")

    def test_projects_come_from_the_config_file(self):
        self.write(self.home, "commands/log.md")
        self.write(self.project, "commands/log.md", GOOD + "Newer rule.\n")
        conf = self.home / ".config" / "skill-check" / "projects"
        conf.parent.mkdir(parents=True)
        conf.write_text("# vaults\n\n%s\n" % self.project, encoding="utf-8")
        self.assertFault(self.check(), "hidden", "log")

    def test_a_missing_project_is_a_fault_not_a_clean_pass(self):
        self.write(self.home, "commands/log.md")
        self.assertFault(self.check("--project", str(self.project / "gone")), "missing-project", "gone")

    # ---------- files that never load ----------

    def test_loose_file_in_skills_never_loads(self):
        self.write(self.home, "skills/atlas.md")
        self.assertFault(self.check(), "never-loads", "atlas.md")

    def test_skill_folder_without_skill_md_never_loads(self):
        self.write(self.home, "skills/atlas/notes.md")
        self.assertFault(self.check(), "never-loads", "atlas")

    def test_managed_and_hidden_folders_are_skipped(self):
        self.write(self.home, "skills/.trash/old/notes.md")
        (self.home / ".claude/skills/synced").mkdir(parents=True)
        self.assertClean(self.check())

    # ---------- descriptions ----------

    def test_quote_line_as_description_is_a_fault(self):
        self.write(self.home, "commands/log.md", "> **Root**: `x`\n\nAppend a note.\n")
        self.assertFault(self.check(), "description", "log.md")

    def test_plain_first_line_is_a_usable_description(self):
        self.write(self.home, "commands/log.md", "Append a note to today's page.\n\n## Steps\n")
        self.assertClean(self.check())

    def test_empty_file_has_no_description(self):
        self.write(self.home, "commands/log.md", "")
        self.assertFault(self.check(), "description", "log.md")

    def test_folded_and_quoted_descriptions_are_read(self):
        self.write(self.home, "skills/a/SKILL.md", "---\nname: a\ndescription: >\n  Use when folded\n  over lines.\n---\n# A\n")
        self.write(self.home, "skills/b/SKILL.md", "---\nname: b\ndescription: \"Use when: quoted.\"\n---\n# B\n")
        self.assertClean(self.check())

    def test_description_over_the_listing_limit_is_a_fault(self):
        self.write(self.home, "commands/ok.md", "---\ndescription: %s\n---\nx\n" % ("a" * 1536))
        self.assertClean(self.check())
        self.write(self.home, "commands/long.md", "---\ndescription: %s\n---\nx\n" % ("a" * 1537))
        self.assertFault(self.check(), "description", "long.md", "1537")

    # ---------- dead paths ----------

    def test_missing_home_path_is_a_fault_and_a_real_one_is_not(self):
        (self.home / "bin").mkdir()
        (self.home / "bin/tool").write_text("")
        self.write(self.home, "commands/ok.md", GOOD + "Run `~/bin/tool now`.\n")
        self.assertClean(self.check())
        self.write(self.home, "commands/bad.md", GOOD + "Run `~/bin/gone`.\n")
        self.assertFault(self.check(), "dead-path", "bad.md", "~/bin/gone")

    def test_escaped_and_quoted_spaces_and_placeholders(self):
        (self.home / "My Notes/a").mkdir(parents=True)
        self.write(self.home, "commands/ok.md", GOOD
                   + "Read `~/My\\ Notes/a`, `~/My Notes/a/`, `~/out/<run>/`, `~/logs/YYYY-MM.md` and `~/x/*.md`.\n")
        self.assertClean(self.check())

    def test_optional_path_is_not_a_fault(self):
        self.write(self.home, "commands/ok.md", GOOD + "Read `~/docs/guide.md` when available.\n")
        self.assertClean(self.check())

    def test_state_files_are_made_at_run_time_so_they_are_not_dead(self):
        self.write(self.home, "commands/ok.md", GOOD + "Read `~/.local/state/app/last.json`.\n")
        self.assertClean(self.check())

    # ---------- files it cannot read ----------

    def test_an_unreadable_file_is_a_fault_not_a_crash(self):
        self.write(self.home, "commands/log.md", GOOD + "Mine.\n")
        locked = self.write(self.project, "commands/log.md")
        locked.chmod(0)
        result = self.check("--project", str(self.project))
        self.assertFault(result, "unreadable", "log.md")
        self.assertNotIn("Traceback", result.stderr)

    # ---------- repo mode ----------

    def test_tree_mode_checks_a_repo_folder_and_skips_home_paths(self):
        tree = self.project / ".claude"
        self.write(self.project, "commands/ok.md", GOOD + "Run `~/bin/gone`.\n")
        self.assertClean(self.check("--tree", str(tree)))
        self.write(self.project, "skills/loose.md")
        self.assertFault(self.check("--tree", str(tree)), "never-loads", "loose.md")

    def test_an_empty_tree_is_an_error_not_a_pass(self):
        self.assertEqual(self.check("--tree", str(self.project / "none")).returncode, 2)

    def test_summary_counts_what_was_read(self):
        self.write(self.home, "commands/log.md")
        self.assertIn("1 file", self.check().stdout)


if __name__ == "__main__":
    unittest.main()
