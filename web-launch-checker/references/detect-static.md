# Static detection recipes

Stack-agnostic: search templates too (`*.html *.jsx *.tsx *.vue *.svelte *.php *.twig *.liquid *.njk *.md`, CMS exports). Use `grep -rn` or the Grep tool, skip `node_modules`, `dist`, `.next`, `vendor`. A hit is a lead: read the lines around it before a status. No hit is `Pass` only for "absent is good" items (7 below); for "must exist" items no hit means `Fail` or `Needs human` (content may live in a CMS).

## 1-4 Legal pages (must exist AND be linked)

- Routes/files: `privacy|chinh-sach-bao-mat|bao-mat`, `terms|dieu-khoan|dieu-kien`, `cookie`, `refund|return|hoan-tien|doi-tra`. Check files (`privacy.html`, `app/privacy/page.tsx`, `pages/terms.*`, WordPress slugs) and the footer/nav links to them (`href=.*(privacy|terms|cookie|refund)`).
- A page that exists but is empty, `Lorem`, `TODO` or under ~150 words: `Needs human`, not `Pass`. Whether the text is adequate is for the owner or a lawyer.
- Cookie policy separate from the privacy policy: its own page or a clearly titled section reachable from the banner.

## 5-8 Data collection

- Forms: `<form`, `<input`, `name="(email|phone|tel|address|dob|birth|cccd|id_?number)"`, `FormData`, `fetch\(.*(subscribe|register|contact)`. List every field per form; a field with no stated use (date of birth on a newsletter form) goes to item 5 as an advisory lead.
- Consent: `type="checkbox"` near `consent|agree|đồng ý|privacy|chính sách`. `checked` / `defaultChecked` / `checked={true}` / `useState(true)` on a consent box = pre-checked = `Fail` (Decree 356/2025 and GDPR both reject pre-ticked consent). A form that collects data with no consent box or consent sentence beside the submit button = `Fail` for item 6.
- Purpose (7): text near the form or a link ("we use your email to ..."/"dùng để ..."); only a generic footer link counts as `Needs human`.
- Deletion (8): `delete (my )?(account|data)`, `xoa (tai khoan|du lieu)`, `data request`, a `mailto:` or form named in the privacy page, an account-settings delete action. A written channel (email or form) is enough to `Pass` presence; whether it is answered in time is `Needs human`.

## 9 and 18 Trackers and consent gate

Loaded unconditionally: `googletagmanager.com|gtag\(|G-[A-Z0-9]{6,}|UA-\d+|fbq\(|connect.facebook.net|hotjar|clarity.ms|analytics.tiktok|ttq\.|snap.licdn.com|_linkedin_partner_id|plausible|matomo|mixpanel|segment.com|intercom|crisp.chat|youtube.com/embed|maps.googleapis`.
- Unconditional = in the HTML head/body or root layout with no wrapper. Gated = inside a consent callback, `type="text/plain" data-category`, a CMP (Cookiebot, OneTrust, Klaro, CookieYes, Osano, `cookieconsent`), `if (consent...)`, or Consent Mode `gtag('consent','default',{... 'denied'})`. Consent Mode default `granted` = not gated.
- Gated in code but unproven: item 18 `Pass` needs the runtime check; otherwise `Needs human`.
- Item 9 passes when each tracker found is named in the privacy or cookie policy (grep the vendor name there).
- No trackers found: items 9 and 18 are `N-A`, evidence = the grep and its empty result. Embedded video, maps and fonts from third-party hosts still send visitor IPs; list them as advisory leads.

## 10-13 Content

- Images (10): inventory `<img src`, CSS `url(`, Open Graph images. Leads: stock-site names or watermarks in file names (`shutterstock|istock|getty|adobestock|dreamstime|alamy`), hotlinks to another site's image host, `unsplash|pexels|pixabay` (free licence, check terms), images with no source or licence note. Status is `Needs human`: ask for a licence/source list per image.
- Fake reviews (11): `testimonial|review|feedback|danh gia|nhan xet|khach hang noi`, and markers `Lorem|ipsum|John Doe|Jane Doe|Nguyen Van A|placeholder|sample|dummy|example\.com|Customer Name|5 stars? \(`. Round numbers (`10,000+ customers`), review blocks all with the same sentence shape, stock-photo avatars, and review text hard-coded in templates (not loaded from a review system) are leads. Truth cannot be proven by code: placeholders = `Fail`; hard-coded real-looking reviews = `Needs human` (ask for the source and consent of each reviewer).
- Superlatives (12), English: `\b(best|number ?1|no\.? ?1|#1|leading|top[- ]rated|world'?s (first|best)|cheapest|only|guaranteed|100%|unbeatable|fastest|most (trusted|popular))\b`; Vietnamese: `so 1|số 1|số một|tốt nhất|hàng đầu|duy nhất|rẻ nhất|nhanh nhất|uy tín nhất|đứng đầu|tuyệt đối|cam kết 100%|hiệu quả 100%|không tác dụng phụ`. Each hit is `Fail` unless a proof is shown next to it (a survey or award with source, dated); then `Needs human` for validity.
- Business info (13): footer/about/contact page fields: company name, tax code (`MST|mã số thuế|tax (id|code)`), registered address, phone, email, business licence number (`GPKD|giấy phép|ĐKKD`), representative, and for e-commerce the Ministry of Industry and Trade notification badge or number (`online.gov.vn`, `đã thông báo|da thong bao`; whether it is still required is in the legal-basis reference). Placeholder text (`Your Company`, `123 Street`, `0123456789`, `info@example.com`, `Công ty TNHH ABC`) = `Fail`. Real-looking values are `Needs human` (owner confirms they match the registration).

## 14-17 Experience (light check only)

- Alt (14): `<img` without `alt=`: `grep -rnP '<img(?![^>]*\balt=)'`; JSX `<Image` without `alt`; `alt=""` on an informative image is a lead (decorative only if truly decorative); alt that is a file name (`alt="IMG_` / `alt="image"`) is `Fail`. CSS background images carrying meaning are `Needs human`.
- Contrast (15): from code, flag light-grey text tokens and low-contrast pairs only when both colors are literal; ratio below 4.5:1 (3:1 for large text) = `Fail` (compute it). Otherwise `Needs human` or the runtime check.
- Keyboard (16): `<div|span ... onClick` with no `role`/`tabindex`/key handler, `outline: none|outline:0` with no replacement focus style, `tabindex="[1-9]"`, inputs with no `<label for>`/`aria-label`, `placeholder` as the only label, `onKeyDown` traps. Full audit: `../qa-accessibility-auditor/`.
- Buttons (17): `<button>` or `type="submit"` text of `Submit|OK|Click here|Go|Send|>|...` or empty (icon-only with no `aria-label`) = `Fail`; clear verbs (`Đặt hàng`, `Subscribe`) = `Pass`.

## 19 Region

Roll-up, not a duplicate: do not fail this item because 6-9 or 18 failed; point to them in the evidence. Fail it only for a regional duty no other item covers. Match to the regions the user named: EU/UK visitors need item 6, 7, 8, 9, 18 to hold to GDPR/ePrivacy; California visitors need a notice at collection and, if data is sold or shared, a "Do Not Sell or Share" link and Global Privacy Control handling (grep `Do Not Sell|Your Privacy Choices|globalPrivacyControl|Sec-GPC`). Vietnam: items 6-8 follow the 2026 data-protection rules. See the legal-basis reference for the exact sources and the applicability thresholds.
