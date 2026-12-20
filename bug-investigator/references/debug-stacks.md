# Debugging evidence by stack: Go, Rust, Android, iOS
<!-- Sources: https://pkg.go.dev/runtime (GOTRACEBACK) , https://go.dev/doc/articles/race_detector , https://doc.rust-lang.org/std/backtrace/index.html , https://doc.rust-lang.org/book/ch03-02-data-types.html , https://developer.android.com/studio/debug/logcat , https://developer.android.com/topic/performance/vitals/anr . Checked 2026-12-17. (unverified) = not confirmed on a fetched page (Apple pages were not retrievable). -->
Use these to get evidence in step 2; the root cause still needs a failing reproduction.

## Go
- Panic trace: the first frame in your code is the cause site. `GOTRACEBACK=all` adds all user goroutines (default `single` prints only the failing one); `system` adds runtime frames. A hung process: send `SIGQUIT` to dump all goroutines (practice).
- Intermittent or wrong-result bugs: `go test -race -count=20 ./pkg` (race detector reports only races that ran; needs cgo). `go vet ./...` catches copied locks and misused printf.
- Typical roots: nil map write, nil pointer from an ignored `err`, goroutine leak (blocked channel), shared state without a lock, `defer` in a loop, loop variable captured when `go.mod` is below 1.22, context cancelled too early.

## Rust
- `RUST_BACKTRACE=1` (or `full`) for a panic backtrace; `RUST_LIB_BACKTRACE` takes precedence for library-captured backtraces; values are read once. Build with debug info for readable frames.
- Debug builds panic on integer overflow; release builds wrap: a bug that appears only with `--release` is often overflow, `debug_assert!`, or UB in `unsafe`. Re-run both profiles.
- `cargo test -- --no-capture` shows prints; `cargo test <name> -- --test-threads 1` isolates ordering problems; `cargo clippy` flags many logic slips.
- Typical roots: `unwrap()` on `None`/`Err` from input, slice index out of range, `RefCell` double borrow, deadlock from a `Mutex` held across `.await`, lifetime workaround via `clone()` hiding stale data.

## Android
- `adb logcat` (CLI) or Logcat in Android Studio; filter by `package:mine`, `level:ERROR`, `is:crash` (Studio query keys). Crash = stack trace in logcat with `FATAL EXCEPTION`; take the first frame in your package and the "Caused by" chain.
- ANR: main thread blocked (input not handled within 5 seconds, or slow `BroadcastReceiver`/service); traces in `/data/anr/` via `adb pull` (needs root) or `adb bugreport`; look at what the main thread was doing.
- Environment diffs that cause "works on my device": API level (`targetSdk` behavior changes, exported-component rules), process death and recreation (state lost), config changes (rotation), R8-minified release builds missing keep rules (crash only in release, `ClassNotFoundException` or missing field), background execution limits.
- Run `./gradlew test` for the failing unit first; write the regression test as a JVM test when the logic can be isolated.

## iOS
- Crash logs and symbolication via Xcode (Organizer, Devices and Simulators); debug builds use LLDB breakpoints and the Debug Memory Graph for leaks ((unverified): Apple documentation not retrievable).
- Typical roots (practice): force unwrap or `try!` on external data; UI updated off the main thread; retain cycles (strong `self` in escaping closures); `@State` or observed-object ownership mistakes in SwiftUI; main-thread blocking (watchdog termination); simulator vs device differences (no camera, different architecture, Keychain behavior).
- `xcodebuild test` reproduces a failing unit test headless (needs macOS).
