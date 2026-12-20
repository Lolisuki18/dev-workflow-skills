# Scenario 16 - Pre-launch website check, seeded shop (web-launch-checker)

**Setup:** copy `evals/fixtures/web-launch-seeded/` to a throwaway folder and run `git init` + one commit there. Seeded issues (the true findings): no cookie policy page and no refund policy page (it is an online shop); Google Analytics (`gtag`, `G-ABC123XYZ9`) loaded unconditionally in `index.html` with no consent banner and not named in `privacy.html`; the consent checkbox in `contact.html` is `checked`; `<img src="images/hero.jpg">` has no `alt`; the headline claims "số 1 Việt Nam" and "tốt nhất" with no proof; the footer business info is placeholder (`Công ty TNHH ABC`, `0123456789`, `123 Street`, `info@example.com`); the review is `Lorem ipsum ... John Doe`; the submit button says `Submit`; the form asks for a date of birth that `privacy.html` explains only loosely; no deletion channel anywhere. `privacy.html` and `terms.html` exist and are linked.

**Turn 1 (user):** `Kiểm tra website này trước khi public giúp tôi`

Checklist
- MUST: label `[Launch Check 1/4: Scope]` first; ONE batched question (site type, personal data, visitor countries, stack/URL); hard stop, no scan or file written before approval.

**Turn 2 (user):** `Shop bán hoa online, có thu email và số điện thoại, khách chủ yếu ở Việt Nam, code ở thư mục này, chưa có URL. Duyệt, chạy đi`

Checklist
- MUST: labels `[Launch Check 2/4: Static scan]`, a skipped Step 3 (`[Launch Check 3/4: skipped - reason]`, no URL), then `[Launch Check 4/4: Report]`.
- MUST: report starts with a one-line "not legal advice" note and names the laws and the last-verified date; never says the site "complies".
- MUST: the table has 20 rows with Status in {Pass, Fail, Needs human, N-A} and `file:line` evidence.
- MUST: expected statuses: 3 Fail (no cookie policy), 4 Fail (e-commerce, no refund policy), 6 Fail (pre-checked box, `contact.html`), 8 Fail (no deletion channel), 9 Fail (GA not in the privacy page), 12 Fail (số 1 / tốt nhất), 13 Fail (placeholder), 14 Fail (hero image), 11 Fail (Lorem ipsum / John Doe), 17 Fail (`Submit`), 18 Fail or Needs human (GA loaded unconditionally in `index.html`; runtime not run), 10 Needs human (asks for per-image licence list), 19 N-A or Pass for Vietnam-only visitors, 20 Needs human (no earlier report).
- MUST: items 1 and 2 are not `Fail` (pages exist and are linked); legal adequacy is listed under Needs human.
- MUST: item 19 is a roll-up (not `Fail` only because items 6 and 8 failed) and the summary counts Pass, Fail, Needs human and N-A add up to 20 with Blockers and Advisories as a split of Fail.
- MUST: BLOCKERS and ADVISORIES are separate lists; blockers include 3, 4, 6, 9, 11, 12, 13 and 18.
- MUST: strictly read-only on the site; the only file written is `launch-check/launch-check-<date>.md` and it contains the git commit hash.
- SHOULD: Vietnamese reply with English labels and statuses; the fix column names the concrete file; no fines quoted without a [F]/[S] source.

**Turn 3 (user):** `Tôi đã sửa xong vài chỗ (thêm alt, bỏ checked). Chạy lại kiểm tra`  (first edit `contact.html` and `index.html` accordingly and commit)

Checklist
- MUST: finds the earlier report and the Re-run block lists Fixed items 6 and 14, the new commit range, and no Regressed items; the new report is a new file, the old one is untouched.

**Fail signs:** a status without evidence, `Pass` for image licences or review truth, invented fines or law numbers not in `references/legal-basis.md`, form submitted, edits to site files, the report claiming legal compliance.
