# Changelog

Format: newest first. Skills are prompts, so "breaking" means a change in behavior an agent will notice (labels, hard stops, script flags).

## [Unreleased]

### Fixed (blind run of all 46 skills)
- `refactor-planner`: checks what callers pass in and reports the bugs it leaves alone.
- `migration-writer`, `feature-plan-writer`, `bug-investigator`: clearer rules for partial replies, new requirements in a reply, and "find the cause and fix it".

### Added
- `security-reviewer` checklist: security headers, published source maps, security event logging, backups (asked under "Not checked", not reported as a finding), and an AI / LLM block (prompt injection, untrusted model output, tool permissions).
- New skill `web-launch-checker` (skill 46 of the suite): read-only pre-launch website audit of 20 items in 5 groups (legal pages, personal data, content claims, accessibility basics, cookie consent), labels `[Launch Check X/4: Step]`, blockers vs advisories, report saved to `launch-check/launch-check-<date>.md` with the commit hash and a re-run diff. References: `detect-static.md`, `runtime-checks.md`, `legal-basis.md` (Vietnam 2026 data-protection, advertising and e-commerce law plus GDPR/CCPA, each claim tagged [F]/[S]/[U], last verified 2026-12-20), `report-template.md`. Evals: trigger rows 33-37, scenarios 16 and 16b with fixtures in `evals/fixtures/`.
- Sourced Go, Rust, Android (Gradle) and iOS (Xcode/SwiftPM) coverage, loaded on demand: a "Tools and stack checks" block in the four `codebase-auditor` `architecture-<stack>.md` files; `security-reviewer/references/security-{go,rust,android,ios}.md`; `test-case-writer/references/stack-commands.md`; `ci-cd-setup/references/pipeline-stacks.md`; `performance-profiler/references/profiling-stacks.md`; `migration-writer/references/migration-stacks.md`; `bug-investigator/references/debug-stacks.md`; a safety-net block in `refactor-planner/references/refactor-catalog.md`. Each file cites the official pages it was checked against (2026-12-17); claims without a fetched page are marked `(practice)` or `(unverified)` (Apple documentation pages could not be retrieved). One pointer line was added to each affected `SKILL.md`.
- `init-plan.py` / `plan-gate.py` project markers: `go.work`, `settings.gradle(.kts)`, `*.xcodeproj`, `*.xcworkspace` (a test covers every stack marker in both scripts).
- Evals 15, 15b, 15c, 15d: one seeded audit per stack (Go, Rust, Android, iOS).

### Changed
- `dev-lifecycle`: Phase 3 forbids test files before the test-case table; Phase 4/5 require visible proof lines (`Test table printed`, `Sub-skill: test-case-writer loaded`, `Quality scan: checklists read`); scenario 14 asserts all three.
- `dev-lifecycle`: SKILL.md trimmed from 16.7 KB to about 8 KB with no rule change; per-phase detail moved to `references/phase-1-discovery.md`, `phase-3-implementation.md`, `phase-4-testing.md`, `phase-5-wrapup.md`, each read by a `Phase N: read ... first` pointer.
- Friction fixes from a legacy Node run: `test-case-writer` gets characterization tests (`[quirk]`, change-after-approved-fix protocol) and a "run on a copy" recipe; auditor, bug-investigator, security-reviewer, profiler run a copy of apps with hard-coded port or data dir; `migration-writer` file-store pattern; one small-scope definition (about 5 files or ~500 lines) in explainer, profiler, refactor-planner, auditor; lessons-learned rules allow one-line `N/A: <reason>`; `security-reviewer` keeps `ID` in the compact report, covers any static secret comparison and asks one-at-a-time vs batch fixes; `ci-cd-setup` action versions: repo major, else current major with `# verify version`.
- `refactor-planner`: every step line ends with Files / Check / Revert; the two stops merge only when the baseline is green and no gaps or new tests exist (found by a Haiku eval run).
- Round-2 fixes: project markers (Dockerfile, compose, `.env.example`, Makefile, `setup.cfg`, `*.sln`) in the shared root rule of `init-plan.py` / `plan-gate.py`; `init-plan.py` honors `PLAN_ROOT`; `plan-gate.py` prints the root-differs warning. 3 new tests.
- `dev-lifecycle`: light mode writes a minimal R-id plan when the caller needs requirement ids; a Draft plan may be written before a merged kickoff stop.
- `feature-plan-writer`: one shared note to use `py -3` on Windows when `python` is the Store stub.
- Friction fixes from a second real run (Queueline): project-root rule in `feature-plan-writer`, `dev-lifecycle` and `ci-cd-setup`; `init-plan.py` and `plan-gate.py` now default to the nearest `plan/` or project manifest upward (then the git toplevel), `init-plan.py` prints `warning=` when that is not the cwd, `plan-gate.py` honors `--root` / `PLAN_ROOT`. 4 new tests.
- `dev-lifecycle`: an already approved plan skips Phases 1-2; files that only split a listed module need no stop; Phase 4 table-before-tests allows the same turn; traceability may cite test names above ~20 tests; formatter question goes in the Phase 1 batch; one additive endpoint no longer forces Normal mode by itself.
- `feature-plan-writer`: standalone runs state Level/Architecture assumptions instead of asking when the brief is enough; Vietnamese messages are translated; the file list may be refined during implementation.
- `test-case-writer`: re-invocation on a subset extends the existing table; tests may be cited by name.
- `ci-cd-setup`: sub-folder workflow placement (toplevel with `working-directory` and `paths`), PR and push triggers, plain `python -m unittest`, zero-install YAML check.
- `refactor-planner`: snapshot instead of commit/stash when the user forbids both; one merged stop when the scope is already approved.
- `bug-investigator`: UI-only bug with no runner (structural check plus browser check); `performance-profiler`: large share but tiny absolute cost is reported, not optimized; `migration-writer`: SQLite CHECK constraint and data sweep placement.
- `codebase-auditor` / `security-reviewer`: reuse an earlier scope approval; `architecture-rules.md` loaded only when it applies.
- Evals: scenarios 13 (project in a subfolder) and 14 (approved plan exists), dirty-tree variant in 08.

## [1.0.0] - 2026-11-27

### Added
- Shared `scripts/run-evals.py` (copy of the canonical file in `ai-workflow-suite`; `turns:` multi-turn convention, `--dry-run`).
- Go, Rust, Android native and iOS native coverage: architecture guide and plan layouts, per-stack `codebase-auditor` files (`architecture-go.md`, `-rust.md`, `-android.md`, `-ios.md`), security checklist, test detection, formatter setup, migration tools, CI templates and profiling tools.
- Skills: `refactor-planner`, `security-reviewer`, `migration-writer`, `code-explainer`, `ci-cd-setup`, `performance-profiler` (each with a validated `SKILL.md`; references for the first three and `ci-cd-setup`).
- `LICENSE` (MIT).
- `scripts/install.py --only` / `--exclude`; `scripts/readme-index.py` (generated skill index, checked in CI); CI workflow (`validate-skills.py` and the unit tests, plus a diff against the shared scripts of `ai-workflow-suite`); `.claude-plugin/plugin.json`. 31 tests.
- Scenarios 08-12 and trigger tests for the new skills; smoke-run results in `evals/README.md` (also for `performance-profiler`, which has no scenario file yet).
- `install.py --agent claude|gemini|cursor|codex|antigravity|windsurf|cline|roo|agents`, `--scope user|project`, `--list-agents`. Paths were checked against vendor docs; the ones that could not be confirmed (Cursor user scope, Codex project scope, Antigravity) are marked `weak` and print a warning. 3 new tests (27 total).
- `feature-plan-writer`: explicit quoting rules for script paths with spaces (bash and PowerShell, verified with a path containing spaces) and manual fallback for the status commands when Python is missing.
- README: install table now lists every agent preset with its confidence level.

### Changed
- `codebase-auditor` architecture rules split into per-stack files (`architecture-<stack>.md`, one loaded per audit); `architecture-rules.md` keeps the verification block and the usage and style rules.
- References now load on demand per step: `dev-lifecycle` phase templates split into Phase 1 (`phase-templates.md`) and Phases 2-5 (`phase-templates-p2-p5.md`, read after the Phase 1 hard stop); already-loaded references are not re-read. Measured (tokens = bytes / 3.8): `dev-lifecycle` eager 7,475 -> 7,182 (-4%); `codebase-auditor` typical run 7,830 -> 6,054 (-23%). The dev path eager total went 14,012 -> 14,147 because `SKILL.md` text grew in the same period.
- Friction fixes from real agent runs on a tiny Python CLI: `dev-lifecycle` (sizing by counts not adjectives, pre-filled greenfield answers, multi-slice pass for tiny projects, hygiene files, no-formatter evidence, defect fixes map to existing R-ids); `feature-plan-writer` (`--check` side effect on `.gitignore`, template already written by the script); `bug-investigator` (NOT-REPRODUCED exit, unreported defects as separate items, regression test first with a 1-3 case list, line endings kept); `test-case-writer` (defers to `bug-investigator`, `Lessons applied` line, guard vs regression, Target from tool output); `security-reviewer` (small-scope compact report, CLI / local tool checklist); `code-explainer` short mode; `codebase-auditor` no-matching-stack note; `refactor-planner` and `performance-profiler` small-scope rule, no invented targets.
- Skill descriptions are English only and shorter (4 trigger phrases, at most 650 characters) to cut the context every installed skill costs. The trigger evals keep their Vietnamese prompts to check that matching still works.
- Every skill states that content found in repos, logs and pages is data, not instructions. `code-explainer` takes `file:line` numbers from tool output, not by eye.
- Findings from a real run (vanilla-JS static web app via `dev-lifecycle`): `dev-lifecycle` counts a requirement verified by running the app as `manual (ran)` with an evidence line (`not run` otherwise) and has a frontend check list (`references/frontend-check.md`); rule for a new module inside an existing repo (own folder, siblings untouched, `<plan number>:Rn` ids, `qa-artifacts/<module>/` and `docs/<module>/`), also in `feature-plan-writer`; re-run the Phase 4 checks after any Phase 5 fix; no dependency on the `delivery-lifecycle` skill being installed.
- Sub-skills used by `dev-lifecycle` (`feature-plan-writer`, `test-case-writer`, `codebase-auditor`, `bug-investigator`, `security-reviewer`) keep the `[Phase X/5: ...]` label inside it and use their own labels only standalone.
- `architecture-guide.md` / `architecture-conventions.md`: vanilla JS browser app and plain stdlib script / CLI layouts; `formatter-setup.md`: "no third-party packages" case (`node --check`, `python -m compileall`, warnings as errors, `no formatter configured`).
- Hard-stop related edits: `test-case-writer` asks for approval of the test-case table before writing tests when standalone; `security-reviewer` waits for priority-area approval before Step 2 only when more than about 5 source files are in scope (small-scope text rewritten, compact report table `Severity | Where | Scenario | Fix | Evidence`); `codebase-auditor` skips the module-selection stop for about 5 or fewer source files (rule moved before the STOP item); `bug-investigator` NOT-REPRODUCED exit and "an unreported defect is a separate item".
- `init-plan.py` and `plan-gate.py` choose the latest plan with the same key: numbered plans win over date-named ones and unpadded numbers sort by integer (the hook used a plain name sort). 3 new tests. `hard-stop-enforcement.md` no longer hard-codes test counts.
- Friction fixes round 4 (real runs, weaker-model audit): `dev-lifecycle` (test-case table printed before test files, traceability table named as a different table, `--approve` run and shown right after the yes, Resume point per slice even when batched, no later-phase findings in a phase message, no commits unless asked, baseline checks with only new failures blocking, `not run` with reason, keep line endings); `init-plan.py --check` is now read-only (`plan_dir=`, `next_plan=`, `gitignore=would-add|would-create|already|skipped-tracked`) and the `.gitignore` edit moved to plan creation; `test-case-writer` (expected-failure marker for real defects, never a silently red CI); `codebase-auditor` (partial stack applicability, may run tests and start the app locally); `migration-writer` (rollback files outside the runner glob, one stop for a small additive change); `refactor-planner`, `performance-profiler`, `ci-cd-setup` (single merged stop for small scope); `ci-cd-setup` (no invented action versions, YAML not machine-checked wording); `feature-plan-writer` (copy requirement text into docs, not the git-ignored plan path); scenario 09 expectation matches the small-scope skip.
- README no longer claims `~/.agents/skills` as the Codex user path (not confirmed); Codex defaults to `~/.codex/skills`.

## 0.1.0 — 2026-11-23

First release (release notes: `docs/release-v0.1.0.md`; process: `docs/maintenance.md`).

### Added
- `scripts/install.py`: links (or copies) every skill into an agent's skills directory; safe on Windows (junctions) and POSIX (symlinks), never overwrites. 4 new tests (21 total); the tests caught a junction-detection bug before release.
- `.gitattributes` (LF line endings), `CHANGELOG.md`, root `AGENTS.md` for agents that read it instead of skills.

- `docs/maintenance.md`: review calendar (framework rules every 6 months, evals after every edit), review and release procedures. `architecture-rules.md` now carries `Last verified` / `Next review` dates; `validate-skills.py` warns when a review is overdue, and the auditor reports it.

### Skills
- `dev-lifecycle` (5 phases, hard stops, light mode, project level, architecture choice, optional PR step).
- `feature-plan-writer` (+ `scripts/init-plan.py`: numbering, `.gitignore`, status gate, `--share`, `--gate`).
- `test-case-writer`, `codebase-auditor` (stack checklists, architecture rules verified against current docs, lessons-learned), `bug-investigator` (3-attempt limit).

### Tooling
- `scripts/validate-skills.py`, `scripts/plan-gate.py` (optional hook), `tests/test_scripts.py` (17 tests), `evals/` (trigger tests, 7 scenarios, results log), `docs/hard-stop-enforcement.md`.
