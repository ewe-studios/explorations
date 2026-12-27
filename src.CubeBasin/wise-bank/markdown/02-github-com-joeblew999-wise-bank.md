# github.com/joeblew999/wise-bank

The Wise toolkit wraps banking operations in Go. Its request client is a candidate source for financial reconciliation.

Source `wise-bank/go.mod:1`. This page covers `.` at `7f08f184ab85`.

## Where the code lives

`cmd/wise-server/main.go`, `oauth.go`, `rates.go`, `types.go`, `client.go`, `errors.go`.

Selected declarations and module names in source order include `main`, `generateState`, `getClient`, `setClient`, `startServer`, `renderAuthStatus`, `renderCurrencyOptions`, `renderBalances`, `renderRates`, `renderQuote`, `renderProfiles`, `renderStatements`, `renderRateHistory`.


```mermaid
flowchart TD
    N0["wise-bank source tree"] --> N1["Root"] --> N2["go.mod"] --> N3["github.com/joeblew999/wise-bank"]
```

## Dependency boundary

Declared dependencies include `github.com/go-via/via`, `github.com/go-via/via-plugin-picocss`, `github.com/mark3labs/mcp-go`, `github.com/CAFxX/httpcompression`, `github.com/andybalholm/brotli`, `github.com/bahlo/generic-list-go`, `github.com/buger/jsonparser`, `github.com/google/uuid`, `github.com/invopop/jsonschema`, `github.com/klauspost/compress`, `github.com/mailru/easyjson`, `github.com/spf13/cast`, `github.com/starfederation/datastar-go`, `github.com/valyala/bytebufferpool`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["github.com/joeblew999/wise-bank"] --> N1["github.com/go-via/via"]
```

## Source coverage

This directory contains 36 tracked paths outside nested package directories. The index found declarations in 14. The following files have the most matches. Counts include fields and test helpers.

- `commands/commands.go` · 54 matches
- `recipients.go` · 52 matches
- `transfers.go` · 51 matches
- `quotes.go` · 50 matches

## Read the implementation

Source `wise-bank/cmd/wise-server/main.go:1`

```go
package main

import (
	"context"
```

Source `wise-bank/cmd/wise-server/main.go:29`

```go
func main() {
	port := flag.String("port", "8080", "Server port")
	sandbox := flag.Bool("sandbox", false, "Use sandbox environment")
	flag.Parse()
```

Source `wise-bank/cmd/wise-server/main.go:84`

```go
func generateState() string {
	b := make([]byte, 16)
	rand.Read(b)
	return hex.EncodeToString(b)
```

## Verification

Start with `oauth_test.go`.

**Integration check.** Resolve `github.com/go-via/via` in the environment that builds `github.com/joeblew999/wise-bank`. Record the version before comparing results across deployments.

## Continue

[wise-bank](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
