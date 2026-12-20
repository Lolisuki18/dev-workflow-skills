# Profiling: Go, Rust, Android, iOS
<!-- Sources: https://go.dev/blog/pprof , https://pkg.go.dev/runtime , https://github.com/flamegraph-rs/flamegraph , https://doc.rust-lang.org/cargo/commands/cargo-test.html , https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview , https://developer.android.com/topic/performance/vitals/anr . Checked 2026-12-17. (unverified) = not confirmed on a fetched page (Apple pages were not retrievable). -->
Record the baseline command and numbers first (see SKILL.md); then use one tool below to locate the hotspot.

## Go
- Benchmarks: `go test -bench . -benchmem -cpuprofile=cpu.prof -memprofile=mem.prof`, then `go tool pprof <cpu.prof>`; inside pprof: `top10`, `top5 -cum`, `list <Func>`, `web` (needs graphviz).
- Running service: blank-import `net/http/pprof` (handlers under `/debug/pprof/`), then `go tool pprof http://localhost:6060/debug/pprof/profile` (30 s CPU), `.../heap`, `.../block`. Bind the pprof port to localhost only; never expose it publicly.
- Runtime knobs: `GODEBUG=gctrace=1` (GC log); `GOMAXPROCS` defaults to CPU count / cgroup quota. `go tool trace` for scheduler and latency (practice).
- Typical causes: allocations in hot loops, `fmt.Sprintf` and reflection, per-request goroutine fan-out without limit, lock contention (`block`/`mutex` profiles), unbounded response buffering, missing `http.Client` reuse.

## Rust
- Always measure `--release` (debug builds are far slower and mislead). Add `debug = true` under `[profile.release]` (or `CARGO_PROFILE_RELEASE_DEBUG=true`) so frames have names.
- Flamegraph: `cargo install flamegraph`, then `cargo flamegraph` (runs `cargo run --release`, writes `flamegraph.svg`); needs `perf` on Linux. Elsewhere use the platform sampler (Instruments Time Profiler on macOS, (unverified) Windows tooling).
- Micro-benchmarks: Criterion (check `Cargo.toml`) or `cargo bench` (nightly `#[bench]` is unstable, (practice)). Compare before and after with the same inputs.
- Typical causes: `clone()` in loops, `String` building without capacity, `Vec` reallocation, `Arc<Mutex<>>` contention, blocking calls inside async tasks, debug assertions or logging left on.

## Android
- Use a release-like build: non-debuggable, `profileable`, minified; Macrobenchmark requires this and errors on debuggable apps and on emulators (warns the numbers are not representative). Run on a physical device.
- Macrobenchmark: separate `com.android.test` module with `MacrobenchmarkRule.measureRepeated` and `StartupTimingMetric` / `FrameTimingMetric` / `TraceSectionMetric`; run `./gradlew :macrobenchmark:connectedCheck`; JSON results and Perfetto traces are copied under `build/outputs/connected_android_test_additional_output/`. Open traces in Android Studio or `ui.perfetto.dev`.
- Android Studio Profiler (CPU, memory, network) for a single process; Perfetto for whole-device traces; Layout Inspector for Compose recomposition counts.
- ANR / jank: main thread blocked (input not handled within 5 s causes an ANR); look for disk, network or database work on the main thread, long work inside a composable (runs on every recomposition), synchronous binder calls, lock waits. `StrictMode` finds accidental main-thread I/O in debug. Traces: `adb pull /data/anr/<file>` (needs root) or `adb bugreport`.

## iOS
- Instruments (Xcode): Time Profiler (CPU), Allocations and Leaks (memory), Hangs, SwiftUI view-body counts; profile a release configuration on a real device, not the simulator ((unverified): Apple documentation not retrievable).
- `XCTest` `measure {}` blocks or `XCTClockMetric`/`XCTMemoryMetric` for regression numbers ((unverified)); field data from Xcode Organizer / MetricKit ((unverified)).
- Typical causes (practice): work on the main thread (JSON decoding, image decoding at full size, disk), heavy work in SwiftUI `body`, view identity churn in lists, retain cycles growing memory, synchronous `URLSession` waits.
- `xcrun xctrace` records Instruments traces from the command line ((unverified): not fetched).
