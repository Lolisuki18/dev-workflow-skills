# Phase 5 — Final Audit & Wrap-up (detail)

Quick scan of ONLY the code written in this session using the `codebase-auditor` checklists (read its `references/` files matching the stack, skipping any already loaded in this session; report one line `Quality scan: checklists read: <file names>` (a manual grep alone does not count); stay read-only in this phase except for fixing issues you introduced, which you list):

- architecture & layering consistent with `plan/` concepts;
- security basics (secrets, input validation, authz, injection);
- leftover debug logs, dead code, commented-out blocks, stray TODOs.

After ANY fix made in this phase, re-run the Phase 4 checks (tests, and the frontend check for UI changes) and say so in the wrap-up.

Close the plan file: set the `Testing:` and `Quality scan:` lines in its checklist to `done` or `skipped by user`, write a final Resume point ("all slices done"), and set `Status: Done` (`init-plan.py --set-status Done`). Then deliver the wrap-up using the template in `references/phase-templates-p2-p5.md`: what was built, files changed, how to run, test results, remaining risks/tech debt, suggested next steps. Remind the user that `plan/` is git-ignored (see `feature-plan-writer`).

## Optional PR step (separate skills, never required)

If the user is about to open a pull request, offer the PR skills from https://github.com/Lolisuki18/pull-request-skills when they are installed: `pre-pr-self-review` (check the diff against the plan's R1..Rn), `commit-message-writer` and `pr-description-writer` (title and description). If they are not installed, mention the repo link once and move on. Do not block the wrap-up on them.

## Other skills to offer when they fit

After the wrap-up, offer (never start without a yes): `security-reviewer` when the feature touches auth, payments, uploads or personal data; `performance-profiler` when a measured slowness remains; `ci-cd-setup` when the project has no pipeline; `migration-writer` when the plan changed the database schema. For QA and documentation of the finished feature, the sibling repos `qa-workflow-skills` (`qa-lifecycle`) and `docs-workflow-skills` (`docs-lifecycle`), or `delivery-lifecycle` in `ai-workflow-suite`, carry the work further.
