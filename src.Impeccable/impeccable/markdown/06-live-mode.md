---
title: Live Mode
---

# Live mode: a helper server, a source rewrite, and a crash-safe journal

Live mode keeps a running development page open and lets the user pick an element, cycle design variants, and write the accepted variant back to source. The core decision is that there is no proxy: the user's development server keeps serving the app, and a separate loopback helper server serves only the overlay scripts. Accept is a deterministic source rewrite, not a DOM patch, so framework state survives and the accepted result is real code. This page covers the server, injection, wrap, variants, accept, bake, manual copy edits, the Svelte exception, and the state discipline: journal, locks, turnstile ordering, and crash recovery.

## The no-proxy design

The live server does not sit in front of the user's app. The user's development server continues to serve the app, and a helper server binds the loopback address and serves only the overlay. The agent talks to the helper through an HTTP (Hypertext Transfer Protocol) long-poll. The browser talks through Server-Sent Events (SSE) and POST (a Hypertext Transfer Protocol method that submits data).

The helper is reachable only from the local machine:

```rust
            match TcpListener::bind(("127.0.0.1", port)) {
```

Source: `crates/live/src/live_server.rs:287`

The route table names the two transports:

```rust
  /events              SSE stream (server→browser) + POST (browser→server)
  /poll                Long-poll for agent CLI
```

Source: `crates/live/src/live_server.rs:76-77`

The transport choice is what makes every harness work. Every harness can run a shell command, so the agent side needs only a long-poll over the command-line interface (CLI). No harness-specific transport exists. The browser side uses SSE for push and POST for events.

The long-poll has a timeout, and the SSE stream has a heartbeat. The heartbeat keeps proxies and idle connections alive. The poll parks the agent's request until state changes or the poll timeout fires, whichever comes first. The parked poll is part of the shared HTTP core's design: the turnstile releases each connection's ticket when it is ready, so a parked poll does not block other connections from being read.

The status probe is the identity check the boot runs against a recorded server:

```rust
pub fn probe_status(port: u16, token: &str, timeout_ms: u64) -> bool {
    let url = format!(
        "http://127.0.0.1:{}/status?token={}",
        port,
        crate::util::encode_uri_component(token)
    );
```

Source: `crates/live/src/server.rs:14-20`

## Why no proxy

A proxy design would put the helper server between the browser and the user's development server. Every request would flow through the helper, which would rewrite responses to inject the overlay and forward the rest. The project rejects that for three reasons.

A proxy breaks the development server's own behavior. Hot module replacement, live reload, and websocket connections all assume they talk to the origin. A proxy in front must faithfully replay each one, and every framework differs. A proxy is also a second moving part in the request path: when the app breaks, the user must ask whether the app or the proxy broke. Finally, a proxy sees every byte the app serves, which is a larger trust surface than a helper that serves only the overlay.

The no-proxy design keeps the user's server untouched. The helper binds the loopback address and serves only `/live.js`, the events stream, and the poll endpoint. The user's development server never knows Impeccable is there. The one thing the helper must do is inject the overlay into the app's pages, and that is done once, in source, by the injection adapters.

## The accept transaction

The accept path is a transaction, and it is worth reading the steps in order. The server takes the per-file lock first. It re-reads the source. It verifies that the variant the user picked is still the one in the source. It rewrites. It releases the lock.

How the proof works: the variant wrapper carries the session id, and the server re-reads the source to confirm the session id and the picked variant's markup are still present in the form the server wrote. The server never trusts the browser's claim that the variant is the current one; it reads the file and compares. If the source changed since the variant was generated, the verification fails and the accept is refused. The agent must regenerate against the new source. This is the same principle as the approved comp: the server never accepts a variant against a source it can no longer prove. The lock is a lock file keyed by a hash of the resolved path, created exclusively; the stale check kills a lock whose owner process is gone, or that is unreadable and older than 60 seconds.

## The variant state machine

A variant passes through a fixed set of states. The agent generates it. The server stores it. The browser renders it through the framework's hot module replacement. The user cycles it. The user accepts it, or rejects it.

The accept path is the critical one. The server takes the per-file lock, re-reads the source, verifies that the variant the user picked is still the one in the source, and rewrites. If the source changed since the variant was generated, the verification fails and the accept is refused. The agent must regenerate against the new source.

Accept leaves one of two artifacts. A `--bake` accept rewrites the rules mechanically and unwraps the wrapper. Anything else leaves a carbonize block: the chosen variant's markup and CSS, marked with `impeccable-carbonize-start` and `impeccable-carbonize-end` comments, for the agent to rewrite into the codebase's own structure. The postcondition scanner verifies that a carbonized result was actually rewritten: a leftover carbonize block is a finding, not silence.

## Crash recovery

Crash recovery has three layers. The injection journal is the first. It records every artifact injection wrote, so a later inject or a remove can heal orphans left by a session that never stopped.

The session journal is the second. It is append-only JSON Lines, so every state change is a durable record. On restart, the server replays the journal to rebuild the session state.

The snapshot cache is the third. It caches the parsed session state, keyed by the journal's byte length, so the server can tell at a glance whether the cache matches the journal. When the journal has grown by more records than the cache was built from, the byte length differs and the cache is discarded and rebuilt from the journal. The byte length is the key because the journal is append-only: any new record changes the length, and a length match means no record has been appended since the cache was built.

The turnstile ordering is what makes all of this safe. Two events that arrive at nearly the same time must apply in the order they arrived, or a stale accept could overwrite a newer edit. The turnstile hands every connection a ticket ordered by arrival, so state changes are serialized in arrival order even though the connections were read in parallel.

## Security posture

The live server has a small, explicit security model. It binds loopback only. It mints a per-run token and checks it on every stateful route. It checks the Origin header on browser events. It confines the `/source` route to files inside the project, resolving symlinks. It returns agent-target results only to the agent that asked for them, so one session cannot read another session's targets.

An agent-target result is any data produced for a specific agent session, such as a variant list or an accept receipt. The holder-only rule keys those results to the polling agent's session id, so a second agent polling the same port with a different session id gets nothing. The recorded-server identity check is the `probe_status` call the boot runs: it hits the loopback `/status` endpoint with the token and compares the answer against the recorded server, so a new boot cannot silently attach to a stale server left by a crashed session.

The manual-copy-edit agent is the one place the server hands work to an external process, and it is the one place the README warns the user to review before trusting. The default is `codex exec` with approvals and sandboxing off. The environment variable `IMPECCABLE_LIVE_COPY_AGENT` can pin it to the chat session or disable it.

The apply prompt carries the staged edits, the edited elements' HTML and nearby text, the page URL, and candidate source paths. The server reads the environment variable once at startup, so changing it mid-session has no effect. If no agent has polled in the last minute, the server runs the local CLI instead, because a staged edit with nobody to apply it must still reach a writer.

## What live mode does not do

Live mode is deliberately not a design tool for production pages. It edits a local checkout only. It does not inject into a deployed site. It does not weaken a production CSP. It does not replace the user's build pipeline: the framework's own hot module replacement renders the variants, and accept rewrites the source so the next real build includes the change.

It is also not a headless design system. It changes one element at a time, through variants the agent generated. It is a steering wheel, not an autopilot. The agent still owns the design judgment; the server owns the source truth and the state discipline.

## Injection adapters

The server must find a place to inject the overlay into the user's framework app. One adapter per framework handles that. The adapters are SvelteKit, Nuxt, TanStack Start, Astro, Next, Vite (and plain HTML), plus a shared tag strategy:

```text
crates/live/src/inject/
  astro.rs
  next.rs
  nuxt.rs
  sveltekit.rs
  tanstack.rs
  tag_strategy.rs
  html.rs
  mod.rs
  detect_utils.rs
```

Source: `crates/live/src/inject/` (directory listing)

Each adapter uses the mechanism its framework already honors. SvelteKit mounts a dev-only shadow host from `+layout.svelte` through a generated component, and leaves `src/app.html` untouched:

```rust
//! JS: live/sveltekit-adapter.mjs + live/frameworks/sveltekit.mjs. Mounts a
//! dev-only shadow host from `+layout.svelte` via a generated
//! `src/lib/impeccable/ImpeccableLiveRoot.svelte`; `src/app.html` stays
//! untouched.
```

Source: `crates/live/src/inject/sveltekit.rs:1-4`

Nuxt writes one client plugin on start and removes it on stop, because Nuxt auto-discovers client plugins:

```rust
//! JS: live/frameworks/nuxt.mjs. Nuxt auto-discovers client plugins, so Live
//! writes one marked `.client.ts` plugin on start and removes it on stop.
```

Source: `crates/live/src/inject/nuxt.rs:1-3`

TanStack Start mounts a dev-only managed component under `src/impeccable/` from the root route. Astro uses the tag strategy with `is:inline` script attributes. Next uses the tag strategy too; its entry exists so the registry can name the project. Static HTML is the terminal fallback, using the generic tag strategy.

The tag strategy is the generic injection mechanism. It injects a `<script>` tag that loads the live overlay script, and it chooses the insertion point from the framework's own HTML entry file: for Vite and plain HTML that is `index.html`, for Next it is the app shell, and for Astro the tag carries `is:inline` so Astro does not process it. The tag is a plain script element pointing at the helper server's `/live.js`, so the user's own scripts and build stay untouched and removal is deleting one tag.

A journal records every injected artifact so removal is complete. The journal is crash-safe:

```rust
//! JS: live/frameworks/journal.mjs. Crash-safe injection journal at
//! `.impeccable/live/inject-journal.json`: what inject wrote, so a later
//! inject or `--remove` can heal orphans left by a session that never
//! stopped.
```

Source: `crates/live/src/journal.rs:1-6`

## Element wrap

`impeccable wrap` finds an element in source and wraps it in a variant container:

```rust
//! JS: live-wrap.mjs -> `impeccable live-wrap` / `wrap`. Find an element in
//! source and wrap it in a variant container (or scaffold a Svelte component
//! preview session), printing where the agent inserts variants.
```

Source: `crates/live/src/live_wrap.rs:1-5`

The wrap is a real source edit. Variants are written into the template inside `data-impeccable-variant` wrappers with one `<style data-impeccable-css>` block. The framework's hot module replacement (HMR) renders them. The source file is the truth: the browser never holds the canonical variant.

## Variant generation and poll

The agent generates variants and sends them to the server. The browser cycles through them. The agent polls for state changes with a long-poll. The browser receives pushes over SSE and posts events back. This loop has no polling in the browser; only the agent polls.

## Accept

Accept is a deterministic source rewrite. The server verifies the variant the user picked against the source, rewrites the source, and returns a receipt. A repeated accept is idempotent because the receipt matches.

The postcondition scanner in `accept_verify` checks that an accepted or carbonized result is real:

```rust
            Marker::Text("impeccable-carbonize-start"),
            "carbonize block not rewritten into permanent form",
```

Source: `crates/live/src/accept_verify.rs:31-32`

## Carbonize and bake

Accept leaves one of two states. A `--bake` accept rewrites the variant rules mechanically onto the element anchor in the owning stylesheet. Anything the rewrite cannot decide mechanically refuses, and accept falls back to a carbonize block the agent bakes by hand:

```rust
//! Mechanical bake of an accepted generate-lane variant. The lane's variants
//! carry no knobs, so what accept leaves behind (the chosen variant inside
//! its `data-impeccable-variant` div, and every variant's CSS in one
//! `<style data-impeccable-css>` block) can be made permanent without an
//! agent: the chosen variant's rules are rewritten from `:scope` to the
//! element's own selector and appended to the stylesheet that already styles
//! it, and the wrapper is unwrapped in source.
```

Source: `crates/live/src/bake.rs:1-9`

Bake is mechanical: the chosen variant's rules are rewritten from `:scope` to the element's own selector and appended to the stylesheet that already styles it, and the wrapper is unwrapped. When no stylesheet exists, no stable selector exists, or plumbing inside the variant cannot be decided mechanically, bake refuses and leaves the carbonize markers for the agent.

## Manual copy edits

The model may also edit copy. Those edits run through a server-verified transaction. The model may only claim entries the server can prove exist in source. Any unreported write rolls the whole batch back.

A claim is a staged edit: the old text, the new text, and the target file. The server verifies each claim by reading the source and confirming the old text is present at the claimed place before it accepts the new text. If the source no longer contains the old text, the claim is refused. An unreported write is a change the model made to a file without staging it, and the server detects it by comparing the file's state against the staged set; any such write rolls the whole batch back, so a half-applied edit cannot leave the source in a state the server did not authorize.

The default agent process is `codex exec`, with `claude --print` as the fallback:

```rust
    if provider == "codex" {
        run_codex(&prompt, cwd, env, &result_path, &log_path, timeout_ms)?;
    } else if provider == "claude" {
        run_claude(&prompt, cwd, env, &result_path, &log_path, timeout_ms)?;
```

Source: `crates/live/src/copy_edit_agent.rs:160-163`

The environment variable `IMPECCABLE_LIVE_COPY_AGENT` controls this: `chat` keeps Apply in the chat session, `off` disables Apply. The agent runs with approvals, permission checks, and sandboxing off. The README warns the user to review the optional `impeccable:manual-edit-validate` script before using live mode in an unfamiliar repository.

## The Svelte exception

Svelte is the one Node exception. The scaffold and accept pipeline need the user's own `svelte/compiler`, which only exists under the project's Node:

```rust
//! The documented Node exception: the Svelte scaffold and accept pipeline
//! need the USER app's own `svelte/compiler` (JS: svelte-ast.mjs
```

Source: `crates/live/src/svelte_bridge.rs:1-2`

A small JavaScript helper runs under the project's Node and talks over JSON Lines (JSONL). The helper is embedded in the binary and written out when needed:

```rust
const HELPER_JS: &str = include_str!("svelte_bridge_helper.mjs");
```

Source: `crates/live/src/svelte_bridge.rs:20`

The bridge refuses when there is no `node`, no resolvable `svelte/compiler`, or a compiler older than 5:

```rust
/// `node`, no resolvable `svelte/compiler`, or a compiler older than 5.
```

Source: `crates/live/src/svelte_bridge.rs:160`

Why does Svelte get a compiler and Vue does not? A Svelte component's style block is compiled into scoped CSS, and the scaffold needs to know the generated class names to target the variant wrapper. The compiler is the only way to get them. Vue's style blocks are simpler and the pipeline treats a `.vue` file as HTML-like with a `<component is="style">` marker, so no compiler is needed. The exception is narrow, documented, and version-checked.

## The generate lane

`impeccable generate` reuses the same server but skips manual picking. The agent boots live mode, finds the named element on the open page, scrolls to it, and delivers a count of variants in the requested direction. A direction is the design intent the user named, such as "bolder", "quieter", or "more editorial"; it comes from the user's request or from a concept-seed roll, and it is the axis the variants vary along.

A knob is a parameter a variant exposes for the browser to adjust without regeneration. A `range` or `toggle` knob drives a CSS custom property, `var(--p-<id>, default)`, and a `steps` knob drives a data attribute, `[data-p-<id>="…"]`:

```text
Author the component `<style>` against `var(--p-<id>, default)` for `range`/`toggle` and `[data-p-<id>="…"]` for `steps`, wrapped in `:global(...)` so runtime knob values on the mounted root reach your rules.
```

Source: `skill/reference/live.md:133`

Knobs are authored in the scoped CSS and baked on accept. A knob-free variant is one whose scoped CSS declares no `--p-` variable and no `data-p-` attribute, such as a flat color swap. A knobby variant declares one, such as `--p-glow: 12px` for a glow strength the user can drag. The variants carry no knobs in the generate lane, which is exactly the condition under which bake is mechanical; a manual live session may have knobs and fall back to carbonize.

## Locks, journal, and crash recovery

Three mechanisms keep state coherent.

Per-file locks prevent two accepts from writing the same file. The lock file is keyed by a hash of the resolved path, created exclusively, and considered stale when the owner process is gone:

```rust
//! JS: live/source-lock.mjs. Per-source-file lock under
//! `<live>/locks/<sha256(abs)[:24]>.lock`, created `wx`, stale when its
//! owner pid is gone (or unreadable and older than 60 s), retried every
//! `retryMs` until `waitMs`, then `source_locked`.
```

Source: `crates/live/src/source_lock.rs:1-7`

A durable session journal is append-only JSONL. A snapshot cache keyed by the journal's byte length gives crash recovery: on restart, the server replays the journal and rebuilds state.

Turnstile ordering reconstructs Node's single-thread ordering. Requests are read in parallel, then wait in arrival order before they touch state. The `Turnstile` in the shared HTTP core hands every connection a ticket ordered by arrival:

```rust
/// hands every connection a ticket, so tickets are ordered by arrival.
```

Source: `crates/common/src/http.rs:547`

This matters because the old `tiny_http` server's connection pool could drop part of a browser's connection burst. The replacement reads each connection in parallel but applies them in arrival order, so two rapid events cannot reorder and corrupt state.

Security is loopback bind, a per-run token, token checks on stateful routes, origin checks, a symlink-confined `/source` route, and holder-only agent-target results.

## The live loop in one diagram

```mermaid
sequenceDiagram
    participant A as agent CLI
    participant S as live helper server
    participant B as browser
    participant F as framework dev server
    participant SRC as source files

    A->>S: wrap / inject
    S->>SRC: write variant wrapper + CSS
    F->>F: HMR renders wrapper
    A->>S: POST variants
    S-->>B: SSE push variants
    B->>B: user cycles variants
    B->>S: POST /events accept
    S->>SRC: take lock, verify, rewrite source
    S-->>A: poll returns accepted receipt
    A->>S: manual copy edit (claim entries)
    S->>SRC: verify each claim, rollback on miss
```

## Aha: the source file is the only truth

**Aha:** accept is a source rewrite, not a DOM patch. The obvious way to make live mode fast is to mutate the DOM in the browser and, when the user accepts, serialize the changed DOM back to source. The project rejects that. A DOM patch looks right in the browser but says nothing about where it should live in the template, which stylesheet owns the rule, or how the framework will render it on the next load. Worse, serializing a mutated DOM produces generated markup that fights the framework's own component model.

The wrap instead writes real variants into the real template, and the framework's HMR renders them. Accept rewrites the source deterministically. The accepted result is the code the agent would have written by hand, and it survives a reload because it is the source. The cost is the whole state discipline this page describes: locks, a journal, turnstile ordering, and a postcondition scanner. That cost is the price of making the browser a view over the truth instead of the truth.

## What to read next

- [04-engines-and-page-acquisition.md](04-engines-and-page-acquisition.md): the snapshot probe the live overlay reuses.
- [05-context-hook-and-install.md](05-context-hook-and-install.md): the hook and install paths that set live mode up.
- [07-comp-fidelity.md](07-comp-fidelity.md): how an accepted result is measured against the approved composition.
- [10-end-to-end-workflows.md](10-end-to-end-workflows.md): the live user journey step by step.
