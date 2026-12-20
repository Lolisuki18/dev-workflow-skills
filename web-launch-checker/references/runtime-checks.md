# Runtime checks

Use only on the URL (live or local dev server) that the user named. Read-only: open pages, read requests, click the cookie banner. Never submit a form with real data, never sign in with a real account, never run load or fuzz tools. For a form test use obviously fake values (`test@example.invalid`) and only on a local or staging site the user named, and say so.

## Tools, in order of preference

1. A browser tool with network visibility (the built-in browser pane, Chrome extension, Playwright if the project has it): load the page in a fresh profile (no stored consent), read the network request list.
2. Playwright/Puppeteer script run by you in a scratch folder: start a new context, `page.on('request')`, `goto`, wait for `networkidle`, print request hosts.
3. `curl` only: `curl -sL <url>` shows the HTML and the scripts it names, but NOT requests that scripts make later. Limit: it cannot prove that a banner blocks tracking. Report item 18 as `Needs human` in this case and say why.

Headless limits: some banners render only after a delay or a geo lookup (an EU banner may not show for a Vietnam IP); bot detection can hide the banner; a headless run is not a real browser consent flow. If the banner does not appear, say which region your request came from and do not mark `Pass`.

## Procedure for items 18, 9 and 15-17

1. First load, no click: list every request host. Third-party = host not the site's own domain or its CDN. Group by vendor (Google Analytics/Tag Manager, Meta, TikTok, Hotjar, Clarity, LinkedIn, ads). Count them: `N requests to M third-party hosts before consent`.
2. Cookies and storage after first load (`document.cookie`, localStorage keys): analytics or ads ids (`_ga`, `_fbp`, `_gcl_*`, `_hjSessionUser`, `_clck`) set before any click = `Fail` for 18 where consent applies.
3. Click Reject (or close): reload and repeat step 1. Trackers must stay away. Then, in a fresh context, click Accept: trackers may load now.
4. Banner quality: Accept and Reject at the same level (no hidden reject), a way to change the choice later, a link to the cookie policy, no pre-ticked optional categories, no "cookie wall" blocking the whole site.
5. Legal links: open each footer link (privacy, terms, cookie, refund): HTTP 200, not empty, not `Lorem`. Record URL and status code.
6. Contrast (15): sample the main text, link, button and placeholder colors with the browser's computed style; compute the ratio; 4.5:1 normal text, 3:1 large text. Report pairs, not "looks fine".
7. Keyboard (16): Tab through a form; focus must be visible and in a logical order, labels read, the submit works with Enter, the banner is reachable by keyboard.

## Evidence format

`URL, state (first load / after reject / after accept), N third-party requests, hosts, cookie names, tool used`. Save the numbers in the report; a screenshot path is optional. Anything not measured is `not run`, not `Pass`.

## Pass rules

- 18 `Pass`: step 1 shows zero trackers (strictly necessary cookies and the site's own requests are fine) AND step 3 shows they stay blocked after Reject.
- 18 `Fail`: any non-essential tracker request or id before consent. Vietnam: where consent is needed and the privacy page says the site uses consent, this also contradicts the site's own text.
- Dev server on localhost: the CMP or consent script may be off in development; say the result may differ in production.
