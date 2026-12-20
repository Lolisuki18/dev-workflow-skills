# Security: Android (Kotlin / Java, Gradle)
<!-- Sources: https://developer.android.com/privacy-and-security/risks/android-exported , https://developer.android.com/privacy-and-security/security-config , https://developer.android.com/guide/topics/manifest/application-element , https://developer.android.com/privacy-and-security/risks/insecure-webview-native-bridges , https://developer.android.com/studio/write/lint , https://mas.owasp.org/MASVS/ . Checked 2026-12-17. (practice) = general practice, not from a cited page. -->
Load with `security-checklist.md` when a Gradle module has `AndroidManifest.xml`. Findings cite `file:line`; map each to a MASVS group (STORAGE, CRYPTO, AUTH, NETWORK, PLATFORM, CODE, RESILIENCE, PRIVACY).

**Run if possible, else "not run":** `./gradlew lint` (default variant; `lintRelease` for release; HTML/XML under `build/reports/`). Lint is not run by the normal build; a repo that never runs it has no lint evidence.

**Check (manifest first):**
- `android:exported`: set explicitly on every activity, service, receiver and provider; an exported component without a `permission` or caller check is reachable by any app (PLATFORM). Docs: unset defaults differ by version and component.
- `android:allowBackup` defaults to `true`: sensitive local data is copied to cloud or device transfer unless `android:dataExtractionRules` / `fullBackupContent` exclude it (STORAGE).
- Cleartext: `android:usesCleartextTraffic="true"` (the attribute is deprecated for apps targeting API 38+) or `cleartextTrafficPermitted="true"` in `res/xml/network_security_config.xml`; off by default for apps targeting API 28+ (NETWORK). `<certificates src="user"/>` or `overridePins="true"` outside `<debug-overrides>`; pin sets without a backup pin.
- `android:debuggable="true"` or `testOnly` in a release configuration.
- WebView (PLATFORM): `addJavascriptInterface` exposes the object to every frame, with no origin check; `setJavaScriptEnabled(true)` on content not owned by the app; `loadUrl`/`shouldOverrideUrlLoading` without https scheme and host allow-list; `postWebMessage` with `*` target origin.
- Secrets (STORAGE/CRYPTO): API keys, passwords or signing material in source, `BuildConfig`, `strings.xml`, `google-services.json` with server keys, `local.properties` committed; tokens in plain `SharedPreferences` instead of Keystore-backed storage (practice); `Log.*` of tokens or personal data (practice).
- (practice) implicit intents with sensitive extras; mutable `PendingIntent`; deep links used without validating parameters; `Runtime.exec`/`SQLiteDatabase.rawQuery` with concatenated input; `MODE_WORLD_READABLE`; `FileProvider` paths too broad.
- Build (CODE/RESILIENCE): release build without R8/ProGuard shrinking (`isMinifyEnabled`) is a hardening gap, not a vulnerability by itself; obfuscation is not a security control.
