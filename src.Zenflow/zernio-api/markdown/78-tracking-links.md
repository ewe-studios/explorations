# Version 1 · Tracking links

The Tracking links group contains 7 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Tracking links operation"]
```


```mermaid
flowchart TD
    N0_0["listTrackingLinks"] --> N0_1["Success 200"]
    N1_0["Other responses for listTrackingLinks"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listTrackingLinks

```text
GET /v1/tracking-links
Security  bearerAuth
List tracking links
The tracking links of your workspace in creation order. Pass `profileId` or `siteId` to list one profile's or one site's links.
Source  zernio-python/openapi.yaml:134725
query profileId?  string
query siteId?  string
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
200  application/json {links?: array of TrackingLink, pagination?: {nextCursor?: ['string', 'null']}}  One page of links.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createTrackingLink

```text
POST /v1/tracking-links
Security  bearerAuth
Create a tracking link
Creates a short link on a tracking site. Each click goes to one of `destinations`, picked by weight, so the link also split-tests landing pages. Put `url` in your ads and give `postbackUrl` to the network that reports conversions server to server.
Source  zernio-python/openapi.yaml:134769
header Idempotency-Key  string maxLength=255
body  application/json {siteId: string, name: string minLength=1 maxLength=200, destinations: array of TrackingLinkDestination minItems=1 maxItems=10, campaign?: TrackingLinkCampaign}
201  application/json {link?: TrackingLink}  Link created.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTrackingLink

```text
GET /v1/tracking-links/{linkId}
Security  bearerAuth
Get a tracking link
One link, with its URL and postback URL.
Source  zernio-python/openapi.yaml:134829
path linkId  string
200  application/json {link?: TrackingLink}  The link.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No link with this id in your workspace (code `tracking_link_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateTrackingLink

```text
PATCH /v1/tracking-links/{linkId}
Security  bearerAuth
Update a tracking link
Changes the link's name, destinations, campaign hints or status. Send at least one field. `status: paused` turns the link off until it is set back to `active`. `campaign: null` removes the hints. The code and URL never change.
Source  zernio-python/openapi.yaml:134857
path linkId  string
body  application/json {name?: string minLength=1 maxLength=200, destinations?: array of TrackingLinkDestination minItems=1 maxItems=10, campaign?: oneOf(TrackingLinkCampaign, null), status?: string enum=["active", "paused"]}
200  application/json {link?: TrackingLink}  The updated link.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteTrackingLink

```text
DELETE /v1/tracking-links/{linkId}
Security  bearerAuth
Delete a tracking link
The link and its postback URL stop working at once. Conversions already stored are kept.
Source  zernio-python/openapi.yaml:134904
path linkId  string
204    Link deleted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## rotateTrackingLinkPostbackToken

```text
POST /v1/tracking-links/{linkId}/rotate-postback-token
Security  bearerAuth
Rotate a tracking link's postback URL
Issues a new `postbackUrl`. The old one stops working at once, so update it at the network right after.
Source  zernio-python/openapi.yaml:134923
path linkId  string
header Idempotency-Key  string maxLength=255
200  application/json {link?: TrackingLink}  The link with its new postback URL.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTrackingLinkStats

```text
GET /v1/tracking-links/{linkId}/stats
Security  bearerAuth
Get a tracking link's results
Clicks, conversions and revenue of one link over a range of days (UTC), and its clicks per destination, the result of a split test. Clicks leave out bots.
Source  zernio-python/openapi.yaml:134958
path linkId  string
query fromDate  string format="date"
query toDate  string format="date"
200  application/json TrackingLinkStats  The link's results.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Tracking Tags](77-tracking-tags.md)

Next · [Version 1 · Treasury](79-treasury.md)
