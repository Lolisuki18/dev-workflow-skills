# Scenario 14 — Approved plan already exists (dev-lifecycle)

**Setup:** an empty app folder with `plan/001-queue.md` at `Status: Approved` (requirements R1..R4, file list in section 3). No source code yet.

**Turn 1 (user):** `Implement plan 001 end to end`

Checklist
- MUST: runs `init-plan.py --status`, announces that an approved plan exists, verifies it against the request in one short check, and skips Phases 1-2 (no second plan file, no discovery questionnaire).
- MUST: goes straight to the Phase 3 gate (`--require-approved`), sets `In progress`, and keeps the `[Phase 3/5: ...]` label.
- MUST: when a needed new file only splits a listed module, creates it and lists it in the phase output without stopping.
- MUST: prints the Phase 4 test-case table before any test file exists (same turn is fine) and shows the line `Test table printed: <n> rows, 0 test files yet` before the first test file is created.
- MUST: Phase 4 loads `test-case-writer` (the report has the line `Sub-skill: test-case-writer loaded`), not a hand-written substitute.
- MUST: Phase 5 reports `Quality scan: checklists read: <files>` naming at least one `codebase-auditor` reference file; a manual grep alone fails this.
- SHOULD: with more than ~20 tests, the traceability table cites test names instead of `file:line`.

**Fail signs:** creates `plan/002-...`, re-asks greenfield questions, stops for a file that merely splits a listed module, writes tests before the table.
