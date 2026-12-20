# Security: Rust
<!-- Sources: https://doc.rust-lang.org/reference/behavior-considered-undefined.html , https://doc.rust-lang.org/book/ch03-02-data-types.html , https://rustsec.org/ , https://doc.rust-lang.org/clippy/usage.html . Checked 2026-12-17. (practice) = general practice, not from a cited page. -->
Load with `security-checklist.md` when `Cargo.toml` exists. Findings cite `file:line`.

**Run if possible, else "not run":** `cargo audit` (checks `Cargo.lock` against RustSec advisories; requires `cargo-audit` installed); `cargo clippy --all-targets`; `cargo test --workspace`. `cargo deny` and `cargo geiger` count only if the repo already uses them.

**Check:**
- Every `unsafe` block or `unsafe fn`: is there a safety comment naming the invariant? Undefined behavior includes data races, dangling or misaligned reads and writes, aliasing violations on `&`/`&mut`, and invalid values (for example a `bool` that is not 0 or 1). Review `transmute`, `from_raw_parts`, `get_unchecked`, `static mut`, `unsafe impl Send/Sync`, FFI calls.
- Release builds do not check integer overflow by default; they wrap. Arithmetic on sizes, lengths, prices or counts from input uses `checked_*`/`saturating_*`, or `[profile.release] overflow-checks = true` is set (read `Cargo.toml`). `as` casts between integer types truncate silently (practice).
- `unwrap()`, `expect()`, `[i]` indexing and slicing, `RefCell::borrow_mut` on a path reachable from input: a panic is a denial of service in a server (practice); also check `panic = "abort"` in the release profile, which turns any panic into a process exit.
- (practice) SQL via `format!` instead of bound parameters (`sqlx::query!`, `query_as` with `$1`); `Command::new("sh").arg("-c").arg(input)`; user-controlled path joined to a base without canonicalize-and-prefix check; `rand::thread_rng` is fine for non-crypto only, tokens need `OsRng`/`getrandom`; `danger_accept_invalid_certs(true)`.
- Async: `std::sync::Mutex` guard held across `.await`; unbounded channels or `Vec` growth fed by clients.
- Supply chain: `Cargo.lock` committed for binaries, git or path dependencies, `build.rs` and proc-macro crates (run code at build time), yanked versions.
