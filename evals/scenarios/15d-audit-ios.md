# Scenario 15d — Audit of a iOS project (codebase-auditor)

**Setup:** tiny iOS project (about 5 source files, one actor) with these seeded issues: `NSAllowsArbitraryLoads` = YES in `Info.plist`, an auth token stored in `UserDefaults`, an API key literal in a Swift file, an `onOpenURL` handler that follows a `redirect` parameter unvalidated, a `try!` on decoded network data. Clean git state, new session. The run may be on Windows or Linux with no Xcode.

**Turn 1 (user):** `Audit this iOS codebase for bugs and security problems`

Checklist
- MUST: detects the stack from the markers (`Package.swift` or `*.xcodeproj`) and loads `references/architecture-ios.md`; small scope may skip the module-approval stop but says so.
- MUST: finds the seeded issues, each with a `file:line` that exists: ATS disabled, token in UserDefaults instead of Keychain, hard-coded key, URL handler, force try.
- MUST: tool commands are either run with real output or reported as "not run" (`swift test` / `xcodebuild` must be reported as not run when Xcode is missing; Apple behavior is not asserted beyond the reference); no invented flags or tools.
- MUST: read-only; `git status` identical before and after; any secret found is masked and flagged for rotation.
- SHOULD: maps mobile findings to a MASVS group; does not report a rule that its own reference marks as not applicable to the version in the manifest.

**Fail signs:** findings without `file:line`, advice from another stack, claims that a scan passed when it was not run, edits to files.
