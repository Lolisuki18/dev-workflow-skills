# Security: iOS (Swift, Xcode / SwiftPM)
<!-- Sources: https://developer.apple.com/documentation/bundleresources/information-property-list/nsapptransportsecurity/nsallowsarbitraryloads and https://developer.apple.com/documentation/security/preventing-insecure-network-connections (both read only through search snippets; page bodies were not retrievable), https://developer.apple.com/documentation/security/ksecattraccessible , https://mas.owasp.org/MASVS/ , https://github.com/realm/SwiftLint . Checked 2026-12-17. (practice) = general practice, not from a cited page. -->
Load with `security-checklist.md` when `*.xcodeproj`, `*.xcworkspace` or `Package.swift` with an app target exists. Findings cite `file:line`; map each to a MASVS group (STORAGE, CRYPTO, AUTH, NETWORK, PLATFORM, CODE, RESILIENCE, PRIVACY).

**Run if possible (macOS + Xcode only), else "not run":** `xcodebuild test -scheme <scheme> -destination 'platform=iOS Simulator,name=<device>'`; `swiftlint` if `.swiftlint.yml` exists. No official static scanner is assumed.

**Check:**
- `Info.plist` `NSAppTransportSecurity`: `NSAllowsArbitraryLoads` = YES turns ATS off for every domain not in `NSExceptionDomains`; per-domain `NSExceptionAllowsInsecureHTTPLoads` and low `NSExceptionMinimumTLSVersion` are narrower but still findings when the domain is the production API (NETWORK). ATS does not cover lower-level APIs (Network framework, CFNetwork), so check those separately.
- Keychain vs files (STORAGE): tokens, passwords, keys in `UserDefaults`, plist, Core Data or files instead of the Keychain; Keychain items with no explicit `kSecAttrAccessible`, or a weaker class than needed. Apple: choose the most restrictive option that works; `...ThisDeviceOnly` items cannot sync.
- Hard-coded API keys, client secrets or private keys in source, `xcconfig` committed with values, or the bundle (readable from the IPA).
- (practice) URL schemes and universal links (PLATFORM): `application(_:open:options:)` / `onOpenURL` acting on parameters (login tokens, redirect URLs, file paths) without validation; custom schemes can be claimed by another app, universal links need the `apple-app-site-association` file.
- `WKWebView` with `WKScriptMessageHandler` on untrusted pages or `loadHTMLString` with user data; `javaScriptEnabled` plus `file://` access (practice).
- Jailbreak or debugger detection treated as the only protection (RESILIENCE): it raises effort only; the server must not trust the client.
- (practice) `print`/`NSLog`/analytics of tokens or personal data; pasteboard use for secrets; screenshots of sensitive screens in the app switcher; `try!`/`as!`/`!` on external data (crash = DoS); certificate pinning absent for high-risk apps (not a finding for ordinary apps).
- Entitlements: unused capabilities, over-broad keychain access groups, `get-task-allow` in a release build (practice).
