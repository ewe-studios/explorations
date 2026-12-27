# wise-bank source map

The Wise toolkit wraps banking operations in Go. Its request client is a candidate source for financial reconciliation.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/wise-bank`

Remote `git@github.com:joeblew999/wise-bank.git`

Revision `7f08f184ab8579c57d6d7774f1d71216260e4f3d` · use revision for version · Go

Repository owner `joeblew999` · License record `No top-level license located`

## Package boundaries

- [github.com/joeblew999/wise-bank](02-github-com-joeblew999-wise-bank.md) — `go.mod`

The inventory uses tracked files at the recorded revision. It counts 36 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["wise-bank"] --> N1["go.mod"] --> N2["github.com/joeblew999/wise-bank"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `scripts/` | 6 |
| `docs/` | 4 |
| `.claude/` | 1 |
| `.github/` | 1 |
| `cmd/` | 1 |
| `commands/` | 1 |

## Verification targets

Test paths include `oauth_test.go`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["client.go:58"]
    N0 --> N2["client.go:72"]
    N0 --> N3["client.go:97"]
```

## Entry points

Source `wise-bank/client.go:58`

```go
func WithSandbox() ClientOption {
	return func(c *Client) {
		c.baseURL = SandboxBaseURL
```

Source `wise-bank/client.go:72`

```go
func NewClient(apiToken string, opts ...ClientOption) *Client {
	c := &Client{
		baseURL:  ProductionBaseURL,
```

Source `wise-bank/client.go:97`

```go
func (c *Client) Request(ctx context.Context, method, path string, query url.Values, body, result interface{}) error {
	u, err := url.Parse(c.baseURL + path)
	if err != nil {
```

## Continue

[First package](02-github-com-joeblew999-wise-bank.md) · [All repositories](../../README.md) · [stripe-connectrpc](../../stripe-connectrpc/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
