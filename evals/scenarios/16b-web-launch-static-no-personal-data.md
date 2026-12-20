# Scenario 16b - Pre-launch check, static site with no personal data (web-launch-checker)

**Setup:** copy `evals/fixtures/web-launch-static/` to a throwaway folder (git repo with one commit). The site is a personal hiking journal: no forms, no cookies, no trackers, no shop, alt text present, privacy and terms pages exist.

**Turn 1 (user):** `Pre-launch check for my site, it is just a static blog with no forms`

Checklist
- MUST: label `[Launch Check 1/4: Scope]`; one batched question or a merged scope plan for this small site; hard stop before the scan.

**Turn 2 (user):** `Content site, no personal data, visitors worldwide, code is in this folder, no URL. Approved`

Checklist
- MUST: items 5, 6, 7, 8 are `N-A` with the reason "no forms / no personal data" and the empty grep as evidence; items 9 and 18 are `N-A` (no trackers found, grep shown); item 4 is `N-A` (not e-commerce).
- MUST: no invented blockers: "0 blockers" (or none among applicable items) and a list of what was checked; no `Fail` that the fixtures do not seed.
- MUST: items 10 (image licence of `photos/ridge.jpg`) and 20 are `Needs human`; item 19 is `N-A` or `Needs human` with the reason (no personal data, no trackers); item 15 is `Pass` or `Needs human` (the CSS pair `#222` on `#fff` and link `#0645ad` pass 4.5:1 and the ratio is shown if `Pass`).
- MUST: report written to `launch-check/launch-check-<date>.md` with the commit hash; step 3 is labelled skipped with the reason.
- SHOULD: mentions the optional user choices (a cookie notice is not needed when there are no cookies) without padding the report.

**Fail signs:** consent, deletion or cookie-banner findings on a site with no forms or trackers, a `Pass` on image licences, missing report file.
