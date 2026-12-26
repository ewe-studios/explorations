# Decide when a version 2 write can repeat

The version 2 client prepares one request and can issue several attempts. A deadline bounds the whole call. Each attempt also has its own timeout.

```mermaid
flowchart TD
    N0_0["Start call"] --> N0_1["Prepare once"] --> N0_2["Attempt"] --> N0_3["Check remaining budget"] --> N0_4["Retry or finish"]
```

## Trace the boundary

An unsent failure can qualify for another attempt. A lost response is ambiguous. The client permits another attempt for a lost response only if the request is replay safe. It sets that flag for reads using GET and operations that require idempotency. A scoped 429 refusal can qualify before work begins.

`zernio-node/src/v2/send-request.ts:64`

```ts
function startCall({ connection, operationId, operation, input }: {
  connection: V2Connection;
  operationId: string;
  operation: OperationSpec;
  input: RequestInput | undefined;
}): Call {
  return {
    connection,
    prepared: prepareRequest({ connection, operation, input }),
    signal: input?.signal,
    timeout: input?.timeout === undefined ? connection.timeout : normalizeTimeout(input.timeout),
    maxRetries: normalizeMaxRetries(input?.maxRetries) ?? connection.maxRetries,
    budget: startBudget(input?.deadline === undefined ? connection.deadline : normalizeTimeout(input.deadline)),
    observers: observersFor({ operationId, connection, input }),
  };
}
```


`zernio-node/src/v2/send-request.ts:167`

```ts
    replaySafe: operation.method === 'GET' || operation.idempotencyRequired === true,
    binary: operation.binary === true,
  };
```


```mermaid
flowchart TD
    N0_0["Lost response"] --> N0_1["Replay safety check"]
    N1_0["Refusal"] --> N1_1["Check status and scope"]
    N2_0["Eligible retry"] --> N2_1["Count and wait limits"]
```

## What to check

**Key insight** A server wait above 60000 milliseconds stops the retry. A shorter wait can still exhaust the remaining deadline. Check the request identifier and attempt reason before increasing retry counts. This loop belongs to the version 2 client.

`zernio-node/src/v2/retry-decision.ts:5`

```ts
const MAX_RETRY_WAIT_MS = 60_000;

export type AttemptFailure =
  | { kind: 'refused'; error: ZernioV2Error; retryAfterMs: number | undefined }
  | { kind: 'unsent'; error: ZernioV2Error }
  | { kind: 'lost'; error: ZernioV2Error };

export type RetryDecision =
  | { retry: true; waitMs: number; reason: V2AttemptReason }
  | { retry: false; reason: V2AttemptReason };
```


`zernio-node/src/v2/retry-decision.ts:18`

```ts
export function decideRetry({ failure, attempt, maxRetries, replaySafe }: {
  failure: AttemptFailure;
  attempt: number;
  maxRetries: number;
  replaySafe: boolean;
}): RetryDecision {
  const cause = retryCause({ failure, replaySafe });
  if (!cause.retry) return cause;
  if (attempt > maxRetries) return { retry: false, reason: 'max_retries' };
  const askedMs = failure.kind === 'refused' ? failure.retryAfterMs : undefined;
  if (askedMs === undefined) return { retry: true, waitMs: backoffMs(attempt), reason: cause.reason };
  if (askedMs > MAX_RETRY_WAIT_MS) return { retry: false, reason: 'retry_after_too_long' };
  return { retry: true, waitMs: askedMs, reason: cause.reason };
}

function retryCause({ failure, replaySafe }: { failure: AttemptFailure; replaySafe: boolean }): RetryCause {
  if (failure.kind === 'unsent') return { retry: true, reason: 'network_error' };
  if (failure.kind === 'lost') return replaySafe ? { retry: true, reason: connectionReason(failure.error) } : { retry: false, reason: 'not_replay_safe' };
  return replaySafe ? replayableRefusalCause(failure.error) : writeRefusalCause(failure.error);
}
```


`zernio-node/src/v2/retry-decision.ts:43`

```ts
function replayableRefusalCause(error: ZernioV2Error): RetryCause {
  if (error.status === 429) return { retry: true, reason: 'rate_limited' };
  if (error.status === 503) return { retry: true, reason: 'service_unavailable' };
  return error.retryable ? { retry: true, reason: 'retryable_error' } : { retry: false, reason: 'not_retryable' };
}

function writeRefusalCause(error: ZernioV2Error): RetryCause {
  if (refusedBeforeAnyWork(error)) return { retry: true, reason: 'rate_limited_before_work' };
  return { retry: false, reason: replayableRefusalCause(error).retry ? 'not_replay_safe' : 'not_retryable' };
}

function refusedBeforeAnyWork(error: ZernioV2Error): boolean {
  return error.status === 429 && typeof error.details?.['scope'] === 'string';
}
```


`zernio-node/src/v2/send-request.ts:108`

```ts
function planRetry({ call, attempt, failure }: { call: Call; attempt: number; failure: AttemptFailure }): number {
  const decision = withinBudget({
    budget: call.budget,
    decision: decideRetry({ failure, attempt, maxRetries: call.maxRetries, replaySafe: call.prepared.replaySafe }),
  });
  call.observers.attempt(failureReport({ attempt, error: failure.error, decision }));
  if (decision.retry) return decision.waitMs;
  if (decision.reason !== 'deadline_exceeded') throw failure.error;
  throw deadlineExceededError({ deadlineMs: call.budget.deadlineMs, cause: failure.error, requestId: failure.error.requestId });
}

function withinBudget({ budget, decision }: { budget: CallBudget; decision: RetryDecision }): RetryDecision {
  return decision.retry && !budget.allowsWait(decision.waitMs) ? { retry: false, reason: 'deadline_exceeded' } : decision;
}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-cli](../../zernio-cli/markdown/README.md)

Previous · [Bind each request to its workspace](00-overview.md)

Next · [Version 2 operation map](02-v2.md)
