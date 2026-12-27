---
location: /Volumes/MacSSD/GitSources/src.Zernio/zernio-node
repository: git@github.com:zernio-dev/zernio-node.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 0ec19250dc933358dd1c4b340a78e9910fbcc4b7
language: TypeScript
---

# zernio-node · Bind each request to its workspace

ZernFlow imports the Node software development kit (SDK). Its constructor holds the credential. The generated method supplies the route. The app owns the values that fill it.

```mermaid
flowchart TD
    N0_0["Workspace key"] --> N0_1["Zernio instance"] --> N0_2["Bound messages method"] --> N0_3["Generated POST"]
```

## Trace the boundary

The adjacent checkout builds a separate transport for each client. Suppose W1 and W2 send concurrently. Each interceptor closes over its own instance. Sharing the last installed interceptor across calls would let one workspace supply the other workspace’s credential. The default timeout is 300000 milliseconds here.

`zernio-node/src/client.ts:4540`

```ts
    this.baseURL = options.baseURL ?? 'https://zernio.com/api';
    // AbortSignal.timeout throws a RangeError outside uint32 integers, and `timeout` was
    // ignored by every earlier release, so no value an integrator already passes may start throwing.
    const timeout = options.timeout ?? 300000;
    this._timeout =
      timeout > 0 && Number.isFinite(timeout) ? Math.min(Math.ceil(timeout), 2 ** 32 - 1) : undefined;
```


`zernio-node/src/client.ts:4565`

```ts
    });
    this._client = createClient(
      createConfig({
        baseUrl: this.baseURL,
        headers: this._headers,
        fetch: options.fetch,
      })
    );

    // Deno / WinterCG compatibility: operations dispatch through a wrapper
    // that strips the `client` selector from request options (see
    // `_stripClientSelector`).
    this._dispatchClient = Zernio._stripClientSelector(this._client);

    // Add auth interceptor
    this._client.interceptors.request.use((request) => {
      request.headers.set('Authorization', `Bearer ${this.apiKey}`);
      return request;
    });
```


```mermaid
flowchart TD
    N0_0["Response accepted"] --> N0_1["Return data to caller"]
    N1_0["Non-success status"] --> N1_1["Read optional error body"] --> N1_2["Throw parsed error"]
```

## What to check

**Key insight** The generated method accepts a client selector. The wrapper binds it so that the caller can use messages.sendInboxMessage. Version 2 has its own retry loop. Do not transfer those retry assumptions to the locked ZernFlow dependency.

`zernio-node/src/client.ts:2817`

```ts
    deleteInboxConversation: this._bind(deleteInboxConversation),
    getInboxConversationMessages: this._bind(getInboxConversationMessages),
    sendInboxMessage: this._bind(sendInboxMessage),
    editInboxMessage: this._bind(editInboxMessage),
    deleteInboxMessage: this._bind(deleteInboxMessage),
```


`zernio-node/src/generated/sdk.gen.ts:10205`

```ts
export const sendInboxMessage = <ThrowOnError extends boolean = false>(options: OptionsLegacyParser<SendInboxMessageData, ThrowOnError>) => {
    return (options?.client ?? client).post<SendInboxMessageResponse, SendInboxMessageError, ThrowOnError>({
        ...options,
        url: '/v1/inbox/conversations/{conversationId}/messages'
    });
};
```


`zernio-node/src/client.ts:4585`

```ts
    // Add error handling interceptor
    this._client.interceptors.response.use(async (response) => {
      if (!response.ok) {
        let body: Record<string, unknown> | undefined;
        try {
          body = (await response.clone().json()) as Record<string, unknown>;
        } catch {
          // Ignore JSON parse errors
        }
        throw parseApiError(response, body);
      }
      return response;
    });
  }
```


`zernio-node/src/v2/send-request.ts:39`

```ts
export async function sendRequest<TData>({ connection, operationId, operation, input }: {
  connection: V2Connection;
  operationId: string;
  operation: OperationSpec;
  input: RequestInput | undefined;
}): Promise<SentResponse<TData>> {
  const call = startCall({ connection, operationId, operation, input });
  let lastFinished: ZernioV2Error | undefined;
  for (let attempt = 1; ; attempt++) {
    const window = call.budget.attemptWindow(call.timeout);
    if (window.exhausted) throw deadlineExceededError({ deadlineMs: call.budget.deadlineMs, cause: lastFinished, requestId: lastFinished?.requestId ?? null });
    const outcome = await attemptOnce({ connection, prepared: call.prepared, timeout: window.timeout, signal: call.signal });
    if (outcome.kind === 'ok') return finishCall({ call, attempt, sent: outcome.sent }) as SentResponse<TData>;
    if (outcome.kind === 'cancelled') throw cancelCall({ call, attempt, lastFinished, reason: outcome.reason });
    if (window.cutsAttempt && outcome.error.code === 'timeout') throw cutByDeadline({ call, attempt, error: outcome.error, lastFinished });
    const waitMs = planRetry({ call, attempt, failure: outcome });
    lastFinished = outcome.error;
    await waitBeforeRetry({ call, waitMs, lastFinished });
  }
}
```


## Separate the wire requirement from the caller option

Version 2 prepareRequest first checks input.idempotencyKey, then a caller header. When the operation requires a key and neither exists, the client generates one. The retry loop reuses the prepared request. Two new calls can choose different keys. This explains why a generated command can mark the key flag optional even when the wire contract requires a key.

The client uses the operation's required marker and GET method to decide replay safety. Supplying a header alone does not change that classification.


`zernio-node/src/v2/send-request.ts:147`

```ts

function prepareRequest({ connection, operation, input }: {
  connection: V2Connection;
  operation: OperationSpec;
  input: RequestInput | undefined;
}): PreparedRequest {
  const url = `${connection.baseURL.replace(/\/+$/, '')}${resolvePath(operation.path, input?.path)}${queryString(input?.query)}`;
  const headers = mergeHeaders([{ Accept: 'application/json' }, connection.headers, input?.headers]);
  setHeader(headers, ['Authorization', `Bearer ${connection.apiKey()}`]);
  const callerKey = input?.idempotencyKey ?? idempotencyKeyOf(input?.headers);
  const idempotencyKey = callerKey ?? (operation.idempotencyRequired ? randomId() : undefined);
  if (idempotencyKey !== undefined) setHeader(headers, ['Idempotency-Key', idempotencyKey]);
  const init: RequestInit = { method: operation.method, headers };
  if (input?.body !== undefined) {
    setHeader(headers, ['Content-Type', 'application/json']);
    init.body = JSON.stringify(input.body);
  }
  return {
    url,
    init,
    replaySafe: operation.method === 'GET' || operation.idempotencyRequired === true,
    binary: operation.binary === true,
  };
}
```



`zernio-node/src/v2/generated/operations.gen.ts:1097`

```ts
  sendMessage: { method: 'POST', path: '/messages', idempotencyRequired: true },
```

## Reading order

- [Bind each request to its workspace](markdown/00-overview.md)
- [Decide when a version 2 write can repeat](markdown/01-retries.md)
- [Version 2 operation map](markdown/02-v2.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`0ec19250dc933358dd1c4b340a78e9910fbcc4b7` · TypeScript · Apache License

The source contains 47 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-node`.
