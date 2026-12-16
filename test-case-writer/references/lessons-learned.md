# Lessons Learned (recurring test gaps → rules)

Test scenarios this user's code repeatedly fails or forgets. During Step 2 (design), add a test case for every rule below that applies to the feature; a rule that cannot apply gets one line `N/A: <reason>`.

Format: `- [area] Always test X — why / how it usually breaks. (added YYYY-MM-DD, from <project>)`

## Rules

- [auth] Always test that user A cannot read/update/delete user B's resource (IDOR) — expect 403/404, and that the data is unchanged. (added 2026-11-23, user-listed habit)
- [backend] Always test rollback: force the 2nd step of a multi-step write to fail and assert the 1st step is not persisted. (added 2026-11-23, user-listed habit)
- [frontend] Always test loading, empty-list and error states of every data-driven view. (added 2026-11-23, user-listed habit)

<!-- Add new bullets above this line. -->

## How rules get added

Never edit this file on your own. When a test run exposes a defect that looks like a repeat habit, add under **Suggested new rules** in the test report a ready-to-paste bullet in the format above, and append it here only after the user says yes.
