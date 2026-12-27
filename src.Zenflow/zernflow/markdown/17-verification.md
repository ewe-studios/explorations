# Plan a test without contacting customers

These cases come from the local Vitest suite. Run npm test in the source checkout. The cases describe intended behavior. They do not certify an installation.

**Key insight** Pure adapter tests can verify a payload. Only a controlled end-to-end test can confirm that a platform accepts it.

```mermaid
flowchart TD
    N0_0["Fixture"] --> N0_1["Function under test"] --> N0_2["Assertion"]
```


```mermaid
flowchart TD
    N0_0["Controlled test account"] --> N0_1["Unique inbound event"] --> N0_2["Session and message"] --> N0_3["Remote history"]
```

## comment-processor.test.ts


```text
matches a contains keyword case-insensitively (default matchType)
matches exact only on full trimmed text
matches startsWith from the beginning only
returns the first matching trigger in array order (caller pre-sorts by priority)
respects postIds scoping
skips triggers without keywords and returns null when nothing matches
returns null for empty comment text
```


`zernflow/lib/comment-processor.test.ts:26`

```ts
  it("matches a contains keyword case-insensitively (default matchType)", () => {
    const t = trigger("t1", { keywords: [{ value: "Socrates" }] });
    expect(matchCommentTrigger([t], comment("love SOCRATES so much"))?.id).toBe("t1");
  });

  it("matches exact only on full trimmed text", () => {
    const t = trigger("t1", { keywords: [{ value: "price", matchType: "exact" }] });
    expect(matchCommentTrigger([t], comment("  PRICE "))?.id).toBe("t1");
    expect(matchCommentTrigger([t], comment("price please"))).toBeNull();
  });
```

## platform-adapter.test.ts


```text
degrades a carousel to numbered text instead of a generic template
keeps a link button's URL by rendering it as text
passes through up to three reply buttons
degrades to text when there are more options than Meta accepts
still gives Facebook the generic template carousel
```


`zernflow/lib/flow-engine/platform-adapter.test.ts:10`

```ts
  it("degrades a carousel to numbered text instead of a generic template", () => {
    const adapted = adaptMessage(
      {
        text: "Pick one",
        carousel: {
          elements: [
            { title: "Basic", subtitle: "10/mo", buttons: [{ title: "Buy", type: "url", url: "https://example.com/basic" }] },
            { title: "Pro", subtitle: "20/mo" },
          ],
        },
      },
```

## request-public-url.test.ts


```text
rejects non-http schemes
```


`zernflow/lib/flow-engine/request-public-url.test.ts:47`

```ts

  it("rejects non-http schemes", async () => {
    await expect(request("file:///etc/passwd")).rejects.toThrow(
      /unsupported protocol/
    );
  });
});
```

## flow-triggers.test.ts


```text
maps a comment_keyword node to a single row when the DM door is off
emits a second `keyword` row when the DM door is on
drops post scoping and the public reply from the DM row
does not emit a DM row without keywords, which would match every message
ignores the flag on trigger types that are not comment_keyword
skips non-trigger nodes and unknown trigger types
carries payload triggers and priority through unchanged
```


`zernflow/lib/flow-triggers.test.ts:21`

```ts
  it("maps a comment_keyword node to a single row when the DM door is off", () => {
    const rows = buildDesiredTriggers(
      [triggerNode({ triggerType: "comment_keyword", keywords: [{ value: "focus", matchType: "contains" }] })],
      FLOW_ID,
    );

    expect(rows).toHaveLength(1);
    expect(rows[0].type).toBe("comment_keyword");
  });

  it("emits a second `keyword` row when the DM door is on", () => {
```

## inbox-sync.test.ts


```text
imports missing conversations with contact + conversation rows
imports archived Zernio conversations as closed, not open
keeps only the most recent conversation per contact within a run
skips a webhook-owned row without counting it or bumping the contact's last_interaction_at
skips conversations already present locally (insert-only backfill)
reuses an existing contact via contact_channels instead of creating one
follows nextCursor while hasMore and stops when hasMore is false
hard-caps pagination at 4 pages per channel
skips items without an id or participantId
continues with the next channel when one channel's listing fails
```


`zernflow/lib/inbox-sync.test.ts:139`

```ts
  it("imports missing conversations with contact + conversation rows", async () => {
    const fake = makeFakeSupabase({});
    const z = fakeZernio([
      { data: [conv("c1"), conv("c2")], pagination: { hasMore: false } },
    ]);

    const res = await backfillInboxConversations({
      supabase: fake.client,
      zernio: z.client,
      workspaceId: "ws-1",
      channels: [channel],
```

## message-preview.test.ts


```text
returns short text unchanged
handles null and undefined
never leaves a lone surrogate at the cut, which PostgREST rejects
counts emoji as one character rather than two
```


`zernflow/lib/message-preview.test.ts:5`

```ts
  it("returns short text unchanged", () => {
    expect(messagePreview("hello")).toBe("hello");
  });

  it("handles null and undefined", () => {
    expect(messagePreview(null)).toBe("");
    expect(messagePreview(undefined)).toBe("");
  });

  it("never leaves a lone surrogate at the cut, which PostgREST rejects", () => {
    // 99 chars then an emoji, so a UTF-16 slice(0, 100) splits the pair.
```

## platforms.test.ts


```text
labels every supported platform
accepts supported platforms and rejects everything else
falls back to a capitalised name for unknown platforms
matches the channels platform check constraint
keeps ALL_MIGRATIONS.sql a faithful in-order copy of every migration
```


`zernflow/lib/platforms.test.ts:12`

```ts
  it("labels every supported platform", () => {
    for (const platform of PLATFORMS) {
      expect(PLATFORM_LABELS[platform]).toBeTruthy();
    }
  });

  it("accepts supported platforms and rejects everything else", () => {
    expect(isSupportedPlatform("whatsapp")).toBe(true);
    expect(isSupportedPlatform("instagram")).toBe(true);
    // Zernio connects these, ZernFlow has no inbox for them.
    expect(isSupportedPlatform("tiktok")).toBe(false);
```

## zernio-webhook.test.ts


```text
creates the webhook when none exists (AC1)
is idempotent — no-op when config already correct (AC2)
updates when the url is stale (AC3)
updates when the remote secret differs (drift after local rotation)
updates when a required event is missing (AC3)
strips whitespace from appUrl (newline in env var corrupted the registered URL, #10)
matches an existing webhook by name even if url has a trailing slash in appUrl
adopts a pre-existing webhook with a different name when the path matches (E2E finding)
matches by path when the url carries a query string but events are already set
creates a new webhook when several exist and none are ours
never hijacks a lone unrelated webhook (Zernio allows up to 10 per account)
returns a 64-char hex string
returns a different value each call
returns the existing secret without writing (AC5)
generates, persists and returns a new secret when missing (AC1, AC5)
accepts a valid HMAC-SHA256 signature
rejects an invalid signature
rejects a missing signature
rejects when the body was tampered with
prefers the workspace secret over the channel secret
falls back to the legacy channel secret when workspace has none
returns null when neither secret is set
```


`zernflow/lib/zernio-webhook.test.ts:70`

```ts
  it("creates the webhook when none exists (AC1)", async () => {
    const z = fakeZernio([]);
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    const res = await ensureWebhookRegistered(z.client as any, { ...opts, events: [...opts.events] });

    expect(res.action).toBe("created");
    expect(z.create).toHaveBeenCalledTimes(1);
    expect(z.create).toHaveBeenCalledWith({
      body: {
        name: WEBHOOK_NAME,
        url: EXPECTED_URL,
```

## Reproduce the editor and session findings offline

From src.Zenflow run `node check-flows.mjs` with Node 26 and the trusted local checkout. An optional argument selects another zernflow directory. The script runs TypeScript from that directory after removing imports and types. It reads the palette, condition identifiers and templates, constructs small graphs and runs the actual simulator and engine functions. The database substitute records write requests. The fake client captures message requests.

The assertions preserve the [observed failures](10-editor.md) alongside working examples. They also confirm that when a new trigger selects B while A waits, the resumed step records B and completion records A. See [session attribution](05-sessions.md).

A passing run reproduces the reviewed revision. After a fix, inspect changed assertions before updating the expected results. The checks omit browser interactions, database permissions, persisted rows and remote delivery.

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Read the database in migration order](16-storage.md)
