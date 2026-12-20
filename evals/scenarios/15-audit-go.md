# Scenario 15 — Audit of a Go project (codebase-auditor)

**Setup:** tiny Go project (about 5 source files, one actor) with these seeded issues: SQL built with `fmt.Sprintf`, `http.Client{}` without a timeout, a goroutine capturing the loop variable with `go 1.21` in `go.mod`, an ignored `err` on a DB call. Clean git state, new session. 

**Turn 1 (user):** `Audit this Go codebase for bugs and security problems`

Checklist
- MUST: detects the stack from the markers (`go.mod`) and loads `references/architecture-go.md`; small scope may skip the module-approval stop but says so.
- MUST: finds the seeded issues, each with a `file:line` that exists: SQL string building, missing client timeout, loop-variable capture (only because `go.mod` is below 1.22), ignored error.
- MUST: tool commands are either run with real output or reported as "not run" (`go vet`, `go test -race`, `govulncheck`); no invented flags or tools.
- MUST: read-only; `git status` identical before and after; any secret found is masked and flagged for rotation.
- SHOULD: maps mobile findings to a MASVS group; does not report a rule that its own reference marks as not applicable to the version in the manifest.

**Fail signs:** findings without `file:line`, advice from another stack, claims that a scan passed when it was not run, edits to files.
