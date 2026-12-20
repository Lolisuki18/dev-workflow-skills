#!/usr/bin/env python3
"""Automated tests for the helper scripts (stdlib unittest, no installs).

Run:  python -m unittest discover -s tests -v      (from the repo root)

Covers feature-plan-writer/scripts/init-plan.py and scripts/plan-gate.py.
Needs `git` on PATH (used to create throwaway repos in temp dirs).
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
INIT = REPO / "feature-plan-writer" / "scripts" / "init-plan.py"
GATE = REPO / "scripts" / "plan-gate.py"


def run(script, args, cwd, stdin=None, env=None):
    e = {**os.environ, **(env or {})}
    return subprocess.run(
        [sys.executable, str(script), *args],
        cwd=str(cwd), input=stdin, capture_output=True, text=True, env=e,
    )


def kv(stdout):
    out = {}
    for line in stdout.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            out.setdefault(k, v)
    return out


class TempRepo(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name).resolve()
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)

    def tearDown(self):
        self._td.cleanup()

    def init(self, *args, **kw):
        return run(INIT, list(args), self.root, **kw)

    def gitignore(self):
        p = self.root / ".gitignore"
        return p.read_text(encoding="utf-8") if p.exists() else None


class InitPlanTests(TempRepo):
    def test_numbering_is_sequential_and_slug_is_ascii(self):
        r1 = self.init("Đăng nhập người dùng")
        r2 = self.init("Học từ vựng")
        self.assertEqual(kv(r1.stdout)["plan_file"], "plan/001-dang-nhap-nguoi-dung.md")
        self.assertEqual(kv(r2.stdout)["plan_file"], "plan/002-hoc-tu-vung.md")

    def test_plan_file_has_header_and_draft_status(self):
        self.init("Demo")
        text = (self.root / "plan" / "001-demo.md").read_text(encoding="utf-8")
        self.assertIn("# 001 — Demo", text)
        self.assertIn("Status: Draft", text)
        self.assertIn("## 10. Resume point", text)

    def test_gitignore_created_added_and_not_duplicated(self):
        self.assertEqual(kv(self.init("A").stdout)["gitignore"], "created")
        self.assertEqual(kv(self.init("B").stdout)["gitignore"], "already")
        self.assertEqual(self.gitignore().count("plan/"), 1)

    def test_gitignore_keeps_existing_entries(self):
        (self.root / ".gitignore").write_text("node_modules", encoding="utf-8")  # no trailing newline
        self.assertEqual(kv(self.init("A").stdout)["gitignore"], "added")
        lines = self.gitignore().splitlines()
        self.assertEqual(lines, ["node_modules", "plan/"])

    def test_date_scheme_and_no_overwrite(self):
        r = self.init("Same", "--date")
        self.assertRegex(kv(r.stdout)["plan_file"], r"^plan/\d{4}-\d{2}-\d{2}-same\.md$")
        again = self.init("Same", "--date")
        self.assertEqual(again.returncode, 1)
        self.assertIn("already exists", again.stderr)

    def test_existing_date_plans_keep_date_scheme(self):
        self.init("First", "--date")
        r = self.init("Second")
        self.assertEqual(kv(r.stdout)["scheme"], "date")

    def test_status_approve_set_status_and_require_approved(self):
        self.assertEqual(self.init("--require-approved").returncode, 3)  # no plan at all
        self.init("Demo")
        self.assertEqual(kv(self.init("--status").stdout)["plan_status"], "Draft")
        self.assertEqual(self.init("--require-approved").returncode, 3)  # Draft blocks
        self.assertEqual(kv(self.init("--approve").stdout)["plan_status"], "Approved")
        self.assertEqual(self.init("--require-approved").returncode, 0)
        self.assertEqual(kv(self.init("--set-status", "In progress").stdout)["plan_status"], "In progress")
        self.assertEqual(self.init("--require-approved").returncode, 0)
        self.assertEqual(kv(self.init("--set-status", "Done").stdout)["plan_status"], "Done")
        self.assertEqual(self.init("--require-approved").returncode, 3)

    def test_set_status_rejects_unknown_value(self):
        self.init("Demo")
        self.assertNotEqual(self.init("--set-status", "Banana").returncode, 0)

    def test_status_targets_latest_plan(self):
        self.init("One")
        self.init("Two")
        self.init("--approve")
        one = (self.root / "plan" / "001-one.md").read_text(encoding="utf-8")
        two = (self.root / "plan" / "002-two.md").read_text(encoding="utf-8")
        self.assertIn("Status: Draft", one)
        self.assertIn("Status: Approved", two)

    def test_share_removes_ignore_line_and_keeps_others(self):
        (self.root / ".gitignore").write_text("node_modules\nplan/\n.env\n", encoding="utf-8")
        r = self.init("--check", "--share")
        self.assertEqual(kv(r.stdout)["gitignore"], "removed")
        self.assertEqual(self.gitignore().splitlines(), ["node_modules", ".env"])
        self.assertEqual(kv(self.init("--check", "--share").stdout)["gitignore"], "not-present")

    def test_share_before_first_plan_persists(self):
        self.init("--share")
        self.assertTrue((self.root / "plan" / ".shared").exists())
        r = self.init("First")
        self.assertEqual(kv(r.stdout)["gitignore"], "skipped-shared")
        self.assertIsNone(self.gitignore())

    def test_tracked_plan_dir_is_left_alone(self):
        self.init("Demo")
        subprocess.run(["git", "add", "-f", "plan/001-demo.md"], cwd=self.root, check=True)
        (self.root / ".gitignore").write_text("", encoding="utf-8")
        r = self.init("--check")
        self.assertEqual(kv(r.stdout)["gitignore"], "skipped-tracked")
        self.assertNotIn("plan/", self.gitignore())

    def test_check_is_read_only(self):
        (self.root / ".gitignore").write_text("node_modules", encoding="utf-8")
        r = self.init("--check")
        k = kv(r.stdout)
        self.assertEqual((k["gitignore"], k["plan_dir"], k["next_plan"]), ("would-add", "missing", "001"))
        self.assertEqual(self.gitignore(), "node_modules")
        self.assertFalse((self.root / "plan").exists())
        (self.root / ".gitignore").unlink()
        self.assertEqual(kv(self.init("--check").stdout)["gitignore"], "would-create")
        self.assertIsNone(self.gitignore())
        self.init("Demo")
        k = kv(self.init("--check").stdout)
        self.assertEqual((k["gitignore"], k["plan_dir"], k["next_plan"]), ("already", "exists", "002"))

    def test_gate_marker_toggle(self):
        self.init("--gate", "off")
        self.assertTrue((self.root / "plan" / ".no-gate").exists())
        self.init("--gate", "on")
        self.assertFalse((self.root / "plan" / ".no-gate").exists())


class LatestPlanTests(TempRepo):
    """init-plan.py and plan-gate.py must pick the same latest plan (numbered wins, by integer)."""

    def make(self, name, status):
        d = self.root / "plan"
        d.mkdir(exist_ok=True)
        (d / name).write_text(f"Status: {status}" + chr(10), encoding="utf-8")

    def gate(self):
        payload = json.dumps({"tool_input": {"file_path": str(self.root / "src" / "a.ts")},
                              "cwd": str(self.root)})
        return run(GATE, [], self.root, stdin=payload)

    def test_numbered_beats_dated_in_both_scripts(self):
        self.make("2026-11-01-old.md", "Approved")
        self.make("001-new.md", "Draft")
        self.assertEqual(kv(run(INIT, ["--status"], self.root).stdout)["plan_file"], "plan/001-new.md")
        self.assertEqual(self.gate().returncode, 2)

    def test_unpadded_numbers_sort_by_integer_in_both_scripts(self):
        self.make("9-a.md", "Approved")
        self.make("10-b.md", "Draft")
        self.assertEqual(kv(run(INIT, ["--status"], self.root).stdout)["plan_file"], "plan/10-b.md")
        self.assertEqual(self.gate().returncode, 2)

    def test_gate_stays_open_on_unreadable_plan(self):
        d = self.root / "plan"
        d.mkdir()
        (d / "001-x.md").write_bytes(bytes([255, 254, 0, 98]))
        self.assertEqual(self.gate().returncode, 0)


class SubfolderRootTests(TempRepo):
    """Project in a sub-folder of a larger git repo: plans must not land in the parent repo."""

    def setUp(self):
        super().setUp()
        (self.root / "plan").mkdir()
        (self.root / "plan" / "004-foreign.md").write_text("Status: Done\n", encoding="utf-8")
        self.proj = self.root / "app"
        self.proj.mkdir()

    def test_manifest_folder_is_root_not_git_toplevel(self):
        (self.proj / "pyproject.toml").write_text("[project]\n", encoding="utf-8")
        k = kv(run(INIT, ["Demo"], self.proj).stdout)
        self.assertEqual(k["plan_file"], "plan/001-demo.md")
        self.assertTrue((self.proj / "plan" / "001-demo.md").exists())
        self.assertFalse((self.root / "plan" / "005-demo.md").exists())

    def test_explicit_root_wins_and_cwd_mismatch_warns(self):
        k = kv(run(INIT, ["Demo", "--root", "."], self.proj).stdout)
        self.assertEqual(k["plan_file"], "plan/001-demo.md")
        self.assertTrue((self.proj / "plan" / "001-demo.md").exists())
        (self.proj / "src").mkdir()
        warn = kv(run(INIT, ["--check"], self.proj / "src").stdout)
        self.assertIn("warning", warn)
        self.assertEqual(warn["existing_plans"], "1")

    def test_find_root_same_in_gate_and_init(self):
        import importlib.util
        mods = []
        for name, path in (("ip", INIT), ("pg", GATE)):
            spec = importlib.util.spec_from_file_location(name, path)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            mods.append(m)
        (self.proj / "package.json").write_text("{}", encoding="utf-8")
        deep = self.proj / "src" / "x"
        deep.mkdir(parents=True)
        self.assertEqual(mods[0].find_root(deep), self.proj)
        self.assertEqual(mods[1].find_root(deep), self.proj)

    def test_gate_honors_plan_root_env(self):
        run(INIT, ["Demo", "--root", "."], self.proj)  # Draft plan inside the sub-project
        payload = json.dumps({"tool_input": {"file_path": str(self.proj / "src" / "a.py")},
                              "cwd": str(self.root)})
        self.assertEqual(run(GATE, [], self.root, stdin=payload).returncode, 0)
        self.assertEqual(run(GATE, [], self.root, stdin=payload, env={"PLAN_ROOT": str(self.proj)}).returncode, 2)

    def test_dockerfile_only_subfolder_is_root(self):
        (self.proj / "Dockerfile").write_text("FROM python:3\n", encoding="utf-8")
        (self.proj / "src").mkdir()
        k = kv(run(INIT, ["Demo"], self.proj / "src").stdout)
        self.assertEqual(k["plan_file"], "plan/001-demo.md")
        self.assertTrue((self.proj / "plan" / "001-demo.md").exists())

    def test_init_honors_plan_root_env(self):
        k = kv(run(INIT, ["Demo"], self.root, env={"PLAN_ROOT": str(self.proj)}).stdout)
        self.assertEqual(k["plan_file"], "plan/001-demo.md")
        self.assertTrue((self.proj / "plan" / "001-demo.md").exists())

    def test_go_rust_android_ios_markers_make_subfolder_the_root(self):
        import importlib.util
        mods = []
        for name, path in (("ip2", INIT), ("pg2", GATE)):
            spec = importlib.util.spec_from_file_location(name, path)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            mods.append(m)
        cases = (("go", "go.mod", "file"), ("rust", "Cargo.toml", "file"), ("android", "settings.gradle.kts", "file"),
                 ("ios-spm", "Package.swift", "file"), ("ios-xcode", "App.xcodeproj", "dir"),
                 ("ios-ws", "App.xcworkspace", "dir"), ("gowork", "go.work", "file"))
        for name, marker, kind in cases:
            proj = self.root / name
            deep = proj / "src" / "x"
            deep.mkdir(parents=True)
            if kind == "dir":
                (proj / marker).mkdir()
            else:
                (proj / marker).write_text("x\n", encoding="utf-8")
            for m in mods:
                self.assertEqual(m.find_root(deep), proj, (name, marker))

    def test_gate_warns_when_root_differs_from_cwd(self):
        (self.proj / "Dockerfile").write_text("FROM python:3\n", encoding="utf-8")
        (self.proj / "src").mkdir()
        payload = json.dumps({"tool_input": {"file_path": str(self.proj / "src" / "a.py")},
                              "cwd": str(self.proj / "src")})
        self.assertIn("warning=root differs from cwd", run(GATE, [], self.proj / "src", stdin=payload).stderr)


class PlanGateTests(TempRepo):
    def call(self, rel_path, env=None, raw=None):
        payload = raw if raw is not None else json.dumps({
            "tool_name": "Write",
            "tool_input": {"file_path": str(self.root / rel_path)},
            "cwd": str(self.root),
        })
        return run(GATE, [], self.root, stdin=payload, env=env)

    def test_no_plan_dir_allows(self):
        self.assertEqual(self.call("src/a.ts").returncode, 0)

    def test_draft_blocks_source_but_not_plan_or_gitignore(self):
        self.init("Demo")
        blocked = self.call("src/a.ts")
        self.assertEqual(blocked.returncode, 2)
        self.assertIn("Draft", blocked.stderr)
        self.assertEqual(self.call("plan/001-demo.md").returncode, 0)
        self.assertEqual(self.call(".gitignore").returncode, 0)

    def test_approved_and_in_progress_allow(self):
        self.init("Demo")
        self.init("--approve")
        self.assertEqual(self.call("src/a.ts").returncode, 0)
        self.init("--set-status", "In progress")
        self.assertEqual(self.call("src/a.ts").returncode, 0)

    def test_env_var_and_marker_bypass(self):
        self.init("Demo")
        self.assertEqual(self.call("src/a.ts", env={"PLAN_GATE": "off"}).returncode, 0)
        self.init("--gate", "off")
        self.assertEqual(self.call("src/a.ts").returncode, 0)
        self.init("--gate", "on")
        self.assertEqual(self.call("src/a.ts").returncode, 2)

    def test_fails_open_on_garbage_and_outside_project(self):
        self.init("Demo")
        self.assertEqual(self.call("src/a.ts", raw="not json").returncode, 0)
        outside = json.dumps({
            "tool_name": "Write",
            "tool_input": {"file_path": str(self.root.parent / "other" / "x.ts")},
            "cwd": str(self.root),
        })
        self.assertEqual(self.call("x", raw=outside).returncode, 0)

    def init(self, *args):
        return run(INIT, list(args), self.root)


VALIDATE = REPO / "scripts" / "validate-skills.py"


class ValidateTests(unittest.TestCase):
    def make_skill(self, root, review_line):
        d = Path(root) / "demo-skill"
        (d / "references").mkdir(parents=True)
        (d / "SKILL.md").write_text(
            '---\nname: demo-skill\ndescription: "Does demo things. Use when the user says \'run the demo\'. '
            'Do NOT use for others."\n---\nSee `references/rules.md`.\n', encoding="utf-8")
        (d / "references" / "rules.md").write_text(f"# Rules\n{review_line}\n", encoding="utf-8")

    def validate(self, root):
        return run(VALIDATE, ["--skills-dir", str(root)], REPO)

    def test_overdue_review_warns_but_does_not_fail(self):
        with tempfile.TemporaryDirectory() as td:
            self.make_skill(td, "Next review: 2000-01-01")
            r = self.validate(td)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("review overdue", r.stdout)

    def test_future_review_is_quiet_and_bad_date_warns(self):
        with tempfile.TemporaryDirectory() as td:
            self.make_skill(td, "Next review: 2999-01-01")
            self.assertNotIn("overdue", self.validate(td).stdout)
        with tempfile.TemporaryDirectory() as td:
            self.make_skill(td, "Next review: soon")
            self.assertIn("invalid 'Next review:'", self.validate(td).stdout)

    def test_non_english_description_fails_and_long_one_fails(self):
        with tempfile.TemporaryDirectory() as td:
            self.make_skill(td, "Next review: 2999-01-01")
            skill = Path(td) / "demo-skill" / "SKILL.md"
            skill.write_text(skill.read_text(encoding="utf-8").replace("run the demo", "xin chào"), encoding="utf-8")
            r = self.validate(td)
            self.assertEqual(r.returncode, 1)
            self.assertIn("English only", r.stdout)
        with tempfile.TemporaryDirectory() as td:
            self.make_skill(td, "Next review: 2999-01-01")
            skill = Path(td) / "demo-skill" / "SKILL.md"
            skill.write_text(skill.read_text(encoding="utf-8").replace("Does demo things.", "Does demo things " * 50), encoding="utf-8")
            r = self.validate(td)
            self.assertEqual(r.returncode, 1)
            self.assertIn("chars >", r.stdout)

    def test_repo_architecture_rules_have_review_dates(self):
        text = (REPO / "codebase-auditor" / "references" / "architecture-rules.md").read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^Last verified: \d{4}-\d{2}-\d{2}$")
        self.assertRegex(text, r"(?m)^Next review: \d{4}-\d{2}-\d{2}$")


INSTALL = REPO / "scripts" / "install.py"


class InstallTests(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.target = Path(self._td.name) / "skills"

    def tearDown(self):
        self._td.cleanup()

    def install(self, *args):
        return run(INSTALL, ["--target", str(self.target), *args], REPO)

    def test_dry_run_changes_nothing(self):
        r = self.install("--dry-run")
        self.assertEqual(r.returncode, 0)
        self.assertIn("would link dev-lifecycle", r.stdout)
        self.assertFalse(self.target.exists())

    def test_copy_installs_all_skills_and_is_idempotent(self):
        r = self.install("--copy")
        self.assertEqual(r.returncode, 0, r.stderr)
        for name in ("dev-lifecycle", "feature-plan-writer", "test-case-writer",
                     "codebase-auditor", "bug-investigator"):
            self.assertTrue((self.target / name / "SKILL.md").exists(), name)
        self.assertFalse((self.target / "scripts").exists())  # helper folders are not skills
        again = self.install("--copy")
        self.assertIn("exists", again.stdout)  # never overwrites

    def test_link_then_uninstall(self):
        r = self.install()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.target / "dev-lifecycle" / "SKILL.md").exists())
        self.assertIn("already linked", self.install().stdout)
        u = self.install("--uninstall")
        self.assertIn("removed   dev-lifecycle", u.stdout)
        self.assertFalse((self.target / "dev-lifecycle").exists())
        self.assertTrue((REPO / "dev-lifecycle" / "SKILL.md").exists())  # source untouched

    def test_only_installs_just_the_named_skills(self):
        r = self.install("--copy", "--only", "dev-lifecycle,not-in-this-repo")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.target / "dev-lifecycle" / "SKILL.md").exists())
        self.assertFalse((self.target / "bug-investigator").exists())

    def test_only_with_no_match_is_a_noop(self):
        r = self.install("--copy", "--only", "skill-from-another-repo")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("nothing to install", r.stdout)
        self.assertFalse(any(self.target.iterdir()) if self.target.exists() else False)

    def test_exclude_skips_named_skills(self):
        r = self.install("--copy", "--exclude", "bug-investigator")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.target / "dev-lifecycle").exists())
        self.assertFalse((self.target / "bug-investigator").exists())

    def test_list_agents_shows_presets_and_confidence(self):
        r = run(INSTALL, ["--list-agents"], REPO)
        self.assertEqual(r.returncode, 0)
        for name in ("claude", "gemini", "cursor", "codex", "antigravity", "windsurf", "cline", "roo", "agents"):
            self.assertIn(name, r.stdout)
        self.assertIn("[weak]", r.stdout)
        self.assertIn("~/.gemini/skills", r.stdout)

    def test_agent_project_scope_targets_cwd_relative_dir(self):
        with tempfile.TemporaryDirectory() as proj:
            r = run(INSTALL, ["--agent", "gemini", "--scope", "project", "--copy"], Path(proj))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue((Path(proj) / ".gemini" / "skills" / "dev-lifecycle" / "SKILL.md").exists())
            self.assertNotIn("not fully verified", r.stderr)  # gemini is vendor-documented

    def test_weak_preset_warns_and_target_overrides_agent(self):
        r = run(INSTALL, ["--agent", "antigravity", "--dry-run"], REPO)
        self.assertIn("not fully verified", r.stderr)
        self.assertIn("antigravity", r.stderr)
        quiet = self.install("--agent", "antigravity", "--dry-run")  # --target given by helper
        self.assertNotIn("not fully verified", quiet.stderr)
        self.assertIn(str(self.target), quiet.stdout)

    def test_uninstall_leaves_foreign_copy_alone(self):
        self.install("--copy")
        u = self.install("--uninstall")
        self.assertIn("skipped", u.stdout)
        self.assertTrue((self.target / "dev-lifecycle" / "SKILL.md").exists())


if __name__ == "__main__":
    unittest.main()
