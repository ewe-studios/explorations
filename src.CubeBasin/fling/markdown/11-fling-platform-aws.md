# @fling/platform-aws

Fling on AWS: the Lambda entry point and the DynamoDB, S3, CloudFront KeyValueStore and SSM adapters. `build` bundles the API core with them into dist/lambda.zip.

Source `fling/platforms/aws/package.json:1`. This page covers `platforms/aws` at `22f3b9d0bb80`.

## Where the code lives

`platforms/aws/src/servers/index.ts`, `platforms/aws/vitest.config.ts`, `platforms/aws/src/deps.ts`, `platforms/aws/src/live.ts`, `platforms/aws/src/lambda.ts`, `platforms/aws/src/secrets.ts`.

Selected declarations and module names in source order include `awsServersSettings`, `awsSiteServers`, `buildAwsDeps`, `Connections`, `managementEndpoint`, `apiGatewayConnections`, `ApiGatewayLiveHub`, `LiveEvent`, `isLiveEvent`, `handleLiveEvent`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["platforms/aws"] --> N2["package.json"] --> N3["@fling/platform-aws"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/api`, `@fling/platform-s3`, `@fling/shared`.

Declared dependencies include `@aws-crypto/sha256-js`, `@aws-sdk/client-apigatewaymanagementapi`, `@aws-sdk/client-cloudfront-keyvaluestore`, `@aws-sdk/client-cloudwatch-logs`, `@aws-sdk/client-dynamodb`, `@aws-sdk/client-lambda-web`, `@aws-sdk/client-s3`, `@aws-sdk/client-sesv2`, `@aws-sdk/client-ssm`, `@aws-sdk/lib-dynamodb`, `@aws-sdk/s3-request-presigner`, `@aws-sdk/signature-v4a`, `@fling/api`, `@fling/platform-s3`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/platform-aws"] --> N1["@aws-crypto/sha256-js"]
```

## Read the implementation

Source `fling/platforms/aws/src/servers/index.ts:14`

```ts
import type { Blobs } from '@fling/api/blobs'
import type { Config } from '@fling/api/config'
import { ENTRY_FILE } from './entry-contract.ts'
import { CloudWatchLogEvents, CloudWatchServerLogs } from './server-logs.ts'
```

Source `fling/platforms/aws/vitest.config.ts:1`

```ts
import { defineConfig } from 'vitest/config'
import { sharedTest } from '../../vitest.shared.ts'

export default defineConfig({ test: sharedTest })
```

Source `fling/platforms/aws/src/deps.ts:10`

```ts
import type { Config } from '@fling/api/config'
import { buildDeps } from '@fling/api/deps'
import { TableDocLog } from '@fling/api/doc-log/table'
import { Records } from '@fling/api/store/records'
```

## Verification

Start with `platforms/aws/infra/tests/mail.tftest.hcl`, `platforms/aws/infra/tests/paths.tftest.hcl`, `platforms/aws/infra/tests/servers.tftest.hcl`, `platforms/aws/tests/conformance.test.ts`.

Declared script names include `build`, `typecheck`, `test`, `migrate:rehearse`.

**Integration check.** Resolve `@aws-crypto/sha256-js` in the environment that builds `@fling/platform-aws`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](12-fling-platform-azure.md)
