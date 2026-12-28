# Zenflow · From a customer message to a working reply

**New to automation?** [Start the hands-on course](zernflow/markdown/18-start.md). Build a three-word help desk, rehearse a comment campaign and learn how to recover a failed send. [Get the first practice flow](zernflow/markdown/20-first-reply.md).

**Planning a TikTok campaign?** [Make a product creative and save an ad draft](zernflow/markdown/29-tiktok-ads.md).

For the engineering walkthrough, start with [one price inquiry](zernflow/markdown/00-overview.md). Follow it from a social account through a rule, a session and an outbound message. The source calls the application **ZernFlow**. It calls the hosted service **Zernio**. Zenflow is the name of this collection.

```mermaid
flowchart LR
    A[Customer] --> B[Social platform]
    B --> C[Zernio]
    C -->|Webhook| D[ZernFlow]
    D <-->|Rules and progress| E[Supabase]
    D -->|Node client| C
    C -->|Reply| B
```

## Choose a reading path

1. **Build a mental model** · [Boundaries](zernflow/markdown/01-architecture.md) → [Connection](zernflow/markdown/02-channels.md) → [Publishing](zernflow/markdown/03-publishing.md) → [Incoming events](zernflow/markdown/04-events.md).
2. **Follow execution** · [Sessions](zernflow/markdown/05-sessions.md) → [Platform formats](zernflow/markdown/06-delivery.md) → [Comments](zernflow/markdown/07-comments.md) → [External data and models](zernflow/markdown/08-outputs.md).
3. **Investigate a failure** · [Missing reply checklist](zernflow/markdown/13-data-flow.md) → [Editor and simulator differences](zernflow/markdown/10-editor.md) → [Recovery and duplicate sends](zernflow/markdown/09-scheduling.md).
4. **Write another client** · [Version 1 messages](zernio-api/markdown/04-messages.md) → [Version 2 message rules](zernio-api/markdown/00-overview.md) → [Retry decisions](zernio-node/markdown/01-retries.md).

## Choose the correct identifier

| Value in the example | Owner | Use |
|---|---|---|
| W1 | ZernFlow workspace | Select the team settings and key |
| A7 | Zernio account | Select the connected sender |
| C3 | ZernFlow channel | Link the account to W1 |
| S6 | Platform sender | Resolve the contact on C3 |
| K4 | ZernFlow contact | Store subscription and tags |
| L9 | ZernFlow conversation | Open the local inbox and control automation |
| R8 | Zernio conversation | Read history and send the reply |
| E2 | Webhook event | Suppress a repeat delivery |

The local inbox accepts L9. The remote service needs R8. See [the request comparison](zernflow/markdown/13-data-flow.md) for both versions. For an incoming 401, compare [the webhook header names](zernflow/markdown/04-events.md).

## What runs together

Only the application path above is required for this example. The other clients can use Zernio independently. Catalogs distribute software. The independent projects at the end share the source directory. Their presence alone supplies no evidence of a runtime dependency.

```mermaid
flowchart TD
    Z[ZernFlow] --> N[Node client]
    T[Terminal client] --> N
    N --> R[Zernio service]
    D[Dify tool] --> R
    U[Unified Inbox] --> R
    A[Chat adapter] --> R
    M[Madison advertising client] --> R
    B[Ads dashboard] --> R
```

**Key insight** The organization [describes the service boundary](.github/markdown/00-overview.md). The hosted backend is closed. These guides trace visible callers, contracts and recorded outcomes. They cannot verify internal queues, token refresh or platform delivery.

## Start with the application

- [zernflow](zernflow/markdown/README.md) · Follow one reply through ZernFlow
- [zernio-api](zernio-api/markdown/README.md) · Read the contract before choosing a route
- [zernio-node](zernio-node/markdown/README.md) · Bind each request to its workspace
- [unified-inbox](unified-inbox/markdown/README.md) · Follow a manual inbox request
- [chat-sdk-adapter](chat-sdk-adapter/markdown/README.md) · Translate a chat thread into a version 2 message
- [zernio-dify-plugin](zernio-dify-plugin/markdown/README.md) · Turn Dify inputs into an inbox request

## Choose a client

- [zernio-cli](zernio-cli/markdown/README.md) · Locate the command that owns a request
- [zernio-python](zernio-python/markdown/README.md) · Find the implementation behind both Python imports
- [zernio-rust](zernio-rust/markdown/README.md) · Read the typed Rust send boundary
- [zernio-php](zernio-php/markdown/README.md) · Choose the PHP response surface
- [social-media-api](social-media-api/markdown/README.md) · Recognize the compatibility interface
- [zernio-blog](zernio-blog/markdown/README.md) · Compare two WhatsApp delivery paths
- [openapi-specs](openapi-specs/markdown/README.md) · Distinguish platform contracts from Zernio operations

## Advertising and measurement

- [madison](madison/markdown/README.md) · Follow an advertising query through Madison
- [ads-dashboard](ads-dashboard/markdown/README.md) · Constrain the browser to advertising reads
- [ad-conversion-tracking](ad-conversion-tracking/markdown/README.md) · Keep browser and server conversions aligned
- [gtm-template](gtm-template/markdown/README.md) · Follow a browser tag from site key to callback
- [social-media-benchmarks](social-media-benchmarks/markdown/README.md) · Read the denominator before comparing results

## Tools and distribution

- [.github](.github/markdown/README.md) · Read the organization entry point
- [crisp-mcp](crisp-mcp/markdown/README.md) · Expose Crisp conversations to a tool client
- [is-bleeding-mcp](is-bleeding-mcp/markdown/README.md) · Trace the local relay to its hosted service
- [dify-plugins](dify-plugins/markdown/README.md) · Separate a marketplace package from its source
- [docker-mcp-registry](docker-mcp-registry/markdown/README.md) · Separate server registration from execution
- [extensions](extensions/markdown/README.md) · Read the Raycast collection as a catalog
- [tensorblock-awesome-mcp-servers](tensorblock-awesome-mcp-servers/markdown/README.md) · Resolve duplicate server listings

## Independent projects in the source directory

- [monid](monid/markdown/README.md) · Load a connector definition before running it
- [TikTok-Api](TikTok-Api/markdown/README.md) · Identify the independent TikTok client
- [TikTokBot](TikTokBot/markdown/README.md) · Locate the older media script boundary
- [proxyproviders](proxyproviders/markdown/README.md) · Locate the provider abstraction
- [everything-web-scraping](everything-web-scraping/markdown/README.md) · Recognize a local teaching environment
- [python-obfuscator](python-obfuscator/markdown/README.md) · Understand the local file boundary

## Grandfather review · 27 December 2026

**Partial pass.** The source checks below pass for the recorded snapshots. The most consequential finding is that a completed session can leave a customer without a reply. Start with the [saved graph and working comparisons](zernflow/markdown/10-editor.md).

| Observation | Where to check first |
|---|---|
| Preview adds a tag, contact stays unchanged | All 11 generic palette actions bypass dispatch. A separate template uses a concrete tag type but omits the action and requests deletion. [Action handling](zernflow/markdown/12-actions.md) |
| Preview chooses a branch, run ends | The canvas saves yes and no. The engine requires true and false. [Condition traversal](zernflow/markdown/10-editor.md) |
| A template fails before a send | Six nodes in Welcome Flow, FAQ Bot and Lead Capture use text. Ordinary inbox delivery iterates messages. [Offline reproduction](zernflow/markdown/17-verification.md) |
| An event appears under the wrong flow | A waiting session can resume one graph and attribute its next step to another. [Resume trace](zernflow/markdown/05-sessions.md) |
| A second application responds during handover | The bundled contract tells listeners to skip standby messages. The local handler omits that check. [Event filters](zernflow/markdown/04-events.md) |

### What the review established

| Dimension | Evidence and limits |
|---|---|
| Names | Matched all 22 application method and route pairs. Found the 97 distinct named exports scanned in the application library in the chapters. A mention alone establishes spelling. |
| Numbers | Checked tracked file counts and revisions for all 31 repositories. Compared 680 numbered chapter excerpts with their source lines. Counts refer to this checkout. |
| Execution | Traced registration, publication, event selection, session recovery and delivery. Ran isolated graphs against the engine and simulator using substitute storage and transport. Hosted behavior remains untested. |
| Coverage | Checked [1,529 v1 operations and 853 named models](zernio-api/markdown/README.md), [193 webhook declarations](zernio-api/markdown/126-events.md), [1,402 v2 operations](zernio-node/markdown/02-v2.md), [1,366 legacy registrations](zernio-cli/markdown/21-dispatch.md) and [1,001 generated commands](zernio-cli/markdown/README.md). These inventories measure different interfaces. |

The review leaves gaps. Twenty-four repositories have one numbered chapter each. For example, [Monid](monid/markdown/00-overview.md) covers loading a connector. Its individual endpoint functions still need review. The shared API inventory does not establish every language-specific default, error path or field conversion in [PHP](zernio-php/markdown/00-overview.md) and [Rust](zernio-rust/markdown/00-overview.md). The same limitation applies to individual entries in [the extension registry](extensions/markdown/00-overview.md). A full pass requires tracing those surfaces and checking remaining prose and diagrams against their implementations.

### Repeat the checks

From src.Zenflow run `python3 review.py` with Git and Ruby available. It reports file and chapter counts per repository, then compares the reference entries with the local sources. Its optional path selects a different collection root. Run `node check-flows.mjs` with Node 26 against trusted source only. Passing assertions reproduce the behavior above, including the defects.

## Source and verification

The collection maps the 31 Git repositories in `/Volumes/MacSSD/GitSources/src.Zernio/`. Each project records its own revision. The references reflect the local snapshots. They can differ from one another and from the current service.

The operation listings use the Python project's OpenAPI version 1 descriptions. The version 2 lists use the Node operation map and terminal command definitions. Example identifiers are fictional. No customer messages were sent.

Run `python3 build.py` in this directory to rebuild the site. Open `html/index.html`. The diagram renderer loads Mermaid from a content delivery network.
