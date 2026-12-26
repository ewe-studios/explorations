---
location: /Volumes/MacSSD/GitSources/src.Zernio/is-bleeding-mcp
repository: git@github.com:zernio-dev/is-bleeding-mcp.git
explored_at: 2026-12-26T15:56:32+00:00
revision: cfe30109501421833d1ce00df41adc66b9bf152a
language: JavaScript
---

# is-bleeding-mcp · Trace the local relay to its hosted service

The Model Context Protocol (MCP) relay connects a client using standard input and output to the hosted is-bleeding service. It has no ZernFlow trigger or workspace lookup.

```mermaid
flowchart TD
    N0_0["Input line"] --> N0_1["Parse request"] --> N0_2["Hosted service"] --> N0_3["Response lines"]
```

## Trace the boundary

The relay parses a line before sending it. A parse failure emits error -32700 with a null identifier. The remote call accepts a structured document or an event stream. A 202 response produces no immediate output message.

`is-bleeding-mcp/mcp-stdio.mjs:6`

```mjs
const REQUEST_TIMEOUT_MS = 150_000;

const INTERNAL_ERROR = -32603;

/** The JSON-RPC messages in an SSE body (`data:` lines, one event per blank line), for a server that answers with a stream. */
function messagesInEventStream(body) {
  return body
    .split(/\r?\n\r?\n/)
    .map((event) => event.split(/\r?\n/).filter((line) => line.startsWith('data:')).map((line) => line.slice(5).trimStart()).join('\n'))
    .filter(Boolean)
    .map((data) => JSON.parse(data));
}
```


`is-bleeding-mcp/mcp-stdio.mjs:25`

```mjs
export function relayMcp({ input = process.stdin, output = process.stdout, log = process.stderr, url = MCP_URL, userAgent, fetchImpl = fetch } = {}) {
  let protocolVersion = null;
  const pending = new Set();
  const write = (message) => output.write(`${JSON.stringify(message)}\n`);

  async function relay(line) {
    let message;
    try {
      message = JSON.parse(line);
    } catch {
      write({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } });
      return;
    }
    const id = !Array.isArray(message) && message && 'method' in message && 'id' in message ? message.id : undefined;
    const headers = { 'Content-Type': 'application/json', Accept: 'application/json, text/event-stream', 'User-Agent': userAgent };
    if (protocolVersion) headers['MCP-Protocol-Version'] = protocolVersion;
    try {
      const response = await fetchImpl(url, { method: 'POST', headers, body: line, signal: AbortSignal.timeout(REQUEST_TIMEOUT_MS) });
      if (response.status === 202) return;
      const body = await response.text();
```


```mermaid
flowchart TD
    N0_0["Event stream"] --> N0_1["Extract data lines"] --> N0_2["Parse each event"]
    N1_0["Malformed input"] --> N1_1["Local error"]
```

## What to check

**Key insight** The relay can have several requests in progress. Correlate a result by identifier instead of line position. A transport timeout belongs to the relay. It says nothing about a ZernFlow session.

`is-bleeding-mcp/mcp-stdio.mjs:45`

```mjs
      const isStream = (response.headers.get('content-type') ?? '').includes('text/event-stream');
      let answers;
      try {
        answers = isStream ? messagesInEventStream(body) : [JSON.parse(body)];
      } catch {
        if (id !== undefined) write(errorFor(id, `is-bleeding.com answered HTTP ${response.status} with no MCP message. Try again in a few minutes.`));
        return;
      }
      for (const answer of answers.flat()) {
        if (answer?.result?.protocolVersion && message.method === 'initialize') protocolVersion = answer.result.protocolVersion;
        write(answer);
      }
    } catch (err) {
      const reason = err?.name === 'TimeoutError' || err?.name === 'AbortError' ? `no answer within ${REQUEST_TIMEOUT_MS / 1000}s` : (err?.cause?.code ?? err?.message ?? 'network error');
      log.write(`is-bleeding mcp: ${url} failed: ${reason}\n`);
```


## Reading order

- [Trace the local relay to its hosted service](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`cfe30109501421833d1ce00df41adc66b9bf152a` · JavaScript · MIT License

The source contains 8 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/is-bleeding-mcp`.
