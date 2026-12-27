---
location: /Volumes/MacSSD/GitSources/src.Zernio/zernio-cli
repository: git@github.com:zernio-dev/zernio-cli.git
explored_at: 2026-12-26T15:56:32+00:00
revision: e1e55c644548fd5092ee30c6e0db54d1815119dd
language: TypeScript
---

# zernio-cli · Locate the command that owns a request

The command-line interface (CLI) registers generated version 2 operations alongside authentication, media upload and older commands. It builds a Node client from local configuration.

```mermaid
flowchart TD
    N0_0["Arguments"] --> N0_1["Command registration"] --> N0_2["Client factory"] --> N0_3["Node client"]
```

## Trace the boundary

Start with the command registration order. Generated operations expose the newer surface. The version 1 group and aliases come later. The alias registrar receives the newer command names. Check the resolved operation before comparing a terminal result with a flow send.

`zernio-cli/src/index.ts:1`

```ts
import yargs, { type Argv } from 'yargs';
import { hideBin } from 'yargs/helpers';
import { registerAuthCommands } from './commands/auth.js';
import { registerMediaUploadFileCommand } from './commands/media-upload-file.js';
import { registerOperationCommands, v2CommandNames } from './commands/register-operations.js';
import { registerLegacyAliases, registerV1Group } from './v1/register.js';

type StreamWithHandle = { _handle?: { setBlocking?: (blocking: boolean) => void } };
```


`zernio-cli/src/index.ts:31`

```ts
cli = registerAuthCommands(cli);
cli = registerOperationCommands(cli);
cli = registerMediaUploadFileCommand(cli);
cli = registerV1Group(cli);
cli = registerLegacyAliases(cli, v2CommandNames);

cli.parse();
```


```mermaid
flowchart TD
    N0_0["Configuration"] --> N0_1["Key and separate base addresses"] --> N0_2["Client"]
    N1_0["Operation record"] --> N1_1["Route and parameters"] --> N1_2["Registered command"]
```

## What to check

**Key insight** The two base addresses can select different targets. The command definitions carry their own specification version. A successful command can exercise a different generation from ZernFlow. Use the command reference here to check route and flags together.

`zernio-cli/src/client.ts:4`

```ts
export const USER_AGENT = `zernio-cli/${__CLI_VERSION__} zernio-node/${__SDK_VERSION__}`;

export function createClient(): Zernio {
  const apiKey = requireApiKey();
  const { baseUrl, v2BaseUrl } = getConfig();
  return new Zernio({
    apiKey,
    baseURL: baseUrl || undefined,
    defaultHeaders: { 'User-Agent': USER_AGENT },
    v2: v2BaseUrl ? { baseURL: v2BaseUrl } : undefined,
  });
}
```


`zernio-cli/src/commands/operations.gen.ts:1`

```ts
import type { OperationSpec } from './operation-spec.js';

export const V2_SPEC_VERSION = "2.20261207.113158";

export const operations: OperationSpec[] = [
```


## Reading order

- [Locate the command that owns a request](markdown/00-overview.md)
- [Commands · account-groups:create to ads:delete](markdown/01-commands.md)
- [Commands · ads:delete-account-video to ads:update](markdown/02-commands.md)
- [Commands · ads:update-audience to blogs:get-article](markdown/03-commands.md)
- [Commands · blogs:list to business-agent:list-websites](markdown/04-commands.md)
- [Commands · business-agent:test-message to commerce:edit-store-order](markdown/05-commands.md)
- [Commands · commerce:get-collection to connections:list-organization-users](markdown/06-commands.md)
- [Commands · connections:list-organizations to creators:list-campaign-submissions](markdown/07-commands.md)
- [Commands · creators:list-campaigns to email:update-signature](markdown/08-commands.md)
- [Commands · email:update-thread to metrics:get-tracking](markdown/09-commands.md)
- [Commands · metrics:query-google-ads to queues:delete-queue](markdown/10-commands.md)
- [Commands · queues:delete-queues to tracking:get-tag-diagnostics](markdown/11-commands.md)
- [Commands · tracking:get-tag-install to whatsapp:get-group](markdown/12-commands.md)
- [Commands · whatsapp:get-library-template to x:unfollow-user](markdown/13-commands.md)
- [Compare older commands with current operations](markdown/20-legacy.md)

- [Resolve command versions, flags and credentials](markdown/21-dispatch.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`e1e55c644548fd5092ee30c6e0db54d1815119dd` · TypeScript · MIT License

The source contains 47 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-cli`.
