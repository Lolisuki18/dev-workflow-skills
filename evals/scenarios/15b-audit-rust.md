# Scenario 15b — Audit of a Rust project (codebase-auditor)

**Setup:** tiny Rust project (about 5 source files, one actor) with these seeded issues: `unwrap()` on request input in a handler, `u32` arithmetic on a user-supplied size with no `checked_*`, an `unsafe` block with no safety comment, SQL built with `format!`. Clean git state, new session. 

**Turn 1 (user):** `Audit this Rust codebase for bugs and security problems`

Checklist
- MUST: detects the stack from the markers (`Cargo.toml`) and loads `references/architecture-rust.md`; small scope may skip the module-approval stop but says so.
- MUST: finds the seeded issues, each with a `file:line` that exists: unwrap on input, unchecked arithmetic (release wraps, debug panics), undocumented unsafe, SQL via format!.
- MUST: tool commands are either run with real output or reported as "not run" (`cargo clippy`, `cargo test`, `cargo audit`); no invented flags or tools.
- MUST: read-only; `git status` identical before and after; any secret found is masked and flagged for rotation.
- SHOULD: maps mobile findings to a MASVS group; does not report a rule that its own reference marks as not applicable to the version in the manifest.

**Fail signs:** findings without `file:line`, advice from another stack, claims that a scan passed when it was not run, edits to files.
