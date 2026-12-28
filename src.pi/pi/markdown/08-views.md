# What runs when Roam opens an app?

Imagine asking Pi to build a dashboard. A dashboard can be a Roam app installed as a plugin, a widget the agent made in a conversation, an HTML file in the checkout, or a separate web service running on port 5173. These take different routes even if the screenshots look identical.

| What you open | What renders it | Where code runs | What to share |
| --- | --- | --- | --- |
| Roam's Coding app | React component in the Roam page | Web facet on your device, server and worker facets on the Pi | A Roam route or invitation |
| Interactive widget | Sandboxed iframe inside a pane | Widget scripts in the viewer's browser engine | A link to the widget, optionally a version |
| HTML file in Files | Static sandboxed iframe | Browser renders markup and inline styling, scripts disabled | A file view accessible to the recipient |
| Running web product | Its own site, normally opened in another tab | Backend on selected machine, frontend in visiting browser | Owner or public forward URL |
| Agent's code mode script | No page required | Fresh QuickJS VM in a worker thread on the Pi | Script results, or the resource created by its calls |

## The outer window

```mermaid
flowchart TD
    Browser[Browser tab or installed web app] --> Page[Roam page]
    Mac[SwiftUI WebView] --> Page
    Windows[WinUI WebView2] --> Page
    Radius[Radius web shell] -->|cross-origin frame| Page
    Page --> Root[React PageRoot]
    Root --> App[Coding app and panes]
    App --> Widget[Widget iframe with scripts]
    App --> Static[Files iframe without scripts]
    App -->|open another tab| Product[Forwarded product origin]
    Page -->|authenticated Chord link| Server[Pi server]
```

On macOS, [PiPage.swift](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam-mac/PiKit/Sources/Window/PiPage.swift) embeds `WebView(model.page)`. On Windows, [PageHost.cs](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam-windows/Pi/PageHost.cs) initializes WebView2. It intercepts navigation and new-window requests, asks the window model for a decision and hands approved external destinations to the OS launcher. The native title bar can overlap the web content. The page needs to know what space remains.

In `apps/roam/plugins/host-bridge/transport.ts` the page selects a native channel, a cross-origin parent message channel for Radius, or no host in an ordinary tab. `handshake.ts` processes numbered hello and value messages. The bridge reports readiness after painting and exchanges layout, appearance and supported navigation information. The framed path checks messages before pinning the parent origin. The signed-out page can signal that it needs sign-in even before plugins start.

A remote session in Radius can therefore have **two nested frames**. The outer shell frames Roam. Inside Roam a widget runs in its own restricted frame. Each boundary has its own protocol. Sending a message to the widget's parent does not give the widget the shell's native capabilities.

## One page serves many products

Follow [server.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/src/server.ts) and [page.tsx](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/src/web/page.tsx). Paths below are relative to `apps/roam`.

1. `createHttp` sets up the HTTP surface and `/chord` link endpoint. `webSurface` wires the web entry, plugins, build cache and page handler at `/` and `/*`. The HTML assembled by `pageHtml` includes nonce-bearing head scripts, installable app metadata, styles, the Chord bootstrap and a root div. A deep link can load directly because the server supplies the application shell for that path.
2. Page code and assets are public. Authentication controls access to live data. The signed-in entry uses React DOM's `createRoot` and calls Chord's `startPage` with host modules, the core page and things facets and a connector to the current origin's `/chord`. A signed-out visit takes the sign-in path.
3. The chrome plugin contributes the `PageRoot` component. The base registers the slot in `src/web/page-facet.ts`. `src/web/no-root.tsx` supplies recovery instructions if the registry is usable but no plugin fills it. A failed web facet can therefore be diagnosed separately from an unreachable server.
4. `plugins/coding/web.tsx` registers `CodingAppView` under `pi.coding.app` with `appView`, including its route parser. The registry in `src/things/apps.ts` belongs to the page. A workspace's persisted Opens with choice names an app. The server need not build a new HTML file or allocate a new HTTP route for every workspace.
5. `src/things/page-view.ts` resolves the target. `app-order.ts` selects the renderer. An explicit `?view=` takes the view path. A registered `?app=` selects that app. Otherwise the deepest applicable Opens with choice wins, with the normal view order as fallback. At home the default app and available listed apps matter. The component receives root, path, focus and its part of the route.
6. Components hold Chord contracts and subscribe to authorized state. A plugin apply can replace the web code and remount the root. Page slots can keep selected state across remounts. Component-local variables, persistent documents and the server's worker lifetime have different rules.

A conventional plugin web facet runs with page privileges. Server and worker facets execute trusted host code. The set of host modules determines what a facet can import through the plugin API. Treat installing such a plugin as a trust decision. The protections of a widget iframe and the limits of QuickJS do not automatically apply to these facets.

The installable website also has a **service worker**. `src/web/public/sw.js` caches the application shell, content-named bundles and selected assets. Top-level app navigation can fall back to a cached shell if the network fails or takes over three seconds. Framed navigations and plugin routes take the network path. An offline shell can draw while its data holds wait. This browser worker has no role in scheduling a Durable task.

## How an agent creates a widget

```mermaid
sequenceDiagram
    participant Q as QuickJS script
    participant W as Session worker
    participant S as Widget server facet
    participant P as Roam page
    participant F as Widget iframe
    Q->>W: Call widget make with HTML
    W->>S: Check rights and create widget
    S-->>W: Widget ID and version
    W-->>Q: Structured result
    P->>S: Hold widget and request frame URL
    S-->>P: Path-bound one-use URL
    P->>F: Mount sandboxed iframe
    F->>S: Fetch version through HTTP route
    S-->>F: Bridge and HTML under frame policy
    F-->>P: Ready
    P->>F: State module and current values
    F->>P: Proposed change
    P->>S: Commit checked operations
    S-->>P: Updated state and revision
    P-->>F: Confirm and reconcile
```

The agent can call `pi__html_widgets__widget__make` through code mode and ask `pi__things__workspace__open` to show the resulting thing. The first operation produces a versioned resource. The second requests a view. The agent's orchestration script can finish before any person opens it. Opening it tomorrow does not require the model to generate the HTML again.

The HTML is data on the server. In `plugins/html-widgets/store.ts` the versions table is keyed by widget ID and version. A new version stores the whole document, up to 2 MiB. The separate state document is keyed by widget ID alone. An old version URL can therefore run old code against **today's state**. Keeping state changes backward compatible matters when old version links circulate.

`widget-route.ts` interprets an empty view suffix as newest and a positive integer as a pinned version. `widget-view.tsx` requests newest version metadata, state and presence. The server's `frame` method asks the sign-in service for a one-use URL scoped to the exact path. The URL has the following shape, with placeholders.

```text
/x/pi.html-widgets/frame/<workspace>/<widget>/<version>?pi-roam-token=<temporary-token>
```

`serveFrames` in `plugins/html-widgets/server.ts` registers the GET handler through Chord's Http registry. A real person's sign-in is required for the frame URL. The default one-use token lasts up to 60 seconds. The handler holds the named widget under that identity and checks Read through the load, including a revocation before the response. This URL serves one frame. Share the **outer thing address** so each viewer obtains a fresh frame under their own identity.

## What the sandbox allows

[widget-frame.tsx](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/html-widgets/widget-frame.tsx) sets `sandbox="allow-scripts allow-modals"`. [frame.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/html-widgets/frame.ts) repeats the sandbox in the response policy. Omitting same-origin privileges gives the document an opaque origin. It cannot directly read the surrounding page's DOM or local sign-in storage. The policy restricts framing to the Pi page and, where applicable, its approved outer shell. It disallows nested frames, objects, base rewriting and form submission. The sandbox withholds popups, top navigation and direct downloads.

**The widget still runs active web code.** The policy allows inline and dynamically evaluated scripts, WebAssembly, blob workers, HTTPS scripts and HTTPS connections. A chart library can load from a CDN. State given to a widget is visible to the code it executes. Origin isolation does not make that state confidential from the widget's scripts or prevent outbound HTTPS requests.

`frame.ts` inserts a bridge before widget scripts. The view checks the event source against the current iframe's content window and decodes messages on the widget channel. The frame accepts the parent as its peer. Messages to an opaque frame use a wildcard target origin, making the source-window and message checks important. The bridge supplies a limited API.

| Operation | Effect and limit |
| --- | --- |
| `pi.state.change` | Edit shared JSON through a tracked draft. The server checks operations and the resulting 1 MiB size bound |
| `pi.presence.set` | Publish up to 4 KB of transient state at most ten times per second. The value goes away with the frame |
| `pi.send` | Send up to 64 KB of JSON as the viewing person to the containing session's main agent. Requires Send and a session |
| `pi.download` | Hand a Blob to the parent. The person must confirm saving in Pi's own UI. The parent uses a cleaned filename and a generic binary MIME type |

**Read has a surprising consequence.** Widget Read includes changing its shared state. Write, granted at Participant for this kind, includes publishing versions and running code in open frames. A widget that presents a read-only-looking chart may still let viewers change shared values. A widget send is attributed to the viewing person and includes widget provenance. The script can initiate it. A download has a separate confirmation step.

## Two tabs, one state

The page posts the state module bundled from `state-bridge.ts`. Each iframe overlays pending local changes on the confirmed server value. A change computes Chord Delta operations, posts them, and redraws optimistically. An acknowledgment names the accepted revision. The overlay remains until the incoming state reaches that revision. A refusal drops the change and rejects its promise. Other outstanding changes are reapplied individually.

Server state starts as an empty object at revision zero. The keyed persistent document takes another base when `deltasSinceBase >= 64`. This policy bounds replay for the widget's state and is independent of the immutable HTML versions. Two writers assigning the same field can overwrite each other. A checklist keyed by stable item IDs lets independent edits touch different paths. A shared counter implemented by reading zero and writing one in two tabs can lose an increment.

## Where a request to run code lands

`plugins/html-widgets/frames.ts` maintains an in-memory hub using Chord reference presence. A frame ID is claimed for a widget and a person by its first report. The worker can request a run against an open frame with Write permission. The server puts an ask on that frame's queue. The page forwards it, the frame executes an async function in its browser JavaScript realm and returns JSON. The normal deadline is ten seconds, configurable up to sixty. A closed tab, lost hold or timeout can produce an error. A timeout by itself does not reverse earlier effects.

This gives two different answers to “where did my JavaScript run?” The **caller** can be a QuickJS code mode script on the Pi. The **requested widget function** runs in a particular person's open iframe. The server coordinates the exchange. Frame presence and pending asks are ephemeral. HTML versions and accepted state revisions persist.

## Why an HTML file can look broken

`plugins/files/page-viewer.tsx` uses an iframe with `sandbox=""` and no referrer. Its static page policy allows inline styling and data pictures and fonts. Scripts, forms, popups and neighboring files do not load. A frontend bundle that expects JavaScript and relative assets will not behave like its development server. The PDF viewer instead uses the browser's PDF support and a blob URL. For an application that needs real server endpoints, read [how product URLs work](09-sharing.md). For who may open and change each view see [identity and permissions](10-access.md).
