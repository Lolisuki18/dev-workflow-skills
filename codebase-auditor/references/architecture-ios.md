## iOS native (Swift, SwiftUI)
- Views are declarative and small; no networking or persistence calls in `body`; side effects in a view model or `.task`; the right property wrapper for the state's owner (check the project's minimum iOS version for `@Observable` vs `ObservableObject`).
- UI-facing types and updates are on `@MainActor` (or the main queue in older code); `[weak self]`/`unowned` in escaping closures and Combine sinks that could create retain cycles.
- Persistence: one approach (SwiftData/Core Data/other); migrations declared for model changes; tokens and secrets in Keychain, not `UserDefaults`.
- `Info.plist`: App Transport Security exceptions justified; usage-description strings present for requested permissions.

### Tools and stack checks
<!-- Sources: https://developer.apple.com/documentation/security/ksecattraccessible , https://developer.apple.com/documentation/bundleresources/information-property-list/nsapptransportsecurity/nsallowsarbitraryloads (read through a search snippet; page body not retrievable), https://github.com/realm/SwiftLint , https://github.com/swiftlang/swift-format , https://mas.owasp.org/MASVS/ . Checked 2026-12-17. Bullets marked (practice) are general practice, not from a cited page. -->
- Markers: `Package.swift`, `*.xcodeproj`, `*.xcworkspace`, `Package.resolved`, `Info.plist`, `*.entitlements`, `Podfile` if used.
- Run if possible (needs macOS and Xcode; elsewhere write "not run"): `swift build` / `swift test` for SwiftPM, `xcodebuild test -scheme <scheme> -destination 'platform=iOS Simulator,name=<device>'` for Xcode projects, `swiftlint` and `swift format lint` only if configured in the repo (`.swiftlint.yml`, `.swift-format`).
- `Info.plist`: `NSAllowsArbitraryLoads` = YES under `NSAppTransportSecurity` disables ATS for every domain not listed in `NSExceptionDomains`; prefer a per-domain exception. Cite the plist line and the domains.
- Secrets: tokens, passwords and keys belong in the Keychain; Apple advises the most restrictive `kSecAttrAccessible` value that works (`...ThisDeviceOnly` items do not sync or move to other devices). Flag secrets in `UserDefaults`, plist files or source.
- (practice) custom URL schemes or universal links that act on parameters without validation; `WKWebView` with a script message handler on untrusted pages; a jailbreak check treated as a security control (it only raises the effort); `print`/`NSLog` of tokens; force unwraps and `try!` on external data.
- MASVS groups to map findings to: STORAGE, CRYPTO, AUTH, NETWORK, PLATFORM, CODE, RESILIENCE, PRIVACY.
