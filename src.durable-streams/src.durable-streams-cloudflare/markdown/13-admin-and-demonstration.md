# Administration and demonstration

Two TanStack Start applications administer streams and sessions. They query Analytics Engine and call privileged service interfaces. The drawing demonstration uses one public JavaScript Object Notation stream per room. Some subscription administration interfaces still use the older two-Worker architecture.

## Shared application structure

`admin-core` and `admin-subscription` use React 19, TanStack Router, TanStack Start, TanStack React Query, React Aria Components, and Recharts. Each has a generated route tree, handwritten file routes, reusable user-interface components, server functions, and browser hooks.

| Area | `admin-core` | `admin-subscription` |
|---|---|---|
| Main records | Projects and streams | Projects, sessions, and source subscriptions |
| Metrics | Stream activity, throughput, hot streams, and timeseries | Fan-out, sessions, errors, and subscription metrics |
| Inspection | Stream metadata and test actions | Session metadata and subscriber lists |
| Project settings | Privacy, origins, and signing keys | Project creation and stream tokens |
| Live test actions | Stream creation and append | Publish, subscribe, and unsubscribe |

Server functions live in `src/lib/analytics.ts`. Query hooks live in `src/lib/queries.ts`. Most dashboard queries refresh every five seconds. Project lists do not poll. Stream tokens use a four-minute stale and refresh interval.

```ts
// packages/admin-core/src/lib/queries.ts:91-101
const FOUR_MINUTES = 4 * 60 * 1000;

export function useStreamToken(projectId: string | undefined) {
  return useQuery({
    queryKey: ["streamToken", projectId],
    queryFn: () => mintStreamToken({ data: { projectId: projectId! } }),
    enabled: !!projectId,
    staleTime: FOUR_MINUTES,
    refetchInterval: FOUR_MINUTES,
  });
}
```

## Analytics and privileged calls

Both applications read `CF_ACCOUNT_ID` and `CF_API_TOKEN` for Analytics Engine Structured Query Language requests. The endpoint is `/client/v4/accounts/{accountId}/analytics_engine/sql`. Missing credentials throw an explicit error. The Cloudflare API token must have only the required analytics access.

Privileged stream and project functions use a `CORE` service binding. Examples include project creation, stream inspection, privacy updates, signing-key rotation, session creation, publishing, and token minting. A missing binding produces a clear error in several functions. `CORE_URL` can identify the public stream endpoint. Account credentials can also help resolve it.

The administration token helper signs HMAC with SHA-256 tokens through `jose`. Token claims and expiration come from the calling server function. Browser code receives a scoped project token rather than the registry signing secret.

```ts
// packages/admin-core/src/lib/jwt.ts:3-13
export async function mintJwt(
  claims: Record<string, unknown>,
  signingSecret: string,
): Promise<string> {
  const secret = new TextEncoder().encode(signingSecret);
  const jwt = await new SignJWT(claims)
    .setProtectedHeader({ alg: "HS256", typ: "JWT" })
    .sign(secret);

  return jwt;
}
```

## Cloudflare Access boundary

`admin-core/src/server.ts` adds optional Cloudflare Access verification before TanStack Start handling. When `CF_ACCESS_TEAM_DOMAIN` is set, every request needs `cf-access-jwt-assertion`. Missing assertions return 401. Invalid assertions return 403.

```ts
// packages/admin-core/src/server.ts:34-49
export default {
  async fetch(request: Request) {
    const teamDomain = (env as Record<string, unknown>).CF_ACCESS_TEAM_DOMAIN as string | undefined;

    if (teamDomain) {
      const jwt = request.headers.get("cf-access-jwt-assertion");
      if (!jwt) return new Response("Unauthorized", { status: 401 });

      const certsUrl = `https://${teamDomain}.cloudflareaccess.com/cdn-cgi/access/certs`;
      const valid = await verifyAccessJwt(jwt, certsUrl);
      if (!valid) return new Response("Forbidden", { status: 403 });
    }

    return handler.fetch(request);
  },
};
```

Verification uses a remote JSON Web Key Set and only `RS256`. Key-set objects are cached by certificate address in a module map. If the team domain is absent, the application does not perform this check. The repository README warns that the dashboard is public without Cloudflare Access.

Apply the same deployment protection to both administration applications. Do not infer that one package's guard protects the other.

## Core administration flows

The core dashboard groups routes under `projects`. Index pages show projects and metrics. Project pages show streams, settings, and individual stream details. A separate stream application route supports test operations.

`getStats`, `getStreams`, `getHotStreams`, and `getTimeseries` read Analytics Engine. `inspectStream`, `sendTestAction`, `getProjectStreams`, `getStreamTimeseries`, `getProjectConfig`, `updateProjectPrivacy`, `addCorsOrigin`, `removeCorsOrigin`, `generateSigningKey`, `revokeSigningKey`, and `mintStreamToken` cover the privileged surface.

The reusable component directory contains buttons, cards, checkboxes, dialogs, fields, links, modals, switches, tables, text fields, text, and text areas. These components provide presentation only. Server functions own authority.

## Subscription administration and architectural drift

The subscription application has session routes for listing, creating, inspecting, subscribing, unsubscribing, publishing, and token creation. Its browser routes mirror those actions. It also has a recent-session helper.

The subscribe route illustrates the older service split.

```ts
// packages/admin-subscription/src/routes/api/projects.$projectId.sessions.$sessionId.subscribe.ts:20-37
const core = (env as Record<string, unknown>).CORE as CoreService;
const subscription = (env as Record<string, unknown>).SUBSCRIPTION as SubscriptionService;

// Ensure the source stream exists on core (PUT is idempotent)
const doKey = `${projectId}/${streamId}`;
const putResult = await core.putStream(doKey, {
  contentType: "application/json",
});
if (!putResult.ok) {
  return new Response(
    JSON.stringify({
      error: `Failed to ensure stream exists (${putResult.status})`,
    }),
    { status: 500, headers: { "Content-Type": "application/json" } },
  );
}

const result = await subscription.adminSubscribe(projectId, streamId, sessionId);
```

The current server combines stream and estuary handling in one package. It names sessions `estuaries` and exports `StreamSubscribersDO` and `EstuaryDO`. The administration code expects `CORE` and `SUBSCRIPTION` service interfaces. A deployment must adapt these interfaces or the application. The older command-line templates use the same split, which explains the drift but does not remove it.

| Older name | Current name |
|---|---|
| `core` package and `CORE` service | `server` package and its route interface |
| `subscription` package and `SUBSCRIPTION` service | Subscription routes in the same `server` package |
| `SessionDO` | `EstuaryDO` |
| `SubscriptionDO` | `StreamSubscribersDO` |
| Session | Estuary |

The subscription administration application does not work unmodified against the current server without those adapters.

```mermaid
flowchart TD
    UI[Subscription administration browser] --> SF[TanStack server functions]
    SF --> A[Analytics Engine API]
    SF --> C[CORE service interface]
    SF --> S[SUBSCRIPTION service interface]
    C --> X[Older core architecture]
    S --> Y[Older session architecture]
    X -.Needs adaptation.-> N[Current combined server]
    Y -.Needs adaptation.-> N
```

## Drawing message model

`demo-draw` uses one stream path per project and room. Every message is JavaScript Object Notation. A stroke contains `type`, `userId`, points, color, and width. Each point is `[x, y, pressure]`. A clear message contains only `type` and `userId`.

```ts
// packages/demo-draw/src/lib/stream.ts:3-16
export type StrokeMessage = {
  type: "stroke";
  userId: string;
  points: [number, number, number][]; // [x, y, pressure]
  color: string;
  width: number;
};

export type ClearMessage = {
  type: "clear";
  userId: string;
};

export type DrawMessage = StrokeMessage | ClearMessage;
```

The write handle includes `public: "true"`. The first append can create a publicly readable room stream. Writes use a room token minted during configuration loading. Reads do not need a token because the stream is public. `warnOnHttp` is false in both handles.

## Drawing flow

Pointer movement updates an active canvas on every event. Pointer release constructs one stroke message, commits it locally, and appends it. Clear empties both local canvases and appends one clear message.

The room subscription starts at offset `-1` with `live: "sse"` and JavaScript Object Notation mode. It tries a second time after one second if the initial stream read fails. If the second attempt fails, initialization returns without a later retry timer.

```ts
// packages/demo-draw/src/routes/room.$roomId.tsx:74-79
unsub = res.subscribeJson<DrawMessage>((batch) => {
  for (const msg of batch.items) {
    if (msg.userId === userId) continue;
    renderRemoteRef.current?.(msg);
  }
});
```

Messages from the same generated user identifier are ignored because the local action already rendered them. Remote strokes append to the stroke list and draw on the committed canvas. A remote clear empties that list and canvas. Resize redraws all stored strokes at the new dimensions.

```mermaid
sequenceDiagram
    participant A as Local pointer
    participant D as Drawing state
    participant S as Room durable stream
    participant B as Remote browser
    A->>D: Pointer release with points
    D->>D: Render committed stroke
    D->>S: Append stroke message
    S->>B: Server-Sent Events batch
    B->>B: Skip own userId or render remote stroke
    A->>S: Append clear message
    S->>B: Clear remote canvas and history
```

The stream is the collaboration history. Replaying from the beginning reconstructs strokes and clear operations. There is no separate room database in this package. Public rooms also have no per-user drawing permission beyond possession of the write token.

**Aha:** Local and remote rendering share one message reducer, but local echoes are skipped. A pointer release updates local state immediately and lets the durable stream carry the same event to other users. This keeps the interface responsive without rendering every stroke twice.

## Related documents and next step

Read [Client, command line, and proxy](12-client-command-line-and-proxy.md) for the older service templates. [Realtime and hibernation](06-realtime-and-hibernation.md) explains the drawing subscription. Continue to [Testing, load, and operations](14-testing-load-and-operations.md) for proof and measurement tools.

## Next document

Continue to [Testing, load, and operations](14-testing-load-and-operations.md).
