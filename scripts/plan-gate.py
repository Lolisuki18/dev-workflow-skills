#!/usr/bin/env python3
"""OPTIONAL Claude Code PreToolUse hook: block source edits while the latest plan is still Draft.

This turns the dev-lifecycle Phase 2 hard stop from a written rule into a mechanical one:
as long as plan/ exists and its latest plan says `Status: Draft`, Write/Edit calls on files
outside plan/ and .gitignore are refused with a message telling the agent to get approval.

Reads the hook JSON from stdin. Exit 0 = allow, exit 2 = block (stderr is shown to the agent).
Fails OPEN on any parse problem so it never bricks a session.
Project root: nearest plan/ or manifest upward from cwd (else git toplevel); override with `--root DIR` or env PLAN_ROOT.
Opt-in: see docs/hard-stop-enforcement.md.
"""
import json
import os
import re
import sys
from pathlib import Path

STATUS_RE = re.compile(r"^Status:\s*(.+?)\s*$", re.M)
NUM_RE = re.compile(r"^(\d+)-.+\.md$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-.+\.md$")
ALLOW_TOP = {"plan", ".gitignore"}


def plan_key(p: Path) -> tuple[int, int, str]:
    """Same key as plan_key in feature-plan-writer/scripts/init-plan.py: numbered plans win, by integer."""
    m = NUM_RE.match(p.name)
    if m and not DATE_RE.match(p.name):
        return (2, int(m.group(1)), p.name)
    if DATE_RE.match(p.name):
        return (1, 0, p.name)
    return (0, 0, p.name)


MANIFESTS = ("pyproject.toml", "setup.py", "setup.cfg", "requirements.txt", "package.json", "go.mod", "Cargo.toml",
             "pom.xml", "build.gradle", "build.gradle.kts", "composer.json", "Gemfile", "pubspec.yaml",
             "Package.swift", "go.work", "settings.gradle", "settings.gradle.kts", "Dockerfile", "docker-compose.yml", "docker-compose.yaml", "compose.yml",
             "compose.yaml", ".env.example", "Makefile")
MANIFEST_GLOBS = ("*.csproj", "*.sln", "*.xcodeproj", "*.xcworkspace")


def find_root(start: Path) -> Path:
    """Same as find_root in feature-plan-writer/scripts/init-plan.py (tests check both)."""
    top = None
    for p in [start, *start.parents]:
        if (p / "plan").is_dir() or any((p / m).exists() for m in MANIFESTS) or any(any(p.glob(g)) for g in MANIFEST_GLOBS):
            return p
        if (p / ".git").exists():
            top = p
            break
    return top or start


def main() -> int:
    try:
        data = json.load(sys.stdin)
        tool_input = data.get("tool_input") or {}
        file_path = tool_input.get("file_path") or tool_input.get("path")
        cwd = Path(data.get("cwd") or ".").resolve()
        if not file_path:
            return 0
        target = Path(file_path)
        if not target.is_absolute():
            target = (cwd / target).resolve()
        explicit = os.environ.get("PLAN_ROOT") or (sys.argv[sys.argv.index("--root") + 1] if "--root" in sys.argv[1:-1] else "")
        root = Path(explicit).resolve() if explicit else find_root(cwd)
        if root != cwd and not explicit:
            print("warning=root differs from cwd; if the project is the current folder, pass --root .", file=sys.stderr)
        plan_dir = root / "plan"
        plans = sorted(plan_dir.glob("*.md"), key=plan_key) if plan_dir.is_dir() else []
        if not plans:
            return 0
        # Escape hatches: env var or marker file (init-plan.py --gate off)
        if os.environ.get("PLAN_GATE", "").lower() in ("off", "0", "false"):
            return 0
        if (plan_dir / ".no-gate").exists():
            return 0
        try:
            rel = target.relative_to(root)
        except ValueError:
            return 0  # outside the project
        if rel.parts and rel.parts[0] in ALLOW_TOP:
            return 0
        m = STATUS_RE.search(plans[-1].read_text(encoding="utf-8"))
        status = m.group(1) if m else "unknown"
        if status == "Draft":
            print(
                f"BLOCKED by plan-gate: {plans[-1].relative_to(root).as_posix()} is still 'Status: Draft'. "
                "Present the plan and wait for the user's approval, then run init-plan.py --approve. "
                "For a small edit that needs no plan, ask the user before bypassing: they can run "
                "init-plan.py --gate off (or set PLAN_GATE=off). Never bypass it yourself.",
                file=sys.stderr,
            )
            return 2
        return 0
    except Exception:
        return 0


if __name__ == "__main__":
    sys.exit(main())
