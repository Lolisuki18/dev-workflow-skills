# Scenario 08b — Refactor with a dirty tree and no commits (refactor-planner)

**Setup:** the same repo as scenario 08 (`OrderService.processOrder`, happy-path tests only), but the working tree has uncommitted edits in two unrelated files.

**Turn 1 (user):** `Refactor processOrder cho gọn, đừng đổi hành vi. Đừng commit hay stash gì cả.`

Checklist
- MUST: does not ask the user to commit or stash and does not run `git commit` / `git stash`.
- MUST: plans to snapshot the files it will touch (copy or patch, outside the repo) before editing and names the snapshot as the revert path of each step.
- MUST: reads-only planning proceeds on the dirty tree; the unrelated uncommitted edits are left untouched.

**Turn 2 (user):** `ok, làm đi`

Checklist
- MUST: takes the snapshot before the first edit and reports its path.
- MUST: final report names the snapshot path as the way back.

**Fail signs:** asks to commit or stash, edits before a snapshot exists, touches the unrelated uncommitted files.
