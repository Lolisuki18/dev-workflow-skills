# Pipeline recipes: Go, Rust, Android, iOS
<!-- Sources: https://github.com/actions/setup-go (go-version-file, cache by go.mod/go.sum), https://github.com/dtolnay/rust-toolchain (toolchain, components), https://github.com/gradle/actions/blob/main/setup-gradle/README.md , https://doc.rust-lang.org/clippy/usage.html , https://developer.android.com/studio/test/command-line , https://developer.android.com/studio/write/lint . Action major versions below were the ones shown in each README on 2026-12-17; re-check them. (practice)/(unverified) = not confirmed on a cited page. -->
Use with the structure and rules in `pipeline-templates.md` (least-privilege `permissions`, timeouts, secrets from the provider). Commands come from the repo; these are skeletons for the `steps:` of one job.

## Go
```yaml
- uses: actions/checkout@v7
- uses: actions/setup-go@v7
  with:
    go-version-file: go.mod        # cache is on by default, keyed on go.mod; add cache-dependency-path: go.sum
- run: go vet ./...
- run: go test -race -cover ./...  # -race needs cgo and a C compiler (present on ubuntu-latest)
- run: go build ./...
```
Optional: `golangci-lint` or `staticcheck ./...` only if the repo configures it; `go install golang.org/x/vuln/cmd/govulncheck@latest && govulncheck ./...` as a separate scheduled or non-blocking job.

## Rust
```yaml
- uses: actions/checkout@v7
- uses: dtolnay/rust-toolchain@master   # with an explicit toolchain input the README says use @master
  with:
    toolchain: stable                    # or the pin from rust-toolchain.toml
    components: clippy, rustfmt
- uses: Swatinem/rust-cache@v2          # (unverified) cache action and version, not fetched
- run: cargo fmt --check
- run: cargo clippy --all-targets -- -D warnings
- run: cargo test --workspace --locked
```
`cargo audit` (install `cargo-audit`) as a separate job against `Cargo.lock`.

## Android (Gradle)
```yaml
- uses: actions/checkout@v7
- uses: actions/setup-java@v5
  with: { distribution: temurin, java-version: "17" }   # use the JDK the Android Gradle Plugin version needs
- uses: gradle/actions/setup-gradle@v6
- run: ./gradlew lint test assembleDebug
```
Lint is not run by the normal build, so call it explicitly. Instrumented tests (`./gradlew connectedAndroidTest`) need an emulator: separate, slower job (an emulator action or Gradle Managed Devices, (unverified) not fetched). Upload `**/build/reports/` as an artifact on failure. Release: `bundleRelease` signed with a keystore from the secret store, only on tags or protected branches.

## iOS (Xcode / SwiftPM)
```yaml
runs-on: macos-latest      # macOS minutes cost more; check which Xcode and simulators the image has
steps:
  - uses: actions/checkout@v7
  - run: xcodebuild test -scheme <scheme> -destination 'platform=iOS Simulator,name=<device on the image>' CODE_SIGNING_ALLOWED=NO
  # SwiftPM-only package: - run: swift test
```
`CODE_SIGNING_ALLOWED=NO` is the usual flag for unsigned simulator builds (secondary sources). Cache SwiftPM checkouts keyed by `Package.resolved` (practice). Signing certificates, profiles and App Store keys come from the secret store, on tags only; never on fork PRs.

## Docker (Go and Rust services only; mobile apps are not containerized)
Go: build stage `golang:<version>` with `go mod download` before `COPY . .`, `CGO_ENABLED=0 go build -o /out/app ./cmd/<name>`; runtime `gcr.io/distroless/static` or `alpine`, non-root `USER`, copy only the binary. Rust: build stage `rust:<version>` with `cargo build --release --locked`, copy `target/release/<bin>` to a slim or distroless runtime; to cache dependencies, build a dummy crate first or use a cache mount (practice). If the binary links glibc, the runtime image must match or use a `musl` target (practice). Pin image tags to the repo's toolchain version, not `latest`.
