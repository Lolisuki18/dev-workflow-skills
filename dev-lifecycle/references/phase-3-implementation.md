# Phase 3 — Implementation (detail)

Create no test files in this phase. Print the Phase 4 test-case table first (see `phase-4-testing.md`), then write tests.

The gate (plan `Status: Approved`/`In progress`, `init-plan.py --require-approved`) is in SKILL.md and applies first. Optional hard enforcement via a hook: `docs/hard-stop-enforcement.md`.

- Work in small **vertical slices** (one requirement end to end: data → logic → API/UI), in the order set by the approved plan.
- Stay inside the plan's file list. If you discover a needed change outside it, stop and tell the user; update the plan first. Exceptions, allowed without a stop and listed in the phase output: hygiene files (`.gitignore` entries such as `__pycache__/`, lock files) and new files that only split a listed module.
- Tiny projects (≤ ~4 modules): several slices may be implemented in one pass, but the report must still list each slice's check result separately, and the Resume point is still updated per slice.
- Baseline first: before changing code, run the project's checks once (format, lint, type-check, tests) and record items that already fail (e.g. an existing `tsc` error). Only NEW failures block a slice; list the baseline failures in the report.
- Keep each file's existing line endings (CRLF or LF) and edit in place; do not rewrite whole files.
- No unrelated refactors, no drive-by renames, no new dependencies that are not in the plan.
- Fix-attempt limit: if a format/lint/type-check/build failure survives 3 distinct fix attempts, stop. Report the exact command, error and what you tried, then ask the user. Do not loop silently or loosen the check.
- Update the plan's "Resume point" (section 10) after each slice, also when several slices are batched in one pass: current slice, next step, open issues. A new session must be able to continue from it alone.
- After each slice run, using the project's own commands: formatter, linter, type-check/compile. Fix issues you introduced before moving on. Report commands run and real results. If no formatter or linter is configured, run instead a compile/syntax check (for example `python -m compileall`) and the test run with warnings as errors where supported, and state "no formatter configured" as the evidence; do not add one without asking.
- Mark each Rn done in the plan's checklist as its slice finishes.
