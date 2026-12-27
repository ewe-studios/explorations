# Version 1 · Creator Portal

The Creator Portal group contains 14 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Creator Portal operation"]
```


```mermaid
flowchart TD
    N0_0["recoverCreatorPortalLinks"] --> N0_1["Success 202"]
    N1_0["Other responses for recoverCreatorPortalLinks"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## recoverCreatorPortalLinks

```text
POST /public/creator-campaigns/recover-link
Security  no scheme declared
Email a creator their campaign links
For a creator who lost their link. Emails every personal participant link held by `email` in one message, optionally only the one for `campaignId`.
Source  zernio-python/openapi.yaml:47826
body  application/json {email: string maxLength=320 format="email", campaignId?: string}
202  application/json {status: string enum=["accepted"], message: string}  Accepted. If the address has links, they are on their way.
400    The email is missing or not a valid address.
429  CreatorPortalRateLimited  Too many attempts from this link or IP address (`rate_limited`). Wait a few minutes and try again.
```

## getCreatorPortal

```text
GET /public/creator-campaigns/{token}
Security  no scheme declared
Read a creator invite or participant page
What a creator sees behind a campaign link, with no API key. Never cached.
Source  zernio-python/openapi.yaml:47869
path token  string
200  application/json oneOf(CreatorPortalInvite, CreatorPortalParticipant)  The invite or participant page.
404  CreatorPortalLinkNotFound  The token is malformed, unknown or expired. Every case answers the same, so a link can never be probed.
```

## joinCreatorCampaign

```text
POST /public/creator-campaigns/{token}
Security  no scheme declared
Join a campaign
Accepts a participant invite, or joins through an open invite link.
Source  zernio-python/openapi.yaml:47899
path token  string
body?  application/json {displayName?: string minLength=1 maxLength=200, email?: string format="email"}
201  application/json {participantToken: string}  Joined. Use `participantToken` for every later call.
400    Missing `displayName` on an open-link join ("Add your name to join.", `missing_required_field`), an invalid field, or the campaign has ended (`invalid_resource_state`, "This campaign has ended.").
403    The campaign is not taking new creators (`feature_not_available`, "This campaign is not taking new creators right now. Ask the campaign team."), for example because it reached its participant cap. Not returned for the cap on a `joinApproval: manual` campaign, where the cap is checked on approval.
404  CreatorPortalLinkNotFound  The token is malformed, unknown or expired. Every case answers the same, so a link can never be probed.
429  CreatorPortalRateLimited  Too many attempts from this link or IP address (`rate_limited`). Wait a few minutes and try again.
```

## startCreatorConnect

```text
POST /public/creator-campaigns/{token}/connect
Security  no scheme declared
Start connecting a creator account
Returns the URL that connects one of the creator's own social accounts, read-only, so their
posts can be verified. Only the campaign's platforms are accepted.
Source  zernio-python/openapi.yaml:47950
path token  string
body  application/json {platform: string minLength=1 maxLength=40, windowUrl?: string maxLength=2000, returnUrl?: string maxLength=1000}
200  application/json {authUrl: string format="uri"}  Authorization URL.
400    The platform, `windowUrl` or `returnUrl` is not accepted (`invalid_field_value`), the campaign allows no more connected accounts, or the campaign has ended (`invalid_resource_state`).
404  CreatorPortalLinkNotFound  The token is malformed, unknown or expired. Every case answers the same, so a link can never be probed.
409    The creator's participation was suspended or removed (`invalid_resource_state`).
```

## submitCreatorPost

```text
POST /public/creator-campaigns/{token}/submissions
Security  no scheme declared
Submit a post
Submits the link to a post the creator published from a connected account. The post opens
a tracking window and fires `campaign_submission.received` to the operator. About 30
attempts and 10 accepted posts per participant every 10 minutes.
Source  zernio-python/openapi.yaml:48011
path token  string
body  application/json {url: string minLength=1 maxLength=2048, draftId?: string}
201  application/json {submission: CreatorPortalSubmission}  Submitted.
400    The post cannot be submitted: 400 `invalid_field_value`.
403    The creator has not connected an account on that platform yet (`insufficient_permissions`, "Connect your TikTok account first, then submit the post again").
404    The link is invalid or expired, or no connected account has the post (`resource_not_found`, `param: url`).
409    `invalid_resource_state`, and the message says which:
429  CreatorPortalRateLimited  Too many attempts from this link or IP address (`rate_limited`). Wait a few minutes and try again.
```

## presignCreatorDraftUpload

```text
POST /public/creator-campaigns/{token}/drafts/upload
Security  no scheme declared
Get an upload URL for a draft
Returns a presigned URL to upload one draft file to, on a campaign with `requireDraftApproval`. `PUT` the file to `uploadUrl` with the same `Content-Type`, then pass `publicUrl` as `mediaUrl` to `POST /public/creator-campaigns/{token}/drafts`. The URL expires after `expiresIn` seconds.
Source  zernio-python/openapi.yaml:48085
path token  string
body  application/json {filename: string minLength=1 maxLength=255, contentType: string enum=["video/mp4", "video/quicktime", "video/webm", "image/jpeg", "image/png", "image/webp"], size?: integer minimum=0 maximum=524288000}
200  application/json {uploadUrl: string format="uri", publicUrl: string format="uri", key: string, expiresIn: integer}  Upload URL.
400    An invalid field: an unsupported `contentType` or a `size` over 500 MB.
404  CreatorPortalLinkNotFound  The token is malformed, unknown or expired. Every case answers the same, so a link can never be probed.
409    The campaign does not review drafts, is not accepting posts (not started, paused or ended), the invite is not accepted yet, or the creator is pending, denied, suspended or removed (`invalid_resource_state`; the message says which).
429  CreatorPortalRateLimited  Too many attempts from this link or IP address (`rate_limited`). Wait a few minutes and try again.
```

## submitCreatorDraft

```text
POST /public/creator-campaigns/{token}/drafts
Security  no scheme declared
Submit a draft for review
Sends a draft for the campaign team to review before the creator publishes, on a campaign with `requireDraftApproval`, and fires `campaign_draft.submitted`. `mediaUrl` must be a `publicUrl` from `POST /public/creator-campaigns/{token}/drafts/upload`.
Source  zernio-python/openapi.yaml:48136
path token  string
body  application/json {mediaUrl: string maxLength=2048 format="uri", mediaType: string enum=["video", "image"], caption?: string default="" maxLength=5000, revisionOf?: string}
201  application/json {draft: CreatorPortalDraft}  Draft submitted.
400    An invalid field, or `mediaUrl` is not a file uploaded for this campaign (`invalid_field_value`, `param: mediaUrl`, "Upload the file from your campaign page first").
404  CreatorPortalLinkNotFound  The token is malformed, unknown or expired. Every case answers the same, so a link can never be probed.
409    `invalid_resource_state`, and the message says which:
429  CreatorPortalRateLimited  Too many attempts from this link or IP address (`rate_limited`). Wait a few minutes and try again.
```

## requestCreatorSample

```text
POST /public/creator-campaigns/{token}/samples
Security  no scheme declared
Request a product sample
Asks for a free sample of one of the campaign's `sampleProducts`, shipped to `shippingAddress`, and fires `campaign_sample.requested`. The request waits for the campaign team; on approval the creator gets a single-use discount code for the product.
Source  zernio-python/openapi.yaml:48195
path token  string
body  application/json {productId: string minLength=1 maxLength=64, variantId?: string minLength=1 maxLength=64, shippingAddress: CampaignSampleShippingAddress, note?: string maxLength=1000}
201  application/json {sample: CreatorPortalSample}  Sample requested.
400    An invalid field, a product the campaign does not offer (`invalid_field_value`, `param: productId`), or a missing or unknown option (`param: variantId`, "Pick one of the options for this product").
404  CreatorPortalLinkNotFound  The token is malformed, unknown or expired. Every case answers the same, so a link can never be probed.
409    The campaign offers no samples or is not accepting posts, the creator is not active in it (invite not accepted, pending, denied, suspended or removed), or the creator already has an open request for this product (`invalid_resource_state`; the message says which).
429  CreatorPortalRateLimited  Too many attempts from this link or IP address (`rate_limited`). Wait a few minutes and try again.
```

## removeCreatorAccount

```text
DELETE /public/creator-campaigns/{token}/accounts/{accountId}
Security  no scheme declared
Remove a connected account
Disconnects one of the creator's accounts. The account belongs to the creator, not to one campaign, so it stops
counting in every campaign of this brand they joined.
Source  zernio-python/openapi.yaml:48252
path token  string
path accountId  string
200  application/json {removed: boolean}  Removed.
400  BadRequest  Invalid request
404    The link is invalid or expired, or the account is not one of the participant's accounts on the campaign's platforms (`resource_not_found`).
409    A post from the account is still counting views (`invalid_resource_state`; the message says how many).
```

## setCreatorSparkCode

```text
PUT /public/creator-campaigns/{token}/submissions/{submissionId}/spark-code
Security  no scheme declared
Set a post's Spark code
The creator pastes the Spark code of one of their TikTok posts (generated in the TikTok app under the post's
ad settings), so the brand can run the post as a Spark Ad under the creator's handle.
Source  zernio-python/openapi.yaml:48295
path token  string
path submissionId  string
body  application/json {sparkAuthCode: ['string', 'null'] minLength=1 maxLength=500}
200  application/json {submission: {id: string, hasSparkCode: boolean}}  Saved.
400    Invalid input, or the post is not a TikTok post (`invalid_field_value`).
404    The link is invalid or expired, or the post is not one of the participant's submissions (`resource_not_found`).
409    The post was rejected or withdrawn (`invalid_resource_state`).
```

## getCreatorPayouts

```text
GET /public/creator-campaigns/{token}/payouts
Security  no scheme declared
List a creator's earnings history
The participant's ledger entries, newest first, with the bucket each one moved money
from and to (`accruing`, `owed`, `payable`, `settling`, `settled`; null for the other
side), plus the payout setup. Never cached.
Source  zernio-python/openapi.yaml:48348
path token  string
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {entries: array of CreatorPortalPayoutEntry, total: integer, payouts: CreatorPortalPayoutSetup}  Earnings history and payout setup.
400  BadRequest  Invalid request
404  CreatorPortalLinkNotFound  The token is malformed, unknown or expired. Every case answers the same, so a link can never be probed.
```

## startCreatorPayouts

```text
POST /public/creator-campaigns/{token}/payouts
Security  no scheme declared
Start payout onboarding
For a campaign that pays through the Zernio treasury: creates the creator's payee on first
use and returns a Stripe-hosted onboarding link where they enter identity and bank
details. `country` is required the first time and cannot change afterwards. About 20
attempts per participant every 10 minutes.
Source  zernio-python/openapi.yaml:48381
path token  string
body  application/json {action: string enum=["onboard"], country?: string, returnUrl?: string maxLength=1000}
200  application/json {url: string format="uri", clientSecret: string}  Stripe onboarding link.
400    `country` is missing on the first call (`missing_required_field`, `param: country`, "country is required: ..."), is not a two-letter code (`invalid_field_value`, "country must be the two-letter code ..."), or differs from the one already saved ("Payout country cannot be changed.").
404  CreatorPortalLinkNotFound  The token is malformed, unknown or expired. Every case answers the same, so a link can never be probed.
409    The campaign team pays the creator directly, so there is nothing to set up (`invalid_resource_state`).
429  CreatorPortalRateLimited  Too many attempts from this link or IP address (`rate_limited`). Wait a few minutes and try again.
```

## createCreatorPayoutLogin

```text
POST /public/creator-campaigns/{token}/payout-login
Security  no scheme declared
Open the creator's Stripe dashboard
Returns a one-time link into the creator's Stripe Express dashboard, where they change bank
details and see each payout. Only after the creator submitted their payout details. About
20 attempts per participant every 10 minutes.
Source  zernio-python/openapi.yaml:48430
path token  string
200  application/json {url: string format="uri"}  Stripe login link.
404  CreatorPortalLinkNotFound  The token is malformed, unknown or expired. Every case answers the same, so a link can never be probed.
409    The creator has not submitted payout details yet, or the campaign team pays them directly ("Finish payout setup first.", `invalid_resource_state`).
429  CreatorPortalRateLimited  Too many attempts from this link or IP address (`rate_limited`). Wait a few minutes and try again.
```

## getCreatorPayoutStatement

```text
GET /public/creator-campaigns/{token}/payouts/{transferId}/statement
Security  no scheme declared
Download a payout statement
A PDF statement of one paid payout to this creator: who paid, the campaign, the date, the amount and the Stripe transfer id. It is a statement of a payment, not a tax invoice.
Source  zernio-python/openapi.yaml:48465
path token  string
path transferId  string
200  application/pdf string format="binary"  The statement, as an attachment.
404    The link is invalid, or no paid payout of this participant has this id ("Payout not found.").
429  CreatorPortalRateLimited  Too many attempts from this link or IP address (`rate_limited`). Wait a few minutes and try again.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Creator Campaigns](36-creator-campaigns.md)

Next · [Version 1 · Custom Fields](38-custom-fields.md)
