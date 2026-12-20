## Rust (services / CLIs / libraries)
- Modules or workspace crates follow the declared style; domain types do not import the web or DB crate; `main` is thin and the logic lives in a library crate or module (testable).
- Errors are `Result`; library crates return typed errors; handlers map errors to responses in one place. `unwrap`/`expect`/indexing/slicing on user input or I/O is a finding; in tests or provably-infallible spots it is not.
- Every `unsafe` block has a `// SAFETY:` comment and is as small as possible; flag `unsafe` without justification.
- Async code: no blocking calls (sync I/O, heavy CPU, `std::thread::sleep`) on the executor; no `std::sync::Mutex` guard held across `.await`.
- `Cargo.lock` committed for binaries; `cargo clippy` and `cargo fmt --check` configured in CI.

### Tools and stack checks
<!-- Sources: https://doc.rust-lang.org/book/ch03-02-data-types.html , https://doc.rust-lang.org/reference/behavior-considered-undefined.html , https://doc.rust-lang.org/clippy/usage.html , https://rustsec.org/ , https://doc.rust-lang.org/cargo/commands/cargo-test.html . Checked 2026-12-17. Bullets marked (practice) are general practice, not from a cited page. -->
- Markers: `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`, `[workspace]` members, `edition` field.
- Run if possible, quote real output, else write "not run": `cargo clippy --all-targets` (CI form: `-- -D warnings`; newer Cargo can use `CARGO_BUILD_WARNINGS=deny`, check the installed version); `cargo fmt --check`; `cargo test --workspace` (runs unit, integration and doc tests); `cargo audit` (RustSec advisories against `Cargo.lock`; needs `cargo-audit` installed).
- Integer overflow: debug builds panic, release builds wrap (two's complement) unless overflow checks are enabled; untrusted arithmetic should use `checked_*`, `saturating_*` or `overflowing_*`. Check `[profile.release] overflow-checks` in `Cargo.toml`.
- `unsafe`: the compiler no longer protects the block; undefined behavior includes data races, dangling or misaligned access, aliasing violations on `&`/`&mut`, and invalid values (for example a `bool` that is not 0 or 1). Each block needs a safety comment naming the invariant it relies on; look at `transmute`, `from_raw_parts`, `get_unchecked`, `static mut` and raw FFI without a safe wrapper.
- (practice) `unwrap`/`expect`/slice indexing on input from the network, files or env (a panic is a denial of service in a server); `std::sync::Mutex` guard held across `.await`; `.clone()` only to silence the borrow checker.
