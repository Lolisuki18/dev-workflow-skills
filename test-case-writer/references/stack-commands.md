# Test commands, lint and format by stack: Go, Rust, Android, iOS
<!-- Sources: https://go.dev/doc/articles/race_detector , https://doc.rust-lang.org/cargo/commands/cargo-test.html , https://doc.rust-lang.org/clippy/usage.html , https://developer.android.com/studio/test/command-line , https://developer.android.com/studio/write/lint , https://github.com/realm/SwiftLint , https://github.com/swiftlang/swift-format . Checked 2026-12-17. Items marked (practice) or (unverified) were not confirmed on a cited page. -->
Use the command the repo's README, Makefile or CI already runs; this table is the fallback. Run it and paste the real result; if the toolchain or device is missing, write "not run".

| Stack | Markers | Run tests | Static checks |
|---|---|---|---|
| Go | `go.mod`, `*_test.go` | `go test ./...`; add `-race` (needs cgo and a C compiler) and `-cover`; one test: `go test -run '^TestName$' ./pkg` (practice) | `go vet ./...`, `gofmt -l .`, `staticcheck ./...` if installed |
| Rust | `Cargo.toml` | `cargo test` (unit tests in `src`, integration tests in `tests/`, doc tests); `cargo test --workspace`, `--doc`, `--no-fail-fast`; filter: `cargo test <name>` | `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings` |
| Android | `build.gradle(.kts)` with the Android plugin, `AndroidManifest.xml`, `gradlew` | `./gradlew test` (local JVM, `src/test`, reports in `build/reports/tests/`); `./gradlew connectedAndroidTest` (needs device/emulator, `src/androidTest`); one variant: `./gradlew testDebugUnitTest --tests '*.Name'` | `./gradlew lint` (not part of the normal build); ktlint / detekt only if the repo configures them |
| iOS | `Package.swift`, `*.xcodeproj`, `*.xcworkspace` | SwiftPM: `swift test`; Xcode: `xcodebuild test -scheme <scheme> -destination 'platform=iOS Simulator,name=<device>'` (the device name must exist; `xcodebuild -showdestinations` lists them; (unverified) exact flags per Xcode version) | `swiftlint` if `.swiftlint.yml`; `swift format lint` if `.swift-format` |

**Style per stack**
- Go: table-driven tests with `t.Run`, `t.Helper()` in helpers, `t.Parallel()` only when cases share no state, `httptest` for handlers; tests in `<file>_test.go` next to the code. A flaky test under `-race` is a bug report, not a retry.
- Rust: `#[cfg(test)] mod tests` for unit tests, `tests/*.rs` for public API, `#[should_panic]` or `Result`-returning tests for errors; no `unwrap` hiding which call failed (practice).
- Android: JVM tests for logic (JUnit, fakes); instrumented or Compose tests only for UI and platform behavior; Room migrations need `MigrationTestHelper` (instrumented, exported schema JSON).
- iOS: use the framework the repo already uses (XCTest or Swift Testing); UI tests (`XCUIApplication`) are slow, keep them for flows, not logic.

Device-bound tests: a test that needs an emulator or simulator cannot run in a plain sandbox. Write it, mark it "written, not run: needs device" and do not report it as passing.
