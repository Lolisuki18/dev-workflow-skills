## Go (services / CLIs)
- Packages by feature under `internal/`; `main` only wires config and dependencies; no package-level mutable globals for DB/clients; no import cycles; no `util`/`common` dumping ground.
- Interfaces are small and defined by the consumer; flag an interface only if it is clearly pure ceremony (one trivial implementation, used nowhere else).
- Handlers decode, validate, call a service, encode; no SQL in handlers. `context.Context` is the first parameter and flows from the request to DB/HTTP calls.
- Errors are returned and wrapped with `%w`; no ignored `err` (`_ =`) on I/O or DB calls; `panic` only for programmer errors, with `recover` at the server boundary if used.
- `http.Server` has read/write/idle timeouts (or `ReadHeaderTimeout`); outbound `http.Client` has a timeout; graceful shutdown on signal.

### Tools and stack checks
<!-- Sources: https://go.dev/doc/tutorial/govulncheck , https://go.dev/doc/articles/race_detector , https://go.dev/blog/loopvar-preview , https://pkg.go.dev/net/http , https://staticcheck.dev/docs/ . Checked 2026-12-17. Bullets marked (practice) are general practice, not from a cited page. -->
- Markers: `go.mod` (module path, `go` directive), `go.sum`, `go.work` for multi-module repos.
- Run if possible, quote real output, else write "not run": `go vet ./...`; `staticcheck ./...` (docs: run it in addition to `go vet`); `go test -race ./...` (the race detector needs cgo and a C compiler, costs roughly 2-20x time and 5-10x memory, and only reports races on code paths that actually ran); `govulncheck ./...` (install: `go install golang.org/x/vuln/cmd/govulncheck@latest`; "affected" = your code calls the vulnerable function, "informational" = only imported).
- `http.DefaultClient` is `&Client{}`: `Timeout` zero means no timeout. `http.MaxBytesReader` caps request bodies and returns `*MaxBytesError` past the limit.
- Loop variables are per-iteration only when `go.mod` says `go 1.22` or later; below that, a goroutine or closure capturing the loop variable is a finding.
- (practice) goroutine started with no exit path or with a channel nobody reads; `context.Context` dropped between handler and DB/HTTP call; `err` discarded on I/O; `defer` in a loop; SQL built with `fmt.Sprintf`; `InsecureSkipVerify: true`.
