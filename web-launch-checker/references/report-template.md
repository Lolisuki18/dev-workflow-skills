# Report template

File: `<project root>/launch-check/launch-check-<YYYY-MM-DD>.md`. Create the folder if missing. Language: the user's; labels and statuses stay English; the placeholder follows the document language (`[Needs input: ...]` or `[Cần bổ sung: ...]`, never both).

````
# Launch check - <site name or folder> - <YYYY-MM-DD>

> Not legal advice. Checks follow: <e.g. VN Law 91/2025/QH15 + Decree 356/2025, Advertising Law 75/2025 + Decree 342/2025, E-commerce Law 122/2025, GDPR/ePrivacy> (see references/legal-basis.md, last verified <date>).

Commit: <short hash, or "not a git repo"> · Branch: <name> · Uncommitted changes: <yes/no>
Site type: <ecommerce|content|app> · Personal data: <yes/no> · Visitors: <regions> · Runtime: <URL and tool, or "not run: reason">

## Summary
Pass N · Fail N (Blockers N, Advisories N) · Needs human N · N-A N (the four statuses add up to 20; Blockers and Advisories are a split of Fail, never added to Needs human)

## Items
| # | Item | Status | Evidence | Fix |
|---|------|--------|----------|-----|
| 1 | Privacy policy | Fail | no route `privacy*`; footer `index.html:88` has no link | Add the page and link it |
(all 20 rows, in order 1..20)

## BLOCKERS (fix before public)
1. #<n> <item> - <one line why it blocks> - fix: <...>

## ADVISORIES
1. #<n> ...

## Needs human
- #10 Image licences: provide a list "file -> source -> licence" for each of <N> images.
- #11 Testimonials: provide the source and written permission of each reviewer.
- #<n> Legal adequacy of every policy page: have the owner or a lawyer read them.

## Not checked
<tag-manager contents, CMS-only pages, other languages, production config, anything runtime that was skipped>

## Re-run (item 20)
Previous report: <path and its commit, or "none">
- New: <#n item (status)>
- Regressed (Pass to Fail): <...>
- Fixed: <...>
- Unchanged: <count>
- Commits between the reports: <git log --oneline <old>..<new>, scoped to the project folder, or "n/a">
````

## Rules

- All 20 rows always appear. N-A rows keep a reason in Evidence, for example "no forms found: `grep -rn '<form'` empty".
- Evidence is `file:line` or `URL + what was seen`, plus the tool and what it counted. Never paste a secret or a visitor's personal data.
- A blocker list with no entries reads "None among the applicable items", and the summary still lists what was checked.
- The re-run block compares statuses by item number. If the earlier report used a different list, say so and compare by item name.
- Never claim compliance in the summary; use "no blocker found by these checks".
