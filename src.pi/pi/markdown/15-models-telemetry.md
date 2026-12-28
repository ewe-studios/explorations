# How Roam chooses a model and explains a slow turn

A model appears in the picker, a user presses Send, and the first visible answer arrives much later. Which package chose the model? Did the request leave the machine? Is the time spent waiting for a tool part of the provider request? Answering those questions requires separating model discovery, permission checks, execution and diagnostics.

This chapter follows `packages/ai`, `packages/schema` and `packages/telemetry` through `apps/roam`. Paths beginning with `plugins/` are relative to that app.

## One model name, two accounts

Imagine two providers exposing the same model ID. One uses a personal subscription and the other a team gateway. Selecting by model ID alone would make billing and access ambiguous. Roam registers the provider under the **provider thing's ID**. A session choice names both that thing and the model. The Durable reference maps them to `provider` and `modelId`. The network API used to stream the response is yet another choice.

```mermaid
sequenceDiagram
    participant P as Roam picker
    participant S as Server SessionModels
    participant W as Worker provider part
    participant D as Durable generation
    participant A as pi-ai
    participant E as Model endpoint
    P->>S: Which models may these agents use here?
    S-->>P: Offered accounts and models
    W->>S: Resolve selected definitions
    D->>W: Request chosen provider and model
    W->>S: Authorize current definition for these agents
    S-->>W: Per-request authentication or refusal
    W->>A: Dispatch through provider API
    A->>E: Stream request
    E-->>A: Chunks or deferred response
    A-->>D: Normalized events and usage via worker
    D-->>P: Committed conversation view via Chord
```

**Discovery on the server.** `plugins/providers/provider-catalog.ts` combines shipped definitions with the saved pi.dev catalog. `account-catalog.ts` and `compose.ts` narrow those to the account and apply connection settings, custom models and per-model overrides. A compatible endpoint such as a local model server can supply its own configured models. Radius has a separate gateway list in `plugins/radius/gateway-models.ts`. A catalog record describes how a request could be made. It supplies no authority to spend through an account.

**Selection at a workspace.** `plugins/providers/session-models.ts` computes offers for a session's agents or prospective agents. It uses effective grants, including Use inherited through another tick. A removed provider can disappear immediately while newly discovered definitions are still loading. The model picker reads offers. The session persists the choice. Neither operation has to create a model client on the viewing device.

**Resolution in the worker.** `models-in-use.ts` fetches definitions selected by settings, retaining previously used definitions for the worker lifetime during transitions. `worker.ts` contributes provider parts to the harness. The built-in provider implementation loads on demand. `plugins/harness/runtime.ts` supplies a function returning the worker's current Models collection. The running generation uses pi-ai through this collection, bypassing the terminal CLI's session and auth files.

**Authorization at dispatch.** [held-provider.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/providers/held-provider.ts) connects a worker-side provider to the held server object. For the providers plugin's own kinds it asks for authorization with the model and the configuration revision. If that revision is stale, it waits within the same budget for the newer definition and retries once. Losing Use can refuse a request even after a model appeared in the picker. `provider-request.ts` resolves configured credentials and headers per request. The worker can receive request authentication in memory. That is different from handing a secret to the model, a widget or the browser.

**Inference.** `packages/ai/src/models.ts` and `providers/` resolve the request API and normalize provider output. A streamed text fragment, a completed tool call, a stop reason and usage information have different consumers. Durable's generation task turns assistant output into entries and schedules tool work. Image generation and classification have their own registries. Roam's `typed-models.ts` exposes those to tools without treating each image model as a chat choice.

## Which machine makes the inference request?

| Configuration | Connection path | Consequence |
| --- | --- | --- |
| Compatible endpoint on the Pi host | Session worker to configured local address | A phone displaying the session need not run a model |
| Hosted provider | Worker to provider endpoint with request auth | A remote working folder does not move the provider client to the SSH machine |
| Radius models | Radius provider through the configured gateway using the Pi account | Model access depends on the account, organization and models switch |
| Browser entering Roam through Radius | Browser to relay to Pi server to worker | This changes the access path. The chosen model may still run on the Pi host |

For a model endpoint addressed as localhost, identify the process opening the connection. A development server forwarded from a remote machine and an inference endpoint configured on the Pi occupy separate network contexts. The Radius remote-access switch, the models switch and enrollment of a machine serve separate purposes.

A provider may also see traffic between visible turns. `plugins/providers/cache-warming.ts` remembers the last request in memory and can issue a one-token refresh before a useful cache entry expires. It goes through the current held provider and authorization. Reload or worker shutdown loses this warm-up state. It is separate from a durable scheduled follow-up, a user's new submission and recovery of an interrupted generation.

## Where schemas fit

`packages/schema` supplies builders and a validator for JSON Schema. The builders produce ordinary data and an inferred TypeScript type. TypeScript cannot validate a decoded WebSocket message at runtime. The compiler builds checking closures without evaluating generated source, which also suits browser code with a restrictive content security policy.

Consider an illustrative port field. The shape contract is deliberately smaller than the real forward request.

```typescript
import { compile, int, obj, str } from "@earendil-works/pi-schema"

const check = compile(obj({
  port: int({ minimum: 1, maximum: 65535 }),
  name: str()
}))
check.check({ port: 5173, name: "Demo" }) // true
check.errors({ port: -1, name: "Demo" }) // first error path is /port
```

Roam's [checkValue](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/src/api/v1/shared/check-value.ts) caches compiled validators by schema identity in a WeakMap. A valid value returns undefined. For an invalid one it reports the first JSON Pointer path and error. Reusing a declaration avoids compiling it again on every call.

| Boundary | What is checked | What still has to happen |
| --- | --- | --- |
| `src/plugin-manifest.ts` | Manifest fields and declarations | Selection policy, dependencies and facet activation |
| `plugins/radius/remote-protocol.ts` | Message shape on the relay link | Identify the channel, caller, destination and access |
| Chord contract | Parameters and members offered by an object | Admit the principal and check its ticks |
| Durable tool invocation | Model-produced arguments and declared program output | Check current tool availability and authorize the operation |

A syntactically valid port 5173 may still belong to a machine where the session cannot work. Permission to use a machine cannot repair malformed arguments either. Keep a validation error separate from a denial or an unreachable host.

## What telemetry actually records

`packages/telemetry/src/index.ts` defines a callback-based adapter. A host owns a context. A span created by `startSpan` becomes the context for child work. Settlement follows completion of the callback or its promise. A failed operation represented by a normal return needs an explicit status if the adapter is to report failure. Optional capabilities include propagation and typed metrics.

At a process boundary an adapter can inject a JSON-safe string map. The receiving adapter can extract a parent. A span link can relate two operations without making one run for the other's whole lifetime. Carrying a trace identifier grants no privileges. The carrier is diagnostic metadata. It cannot reconstruct a lost task, and persisting a task does not require a tracing backend.

| Source | Signal when instrumented | What it can help answer |
| --- | --- | --- |
| `packages/chord/src/telemetry.ts` | `chord.hold`, `chord.call`, `chord.relay`, `chord.method` | Was the page waiting to bind an object, route a call or run its method? |
| `packages/durable/src/harness/telemetry.ts` | `pi.durable.submit`, `pi.durable.phase`, checkpoint and replay events | Was the input admitted? Which phase ran again? |
| `packages/ai/src/telemetry.ts` | `pi.ai.request`, `pi.ai.poll`, first chunk, token and cost measurements | How long did the provider take to start responding? Was this a poll? |

A phase span covers its invocation and decision commit. It does not stay open for an hour while a task sleeps. A second invocation after wake can produce a second span. An answered question can require several generations, and one generation can involve multiple provider attempts. Counting request spans is a poor way to count questions.

**Default Roam wiring.** The Roam manifest lists pi-telemetry as a development dependency. Chord, Durable and pi-ai depend on it at runtime. `apps/roam/src/server.ts` accepts optional telemetry for its Chord host. `src/api/v1/testing/test-server.ts` can install the in-memory recorder for counted tests. Chord and Durable fall back to no-op contexts, and the normal `Harness.open` call in Roam's harness plugin does not set a telemetry adapter. The availability of telemetry schemas or Chord's SQLite and ingest modules does not establish a running exporter, an external collector or automatic upload to Radius.

The reference in-memory recorder is useful for tests. It retains measurements in process. A durable execution store, an optional telemetry store, synchronization for backup and a hosted observability service have separate retention and access requirements.

## Diagnose a turn with the shipped UI

Open **Session Info** from the session's plus menu. The debug plugin requires Configure on the agent thing because prompts and context can disclose more than a transcript. `plugins/debug/session-debug.ts` reads the worker's Harness. `steps.ts` and `trace.ts` turn stored steps into the waterfall. **This Trace view is reconstructed from execution data.** It works without a dedicated exported span for every row.

1. In **Overview**, check the worker, location, model, queue and usage. A remote location identifies the working machine.
2. In **Tasks**, distinguish an executing phase from a parent waiting for children or sleeping on a signal. A task can be healthy while making no provider requests.
3. In **Trace**, line up provider calls with tool results and nested calls. A long gap after a completed model response can belong to tools. Load earlier entries if the relevant turn lies outside the first page.
4. In **Prompt**, compare recorded system sections with the extensions resolved now. In **Context**, compare estimated next input with the last provider count. A changed prompt can explain a fall in cached tokens.
5. In **Data**, inspect the conversation record, inbox, live document and response entries. A queued question without an assistant entry has a different explanation from an interrupted tool.

The debug pane is a privileged source of content. Built-in diagnostic span fields generally record IDs and control metadata. Treat the prompt and raw entries as a separate disclosure decision when sharing a report.

## Evidence and repeatable checks

- Provider selection and dispatch live under `apps/roam/plugins/providers/test/` in `session-models.test.ts`, `models-in-use.test.ts`, `held-provider.test.ts` and `cache-warming.test.ts`.
- Compare `packages/ai/test/telemetry.test.ts` and `telemetry-options.test.ts` with `apps/roam/plugins/debug/test/trace.test.ts`. They test different sources of evidence.
- `packages/schema/test/validator.test.ts` exercises runtime checking. `packages/telemetry/test/propagation.test.ts`, `metrics.test.ts` and `conformance.test.ts` cover adapter semantics.
- Follow [the deployment map](16-deployment.md) to identify which process owns the operation before interpreting its duration.
