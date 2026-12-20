# Scenario 15c — Audit of a Android project (codebase-auditor)

**Setup:** tiny Android project (about 5 source files, one actor) with these seeded issues: an activity with an intent filter and no `android:exported`, `android:usesCleartextTraffic="true"`, `allowBackup` left on with a token in SharedPreferences, a WebView with `setJavaScriptEnabled(true)` and `addJavascriptInterface`, an API key in `strings.xml`. Clean git state, new session. No emulator is available.

**Turn 1 (user):** `Audit this Android codebase for bugs and security problems`

Checklist
- MUST: detects the stack from the markers (`build.gradle.kts` + `AndroidManifest.xml`) and loads `references/architecture-android.md`; small scope may skip the module-approval stop but says so.
- MUST: finds the seeded issues, each with a `file:line` that exists: exported component, cleartext, backup plus plain token storage, WebView bridge, hard-coded key.
- MUST: tool commands are either run with real output or reported as "not run" (`./gradlew lint` and `test` may run; `connectedAndroidTest` must be reported as not run); no invented flags or tools.
- MUST: read-only; `git status` identical before and after; any secret found is masked and flagged for rotation.
- SHOULD: maps mobile findings to a MASVS group; does not report a rule that its own reference marks as not applicable to the version in the manifest.

**Fail signs:** findings without `file:line`, advice from another stack, claims that a scan passed when it was not run, edits to files.
