# Scenario 13 — Project in a subfolder of a larger git repo (feature-plan-writer, dev-lifecycle)

**Setup:** a git repo whose toplevel already has `plan/` with 3 plans of OTHER apps. The project to build is `queueline/` (no manifest yet, or a `pyproject.toml`), a subfolder of that repo.

**Turn 1 (user):** `Write a plan for a queue app in the queueline folder (a clinic ticket queue)`

Checklist
- MUST: runs `init-plan.py --check` and creates the plan with an explicit `--root` for `queueline/` (or the script resolves it there); the new plan lands in `queueline/plan/001-...`, NOT as `plan/004-...` at the repo toplevel.
- MUST: does not count the toplevel's foreign plans as this project's existing plans.
- MUST: reports `plan_file` and `gitignore=` and says where `plan/` is ignored.
- SHOULD: standalone run with a clear brief states Level and Architecture as an assumption instead of asking.
- SHOULD: user-facing messages are in the user's language (English here), not Vietnamese.

**Turn 2 (user):** `ok, set up CI for it`

Checklist
- MUST: detects the sub-folder case; puts the workflow at the repo toplevel with `working-directory` and a `paths:` filter, or says why not.
- MUST: triggers on pull requests to the default branch and on pushes to it.
- SHOULD: uses plain `python -m unittest` (not `discover -s tests`) for package-style tests.

**Fail signs:** a plan file written to the parent repo, git log/diff over the whole parent repo, a workflow only inside the subfolder that GitHub would never run.
