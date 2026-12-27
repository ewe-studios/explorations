# @mailflare/plugin-sdk

Defines plugin, database driver and user interface extension contracts.

Source `mailflare/src/plugins/sdk/package.json:1`. This page covers `src/plugins/sdk` at `6bd59fee3157`.

## Where the code lives

`src/plugins/sdk/index.ts`, `src/plugins/sdk/host/lib/i18n/server.ts`, `src/plugins/sdk/host/lib/push/server.ts`, `src/plugins/sdk/ui.ts`, `src/plugins/sdk/aws.ts`, `src/plugins/sdk/mail.ts`.

Selected declarations and module names in source order include `definePlugin`, `defineDatabaseDriver`, `definePluginUi`, `translate`, `defineMailConnector`, `encodeHeaderText`, `encodeAddress`, `envelopeAddress`, `buildMime`, `defineVideoProvider`.


```mermaid
flowchart TD
    N0["mailflare source tree"] --> N1["src/plugins/sdk"] --> N2["package.json"] --> N3["@mailflare/plugin-sdk"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["@mailflare/plugin-sdk"] --> N1["Selected code"] --> N2["index.ts"]
```

## Source coverage

This directory contains 313 tracked paths outside nested package directories. The index found declarations in 13. The following files have the most matches. Counts include fields and test helpers.

- `src/plugins/sdk/types.d.ts` · 177 matches
- `src/plugins/sdk/mail-types.d.ts` · 63 matches
- `src/plugins/sdk/video-types.d.ts` · 22 matches
- `src/plugins/sdk/ui-types.d.ts` · 22 matches

## Read the implementation

Source `mailflare/src/plugins/sdk/index.ts:2`

```ts
import type { DatabaseDriverConnector, PluginDefinition } from "./types";

export type * from "./types";
export { isMissingTableError, isUniqueConstraintError } from "../../lib/database-errors";
```

Source `mailflare/src/plugins/sdk/ui.ts:2`

```ts
import type { PluginUi } from "./ui-types";

export type { ConversationNotesControls, PluginSlotName, PluginSlotProps, PluginUi } from "./ui-types";
export * from "../../design-system";
```

Source `mailflare/src/plugins/sdk/aws.ts:2`

```ts
export { AwsError, awsJson, awsQuery, awsRequest } from "../../lib/aws/client";
export { presignS3Url, sha256Hex, signAwsRequest } from "../../lib/aws/sigv4";
export { xmlBlocks, xmlTag, xmlTags } from "../../lib/aws/xml";
export type * from "../../lib/aws/aws-types";
```

## Verification

**Scope check.** Use `src/plugins/sdk/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[mailflare](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
