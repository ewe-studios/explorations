# Version 1 · Conversion Audit

The Conversion Audit group contains 6 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Conversion Audit operation"]
```


```mermaid
flowchart TD
    N0_0["auditConversionTracking"] --> N0_1["Success 200"]
    N1_0["Other responses for auditConversionTracking"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## auditConversionTracking

```text
GET /v1/conversion-audit
Security  anonymous or bearerAuth
Audit a site's ad conversion tracking
Scan any public URL for ad-platform conversion tracking, score its conversion tracking setup, and get a fix prompt to hand to a coding agent.
Source  zernio-python/openapi.yaml:146442
query url  string minLength=3 maxLength=2048
query public?  boolean
200  application/json ConversionAuditAnswer  The scored audit and its fix prompt
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## getLatestConversionAudit

```text
GET /v1/conversion-audit/latest
Security  anonymous or bearerAuth
Get a host's latest stored conversion audit
Read the latest stored Conversion Tracking Report for a host without running a new scan. Each homepage scan on is-bleeding.com that could read the site's pixels replaces that host's stored report. Scans made with `auditConversionTracking` are stored the same way.
Source  zernio-python/openapi.yaml:146512
query host  string maxLength=2048
200  application/json allOf(ConversionAuditAnswer, {host: string})  The stored report, its fix prompt and its public page
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## getMetaConversionAudit

```text
GET /v1/conversion-audit/meta-audit
Security  bearerAuth
Audit a connected Meta pixel from inside Events Manager
The connected follow-up to the Conversion Tracking Report. A page scan only sees the browser; this reads what Meta itself recorded for the ad account's pixel (dataset) with the connection's own token, over the last 7 days.
Source  zernio-python/openapi.yaml:146561
query accountId  string
query adAccountId?  string
query pixelId?  string
200  application/json MetaDatasetAudit  The pixel's events, findings and what Meta did not expose
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The ad account is not selected on the connection, or the key cannot use ads.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The connection is not a Meta connection
502    Meta refused to list the ad account's pixels
```

## listConversionAuditMonitors

```text
GET /v1/conversion-audit/monitors
Security  bearerAuth
List watched domains
The domains you watch with the Conversion Tracking Report, each with its last score and the score of each daily check.
Source  zernio-python/openapi.yaml:146653
200  application/json {monitors: array of ConversionAuditMonitor}  Your watched domains, sorted by host
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createConversionAuditMonitor

```text
POST /v1/conversion-audit/monitors
Security  bearerAuth
Watch a domain
Watch a domain's conversion tracking. Zernio rescans its homepage once a day and emails the account's address when tracking breaks, with what changed and the fix prompt for a coding agent. A break is:
Source  zernio-python/openapi.yaml:146683
body  application/json {url: string maxLength=2048}
200  application/json ConversionAuditMonitorAnswer  You already watch this domain
201  application/json ConversionAuditMonitorAnswer  The domain is now watched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The account already watches 25 domains, or the key's resource group is disabled.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteConversionAuditMonitor

```text
DELETE /v1/conversion-audit/monitors/{monitorId}
Security  bearerAuth
Stop watching a domain
Stops the daily checks and alert emails for this domain. The host's public report stays.
Source  zernio-python/openapi.yaml:146747
path monitorId  string
200  application/json {deleted: boolean}  The domain is no longer watched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Content Retention](33-content-retention.md)

Next · [Version 1 · Conversions](35-conversions.md)
