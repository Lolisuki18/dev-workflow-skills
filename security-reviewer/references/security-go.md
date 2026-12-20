# Security: Go
<!-- Sources: https://go.dev/doc/tutorial/govulncheck , https://go.dev/doc/articles/race_detector , https://pkg.go.dev/net/http , https://go.dev/blog/loopvar-preview . Checked 2026-12-17. (practice) = general practice, not from a cited page. -->
Load with `security-checklist.md` when `go.mod` exists. Findings cite `file:line`.

**Run if possible, else "not run":** `govulncheck ./...` (install `go install golang.org/x/vuln/cmd/govulncheck@latest`; only "affected" findings, where your code calls the vulnerable function, are real exposure; "informational" means imported but not called); `go vet ./...`; `staticcheck ./...`; `go test -race ./...` (needs cgo and a C compiler; finds only races on paths the tests execute).

**Check:**
- `http.Server` with no `ReadHeaderTimeout`/`ReadTimeout`/`IdleTimeout` (slow-client DoS); `http.DefaultClient` or `&http.Client{}` has no timeout (zero = none); request bodies without `http.MaxBytesReader`.
- SQL built with `fmt.Sprintf`, `+` or `strings.Builder` instead of `database/sql` placeholders (`$1`, `?`); same for ORM raw queries.
- (practice) `math/rand` for tokens, IDs or reset codes (use `crypto/rand`); `tls.Config{InsecureSkipVerify: true}`; `exec.Command("sh", "-c", userInput)`; `filepath.Join` with user input and no check that the result stays under the base directory; `text/template` rendering HTML (use `html/template`); `template.HTML(userInput)`.
- (practice) secrets compared with `==` instead of `subtle.ConstantTimeCompare`; errors returned to clients with internal detail; `recover()` that swallows a panic and continues with corrupted state.
- Concurrency: shared map written from several goroutines; with `go` below 1.22 in `go.mod`, a closure or goroutine capturing the loop variable.
- Supply chain: `go.sum` committed, `replace` directives pointing to forks or local paths, `go install pkg@latest` in CI scripts.
