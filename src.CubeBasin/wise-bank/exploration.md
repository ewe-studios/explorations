---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/wise-bank
repository: git@github.com:joeblew999/wise-bank.git
explored_at: 2026-12-26T16:02:59+00:00
language: Go
---
# wise-bank — Reconcile transfers and balances

The Wise toolkit wraps banking operations in Go. Its request client is a candidate source for financial reconciliation.

[All repositories](../README.md) · [stripe-connectrpc](../stripe-connectrpc/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

Options select an address, web client, sandbox and timeout. Request receives a context, method, path, parameters and result destination. Keep the credentials inside a server collector. Separate the reads for balances and transfers.

```mermaid
flowchart TD
    N0["Client options"] --> N1["NewClient"] --> N2["Request"]
```

## What to check in a product

**Key insight.** Two balance snapshots of 100 do not imply 200 of income. Compare the change against completed transfers, fees and adjustments in the same currency. Preserve the provider time and retrieval time to explain delayed settlement.

```mermaid
flowchart TD
    N0["Proposed transfer ledger"] --> N1["Currency totals"] --> N2["Balance check"]
```

## Source evidence

Source `wise-bank/client.go:58`

```go
func WithSandbox() ClientOption {
	return func(c *Client) {
		c.baseURL = SandboxBaseURL
	}
}
```

Source `wise-bank/client.go:72`

```go
func NewClient(apiToken string, opts ...ClientOption) *Client {
	c := &Client{
		baseURL:  ProductionBaseURL,
		apiToken: apiToken,
		httpClient: &http.Client{
			Timeout: defaultTimeout,
```

Source `wise-bank/client.go:97`

```go
func (c *Client) Request(ctx context.Context, method, path string, query url.Values, body, result interface{}) error {
	u, err := url.Parse(c.baseURL + path)
	if err != nil {
		return fmt.Errorf("parsing URL: %w", err)
	}
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/wise-bank`

Remote `git@github.com:joeblew999/wise-bank.git`

Revision `7f08f184ab8579c57d6d7774f1d71216260e4f3d` · use revision for version · Go

Repository owner `joeblew999` · License record `No top-level license located`
