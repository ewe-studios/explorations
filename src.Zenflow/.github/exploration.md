---
location: /Volumes/MacSSD/GitSources/src.Zernio/.github
repository: git@github.com:zernio-dev/.github.git
explored_at: 2026-12-26T15:56:32+00:00
revision: ff646c863395c005053e755359f101d479df831f
language: Markdown
---

# .github · Read the organization entry point

This hidden repository supplies the public organization profile. Its two tracked files provide the text and banner. It states which part of the service remains closed.

```mermaid
flowchart TD
    N0_0["Organization page"] --> N0_1["Profile text"] --> N0_2["Documentation and client links"]
```

## Trace the boundary

The example imports the Node client, constructs an instance and sends content to a platform account. An account identifies the publisher. A conversation is unnecessary for this public post. Follow the Node implementation to see how the key reaches the request.

`.github/profile/README.md:7`

```md
### Marketing infrastructure for agents.

Posting, DMs and comments inbox, ads, analytics, SMS/WhatsApp/calls and conversions, through one API and MCP.<br>
**11 social platforms**, **7 messaging channels** and **12 ad networks** behind one key.<br>
The API is closed. Everything we build on top of it is open, and it is all here.
```


`.github/profile/README.md:13`

```md
[Docs](https://docs.zernio.com/?ref=github-org-readme) •
[OpenAPI spec](https://zernio.com/openapi.yaml) •
[MCP server](https://docs.zernio.com/mcp?ref=github-org-readme) •
[Get an API key](https://zernio.com/signup?ref=github-org-readme) •
[Status](https://status.zernio.com)
```


```mermaid
flowchart TD
    N0_0["Example post"] --> N0_1["Account target"] --> N0_2["Hosted posting service"]
    N1_0["ZernFlow reply"] --> N1_1["Conversation target"] --> N1_2["Hosted inbox service"]
```

## What to check

**Key insight** The profile is useful evidence of scope. Use the route definitions and clients for exact operation names. The example cannot reveal the hosted queue, provider retries or token storage.

`.github/profile/README.md:26`

```md
import Zernio from '@zernio/node';

const zernio = new Zernio(); // reads ZERNIO_API_KEY

const { data: post } = await zernio.posts.createPost({
  body: {
    content: 'Hello world from Zernio!',
    platforms: [
      { platform: 'twitter', accountId: 'acc_xxx' },
      { platform: 'linkedin', accountId: 'acc_yyy' },
      { platform: 'instagram', accountId: 'acc_zzz' },
```


## Reading order

- [Read the organization entry point](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`ff646c863395c005053e755359f101d479df831f` · Markdown · No root license file located

The source contains 2 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/.github`.
