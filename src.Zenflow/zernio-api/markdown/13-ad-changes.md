# Version 1 · Ad Changes

The Ad Changes group contains 6 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Changes operation"]
```


```mermaid
flowchart TD
    N0_0["listAdChanges"] --> N0_1["Success 200"]
    N1_0["Other responses for listAdChanges"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listAdChanges

```text
GET /v1/ads/changes
Security  bearerAuth
List staged ad changes
Lists the ad changes waiting to be confirmed or discarded, newest first. With `status=failed` it lists the changes a confirm could not apply, each with its error, until they are deleted (7 days, 30 for a failed create). A confirmed change is not listed; read it by id.
Source  zernio-python/openapi.yaml:106657
query status?  string enum=["staged", "failed"] default="staged"
query accountId?  string
query platform?  string
query type?  string enum=["campaign_status", "ad_set_status", "ad_status", "campaign_update", "ad_set_update", "ad_update", "campaign_targeting", "ad_create", "campaign_create", "ad_set_create", "operation"]
query createdBy?  string
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
200  application/json {changes: array of StagedAdChangeSummary, nextCursor: ['string', 'null']}  One page of staged changes
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). On a legacy plan, switch to usage-based billing; included by default on usage-based plans.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdChange

```text
GET /v1/ads/changes/{changeId}
Security  bearerAuth
Get a staged ad change
Returns one ad change with its before/after diff. A change is created by sending a supported ad write with `stage: true`.
Source  zernio-python/openapi.yaml:106748
path changeId  string
200  application/json {change: StagedAdChange}  The change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAdChange

```text
PATCH /v1/ads/changes/{changeId}
Security  bearerAuth
Edit or refresh a staged ad change
Replaces the request body of a staged change, or reads its object again when no body is sent. The change keeps its id. Nothing is written to the ad network.
Source  zernio-python/openapi.yaml:106795
path changeId  string
body?  application/json object
200  application/json {change: StagedAdChange}  The change as it is now
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    One of these:
422    Code `ads_connection_required`. The live read of an X change needs its OAuth 1.0a credentials. Nothing is stored. Reconnect X Ads and send the request again.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## discardAdChange

```text
DELETE /v1/ads/changes/{changeId}
Security  bearerAuth
Discard a staged ad change
Deletes a change that is still staged. Nothing was written to the ad network, so there is nothing to undo.
Source  zernio-python/openapi.yaml:106878
path changeId  string
204    Change discarded
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The change is no longer staged: `change_not_staged` when it was confirmed or has failed, `change_outcome_unknown` while a confirm is running.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## restageAdChange

```text
POST /v1/ads/changes/{changeId}/restage
Security  bearerAuth
Stage a failed ad change again
Makes a new staged change from a change that failed at confirm. Nothing is written to the ad network.
Source  zernio-python/openapi.yaml:106920
path changeId  string
body?  application/json {acknowledge?: boolean}
201  application/json {change: StagedAdChange}  The new staged change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`. With `param: "acknowledge"` the change may have made objects on the ad network: `details.leftBehind` lists them and `details.outcomeUnknown` says when nothing is known; send `acknowledge: true`. Without it: the change did not fail, was already staged again, or its kept uploads are gone.
422    Code `ads_connection_required`. The live read of an X change needs its OAuth 1.0a credentials. Nothing is stored. Reconnect X Ads and send the request again.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## confirmAdChange

```text
POST /v1/ads/changes/{changeId}/confirm
Security  bearerAuth
Confirm a staged ad change
Applies a staged change and returns what the direct write returns: the response body of the route the change was staged on.
Source  zernio-python/openapi.yaml:107005
path changeId  string
200  application/json object  The change was applied. The body is the response of the staged write, for example the body of PUT /v1/ads/campaigns/{campaignId}/status.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The refusals of the staged write: `ads_addon_required`, `ads_allowance_exceeded` or `ad_account_not_selected`. None of them writes anything, and the change stays `staged`.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429    Code `rate_limited`. A refusal by Zernio's own limit (`details.reason` on Meta, `details.budgetScope` on Google) before any write was sent leaves the change `staged`. Any other `429`, including one from the ad network, ends the change as `failed`.
409    The change was not applied. The code says why:
422    Code `ads_connection_required`: the X Ads connection of the change has no OAuth 1.0a credentials. On a staged campaign, ad set or ad edit nothing is written and the change stays `staged`: reconnect X Ads, then confirm again. A write staged as its request (type `operation`) ends as `failed`.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Campaigns](12-ad-campaigns.md)

Next · [Version 1 · Ad Creatives](14-ad-creatives.md)
