# How a Roam URL finds a page or a running product

A link answers three separate questions. Which host can the browser reach? Which resource should that host show? What may the visitor do? A single “Copy link” gesture can conceal all three.

| Desired outcome | Mechanism | What the recipient gets |
| --- | --- | --- |
| Reopen a shared session or widget | Copy link | A destination. Existing authorization still applies |
| Invite a colleague | Share by link | A redeemable grant for a place or thing, subject to role, expiry and use count |
| Sign in as yourself elsewhere | Sign in another device | A one-use credential for the same person |
| See your development server remotely | Private port forward | Owner-authenticated access to one running service |
| Show a product to someone outside Pi | Public port forward | Anonymous access to the forwarded service. The product can still enforce its own login |

Paths below are relative to `apps/roam` unless noted. The evidence is the Pi-side code at the pinned revision. The separately operated Radius gateway's internal DNS provisioning, databases and deployment are outside this checkout.

## First resolve the destination

Roam can generate an arrival address without querying the server for every ancestor. `useLinks` in the things layer builds the address from target IDs. A direct arrival in `src/things/page-view.ts` holds `Locate`. On success the page replaces the short address with a full path in the same history step. Denial leaves the destination unavailable.

```text
/at/w/<session-id>?from=pi.coding.app
/w/<pi-id>/<project-id>/<session-id>?app=pi.coding.app
/at/w/<workspace-id>/t/<widget-id>
```

The destination contains neither a serialized transcript nor the worker's PID. The path describes the workspace hierarchy, `/t/` selects a thing, `/-/` introduces a view-specific route, and `?app=` or `?view=` can select the renderer. A widget can pin a version in its view-specific suffix. Once the appropriate view mounts, its references supply the authorized data.

`plugins/things/target-commands.tsx` contributes Copy link. `src/things/public-address-object.ts` collects live `PublicAddresses` contributions and exposes `PublicBase`. A relay takes precedence over a configured hostname. With neither, a local link may make sense only on the original device. Sending another person a URL beginning with localhost sends their browser to their own machine.

## How Radius discovers a Pi

```mermaid
sequenceDiagram
    participant A as Owner
    participant P as Pi server
    participant R as Radius gateway
    participant B as Remote browser
    A->>P: Sign in and enable remote access
    P->>P: Resolve persistent server UUID
    P->>R: Outbound authenticated host WebSocket
    R-->>P: Pi origin, join URL and forward templates
    P->>R: Report users and live admissions
    B->>R: Open Pi route in shell
    R->>P: Open HTTP channel with principal
    P->>P: Validate channel and serve local page
    P-->>R: Stream response
    R-->>B: Page inside shell
    B->>R: Open Chord WebSocket
    R->>P: Connect dedicated socket channel
    P->>P: Authenticate and admit object holds
```

1. `pi-roam login --radius` initiates account sign-in and enables remote access on approval. [remote.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/radius/remote.ts) keeps the registration with the gateway, organization, principal, server UUID and addresses. The Pi generates the UUID. Ordinary restarts reuse it. Changing account or gateway can change both UUID and origin. Browser storage is scoped to the origin.
2. [remote-link.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/radius/remote-link.ts) obtains a fresh bearer and opens an outbound WebSocket at `/v1/servers/<server>/connect`. The host protocol is `pi-server.host.v6`. The connect carries a display name, bridge and channel-ticket support and the invite prefix. Renaming a live Pi uses a separate name update. A heartbeat detects a stale link. Replacement handling avoids two processes repeatedly displacing each other.
3. `relay-origins.ts` validates the upgrade answer. `x-radius-origin` identifies the Pi origin and `x-radius-join-url` gives the invitation base. Separate headers `x-radius-forward-origin` and `x-radius-public-forward-origin` supply templates for product links. Roam checks that each template has one forward placeholder and produces an origin. A missing template can leave a URL null even when the forward row exists.
4. `access-report.ts` publishes the access list at `PUT /v1/servers/<server>/access` on connect and changes. `reported-access.ts` derives it from Radius identities with roles at live places and admissions with live sign-ins. A failed report is repaired on another change or connect. A role at the relay and a permission on a particular Pi object answer different questions.
5. `gateway.ts` spells the default gateway as `https://radius.pi.dev` and its framing shell as `https://radius.earendil.com`. `shellPageOf` constructs `<shell>/pi/<organization>/<server>`. The page route follows that base. A custom gateway can have a configured `PI_ROAM_RADIUS_SHELL`. Without a known shell the registered origin is the fallback. These are source defaults, not a live service availability check.

Incoming HTTP is streamed to loopback with flow control by `remote-http.ts`. WebSockets such as the page's Chord connection use a separate channel socket in `remote-socket.ts`. The host link coordinates channels. The user does not have to expose the Pi's HTTP listener on a public network for this path. Turning remote access off closes the link and stops advertising access. A stored server identity alone cannot serve a request.

## The alternative with your own hostname

`plugins/public-address/server.ts` contributes admitted HTTP hostnames and the first hostname as the preferred HTTPS host address. Chord checks the request Host against loopback and plugin-approved names. This is a host admission setting. DNS, a reverse proxy, TLS and network reachability are separate infrastructure. `--public-host` can admit a name for a server start. A hostname entry alone cannot start a tunnel or make the machine accessible.

## Where an invitation is registered

`src/things/invites.ts` and `invite-links.ts` handle a grant tied to a place or thing. Share by link defaults to Participant, one day and unlimited uses in this checkout. The issuer can specify other limits and a group. The secret is looked up by hash. Current invite records can also retain the secret so people with Share can display an open link again. This differs from the hash-only secret of a browser sign-in.

`inviteUrl` in `src/things/workspace-object.ts` chooses the best address. A direct invitation puts the secret after the fragment marker on the invite page. A relay invitation appends it to the join path because an intervening sign-in may discard a fragment. A joining principal may access only the invite prefix until admitted. The ordinary application route has no such grant. See [the redemption and access rules](10-access.md).

On macOS, `App/Info.plist` registers the bundle ID as a URL scheme. `DeepLink.swift` parses the form `<bundle-id>://open/<pi-id>/<route>`. The native host asks the default Pi's `pi-look-up` command which Pi this names. `plugins/radius/pi-relay.ts` checks the account listing, including shared Pis. A deep link selects a Pi the host can resolve. It does not mint a credential. The macOS README distinguishes the implemented handler from a planned browser offer to open it.

## Trace a product on port 5173

Suppose the agent started a development server on the machine selected for its conversation. The server process owns its files, HTTP handlers and live reload socket. The agent can ask code mode to call the port plugin. This illustration explicitly requests owner-only access.

```javascript
const result = await tools.pi__ports__forwards__open({
  port: 5173, name: "Dashboard review", public: false
})
return { id: result.forward, ownerUrl: result.url }
```

This is an example of the call, not an action taken on the reader's machine. A forward points at a whole port. It does not build the product, upload its sources, start the process or provide a static deployment.

```mermaid
flowchart LR
    Tool[Agent tool or Settings] --> Registry[ForwardCarriers]
    Registry --> Device[This device forwards table]
    Registry --> Remote[Radius machine forwards.json]
    Device --> Link[Host link watches rows]
    Browser[Visitor browser] --> Gateway[Radius forward origin]
    Gateway --> Link
    Link --> Check[Forward ID and access check]
    Check --> Local[localhost port 5173]
    Local --> App[Running web product]
```

**Resolve the machine.** `plugins/ports/agent-tools.ts` resolves the current conversation and checks the applicable tools. `machine-carrier.ts` gets the machine kind from trusted server data. `ForwardCarriers` is the registry. Radius contributes carriers for This device and Radius machines. A plain SSH machine can run commands through pi-env yet lack a forward carrier. A human opening a forward needs owner status and machine Use. An agent needs its own tool rights and machine Work.

**Register a forward.** On This device, `plugins/radius/device-carrier.ts` rejects Pi's own port and uses [device-forwards.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/radius/device-forwards.ts). The Radius plugin's `forwards` table holds the port, random ten-character forward ID, name, public flag and original opener. One row per port, at most 50. Reopening updates supplied fields in place. A new forward defaults to private. The tool uses replay-safe handling and memoizes the answer for a repeated invocation.

**Form the URL.** `forwardOf` substitutes the ID into the relay's private origin template. It only returns a `publicUrl` when public and a public template exists. The templates handle the DNS label structure. The Pi-side code does not create a DNS record for each product. The host link watches the current table and resolves an incoming forward ID against those rows. For a Radius machine, the machine's own pi-env agent instead persists `forwards.json` and can serve independently of this Pi. See `plugins/radius/machine-forwards.ts` and `packages/env/daemon/src/agent/forwards.rs`.

**Serve a request.** The transcript card opens the owner's URL in a new tab. An explicitly public forward also offers Copy public link. For This device, `remote-forward.ts` maps a valid channel to `localhost:5173`. HTTP and WebSocket traffic can both travel through it. The program sees a local Host and forwarded public host and protocol information. Loopback redirects are translated back to the forward origin. Its backend still runs on the chosen machine and the product's frontend runs in the visitor's browser. No QuickJS VM renders the product.

**Check access continuously.** Private forwards admit the owner. Anonymous requests require the public flag. The proxy checks owner request origins, with distinct rules for WebSockets, navigational reads and other methods. On this host link anonymous traffic is capped at 32 HTTP and eight WebSocket channels. The link follows changes to close existing visitor channels when a forward disappears or becomes private. Turning off the agent tool alone leaves existing forwards in place.

## Diagnosing the URL

| Observation | Check first |
| --- | --- |
| Shared link opens the wrong computer | Is the copied base localhost? Inspect Public address and Radius remote access |
| Roam loads but a session is unavailable | Resolve the target's placement, session archive state and recipient's role |
| Forward exists but the URL is null | Check relay connectivity and origin templates |
| Owner link opens for you but fails for a colleague | Distinguish a private product URL from a public one and from a Roam invitation |
| Product responds with a gateway error | Check whether the development process is still listening on that machine and port |
| Static HTML renders but buttons do nothing | Files deliberately disables scripts. Compare the [widget and product execution paths](08-views.md) |

The routing tests live under `plugins/radius/test/`. Read `relay-origins.test.ts`, `remote-link.test.ts`, `remote-forward.test.ts`, `remote-http.test.ts`, `remote-socket.test.ts` and `machine-forwards.test.ts` together. They cover the Pi side of the protocol and use local relay fixtures.
