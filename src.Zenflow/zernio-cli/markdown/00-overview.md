# Locate the command that owns a request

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

## Find the executable handler

See [version selection, authentication and all version 1 flags](21-dispatch.md). The legacy alias table alone does not determine which handler runs.

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Next · [Commands · account-groups:create to ads:delete](01-commands.md)
