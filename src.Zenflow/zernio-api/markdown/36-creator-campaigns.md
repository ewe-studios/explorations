# Version 1 · Creator Campaigns

The Creator Campaigns group contains 44 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Creator Campaigns operation"]
```


```mermaid
flowchart TD
    N0_0["createCreatorCampaign"] --> N0_1["Success 201"]
    N1_0["Other responses for createCreatorCampaign"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## createCreatorCampaign

```text
POST /v1/creator-campaigns
Security  bearerAuth
Create creator campaign
Creates a campaign in `draft`. Creators are paid for verified performance of the posts they
submit: Zernio tracks each post through a tracking window, scores its authenticity and records
every earning in a ledger. Activate the campaign to start accepting submissions.
Source  zernio-python/openapi.yaml:146856
header Idempotency-Key?  string maxLength=255
body  application/json CreateCreatorCampaignRequest
201  application/json {campaign: CreatorCampaign}  Campaign created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  IdempotencyKeyInFlightOrParked  Same Idempotency-Key still processing; retry after a short backoff
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCreatorCampaigns

```text
GET /v1/creator-campaigns
Security  bearerAuth
List creator campaigns
Lists the team's campaigns in the profiles this key can reach, newest first.
Source  zernio-python/openapi.yaml:146900
query status?  string enum=["draft", "active", "paused", "closed"]
query profileId?  string
query q?  string minLength=1 maxLength=100
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {campaigns: array of CreatorCampaign, total: integer}  Campaigns
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCreatorCampaign

```text
GET /v1/creator-campaigns/{campaignId}
Security  bearerAuth
Get creator campaign
Returns the campaign with its budget consumption, participant count and submission counts.
Source  zernio-python/openapi.yaml:146947
path campaignId  string
200  application/json {campaign: CreatorCampaign}  Campaign
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateCreatorCampaign

```text
PATCH /v1/creator-campaigns/{campaignId}
Security  bearerAuth
Update creator campaign
Updates any subset of the campaign's settings. An empty body answers 400.
Source  zernio-python/openapi.yaml:146978
path campaignId  string
body  application/json UpdateCreatorCampaignRequest
200  application/json {campaign: CreatorCampaign}  Campaign updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409    The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## raiseCreatorCampaignBudget

```text
POST /v1/creator-campaigns/{campaignId}/budget
Security  bearerAuth
Raise creator campaign budget
Raises the budget of a campaign that is `draft`, `active` or `paused`.
Source  zernio-python/openapi.yaml:147043
path campaignId  string
header Idempotency-Key?  string maxLength=255
body  application/json {budgetCents: integer minimum=1}
200  application/json {campaign: CreatorCampaign}  Budget raised
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## activateCreatorCampaign

```text
POST /v1/creator-campaigns/{campaignId}/activate
Security  bearerAuth
Activate creator campaign
Moves a `draft` or `paused` campaign to `active`, where creators can join and submit posts and
tracked views accrue earnings. Needs at least one platform and a budget above zero; any other
starting state answers 409.
Source  zernio-python/openapi.yaml:147093
path campaignId  string
200  application/json {campaign: CreatorCampaign}  Campaign
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## pauseCreatorCampaign

```text
POST /v1/creator-campaigns/{campaignId}/pause
Security  bearerAuth
Pause creator campaign
Moves an `active` campaign to `paused`: no new submissions, and approvals answer 409 until the
campaign is activated again.
Source  zernio-python/openapi.yaml:147132
path campaignId  string
200  application/json {campaign: CreatorCampaign}  Campaign
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## closeCreatorCampaign

```text
POST /v1/creator-campaigns/{campaignId}/close
Security  bearerAuth
Close creator campaign
Closes an `active` or `paused` campaign for good and fires `creator_campaign.closed`. Open tracking windows are cancelled.
Source  zernio-python/openapi.yaml:147166
path campaignId  string
200  application/json {campaign: CreatorCampaign}  Campaign
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createCampaignParticipant

```text
POST /v1/creator-campaigns/{campaignId}/participants
Security  bearerAuth
Invite campaign participant
Invites one creator and returns their personal invite URL.
Source  zernio-python/openapi.yaml:147203
path campaignId  string
header Idempotency-Key?  string maxLength=255
body  application/json {displayName: string minLength=1 maxLength=200, email?: string format="email"}
201  application/json {participant: CampaignParticipant, inviteUrl: string format="uri"}  Participant invited
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignParticipants

```text
GET /v1/creator-campaigns/{campaignId}/participants
Security  bearerAuth
List campaign participants
Lists the campaign's participants with their balances, flags and submission counts.
Source  zernio-python/openapi.yaml:147260
path campaignId  string
query status?  string enum=["invited", "pending", "active", "suspended", "removed", "denied"]
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {participants: array of CampaignParticipant, total: integer}  Participants
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignParticipant

```text
GET /v1/creator-campaigns/{campaignId}/participants/{participantId}
Security  bearerAuth
Get campaign participant
Returns one participant with connected accounts, balances by state, flags and submission counts.
Source  zernio-python/openapi.yaml:147304
path campaignId  string
path participantId  string
200  application/json {participant: CampaignParticipant}  Participant
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## approveCampaignParticipant

```text
POST /v1/creator-campaigns/{campaignId}/participants/{participantId}/approve
Security  bearerAuth
Approve pending campaign participant
Lets a `pending` creator into the campaign: they become `active`, `joinedAt` is set, the creator is emailed and `campaign_participant.approved` fires (not `campaign_participant.joined`).
Source  zernio-python/openapi.yaml:147341
path campaignId  string
path participantId  string
header Idempotency-Key?  string maxLength=255
200  application/json {participant: CampaignParticipant}  Participant approved
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## denyCampaignParticipant

```text
POST /v1/creator-campaigns/{campaignId}/participants/{participantId}/deny
Security  bearerAuth
Deny pending campaign participant
Turns a `pending` creator away: they become `denied`, the creator is emailed and `campaign_participant.denied` fires. A denied creator cannot submit posts, drafts or sample requests. Any status other than `pending` answers 409.
Source  zernio-python/openapi.yaml:147391
path campaignId  string
path participantId  string
header Idempotency-Key?  string maxLength=255
200  application/json {participant: CampaignParticipant}  Participant denied
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## suspendCampaignParticipant

```text
POST /v1/creator-campaigns/{campaignId}/participants/{participantId}/suspend
Security  bearerAuth
Suspend campaign participant
Suspends an `active` participant: they can no longer submit posts. Any other status answers 409.
Source  zernio-python/openapi.yaml:147430
path campaignId  string
path participantId  string
200  application/json {participant: CampaignParticipant}  Participant suspended
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## reinstateCampaignParticipant

```text
POST /v1/creator-campaigns/{campaignId}/participants/{participantId}/reinstate
Security  bearerAuth
Reinstate campaign participant
Reinstates a `suspended` participant: they can submit posts again. Any other status answers 409; a removed participant stays removed.
Source  zernio-python/openapi.yaml:147468
path campaignId  string
path participantId  string
200  application/json {participant: CampaignParticipant}  Participant reinstated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeCampaignParticipant

```text
POST /v1/creator-campaigns/{campaignId}/participants/{participantId}/remove
Security  bearerAuth
Remove campaign participant
Removes the participant from the campaign. Their earnings stay in the ledger. Removing an
`invited` participant revokes their invite: the link stops working. Removing an already
removed participant returns it unchanged.
Source  zernio-python/openapi.yaml:147506
path campaignId  string
path participantId  string
200  application/json {participant: CampaignParticipant}  Participant removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## moveCampaignParticipant

```text
POST /v1/creator-campaigns/{campaignId}/participants/{participantId}/move
Security  bearerAuth
Move participant to another campaign
Moves a creator invited or joined into the wrong campaign to another campaign of the same
owner. The participant keeps its id, status and portal link, which now opens the target.
Source  zernio-python/openapi.yaml:147545
path campaignId  string
path participantId  string
body  application/json {targetCampaignId: string}
200  application/json {participant: CampaignParticipant, submissions: {moved: integer, rejected: integer}}  Participant moved
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## resendCampaignParticipantInvite

```text
POST /v1/creator-campaigns/{campaignId}/participants/{participantId}/resend-invite
Security  bearerAuth
Resend campaign participant invite
Emails an `invited` participant their personal invite link again. The link does not change,
so a link you already sent keeps working. The email counts toward the daily invite email cap
of your workspace.
Source  zernio-python/openapi.yaml:147609
path campaignId  string
path participantId  string
header Idempotency-Key?  string maxLength=255
200  application/json {participant: CampaignParticipant}  Invite email sent again
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## settleCampaignParticipant

```text
POST /v1/creator-campaigns/{campaignId}/participants/{participantId}/settle
Security  bearerAuth
Settle campaign participant
Records a payout of the participant's payable balance and fires `campaign_payout.settled`. No money moves through Zernio.
Source  zernio-python/openapi.yaml:147653
path campaignId  string
path participantId  string
header Idempotency-Key?  string maxLength=255
body  application/json {amountCents?: integer minimum=1, externalReference?: string minLength=1 maxLength=200, recordOnly?: boolean}
201  application/json {settlement: CampaignSettlement}  Settlement recorded
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createCampaignPayoutBatch

```text
POST /v1/creator-campaigns/{campaignId}/payout-batches
Security  bearerAuth
Pay creators with one card payment
Pays exactly what is owed to the creators of a `treasury` campaign by charging the billing owner's saved card, with no redirect. Payouts are never paid from your balance.
Source  zernio-python/openapi.yaml:147717
path campaignId  string
header Idempotency-Key?  string maxLength=255
body?  application/json {participantIds?: array of string minItems=1 maxItems=500, excludeParticipantIds?: array of string minItems=1 maxItems=500, paymentMethodId?: string}
201  application/json {batch: PayoutBatch, payment: {status: string enum=["succeeded", "processing", "requires_action"], clientSecret: ['string', 'null']}}  Batch created and the card charged, or the bank asked for 3D Secure.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Over the instant payout limit or no saved card (code `payment_required`), or the bank declined the charge (code `card_declined`).
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  PaymentAttemptsLimited  Code `payment_attempts_limited`: five card payments of the billing owner (top-ups, auto top-ups, payout batches paid by card, cards that failed to save) were declined within 24 hours, so new card payments are refused without reaching the bank until 24 hours after the fifth decline. Nothing was charged.
```

## listCampaignPayoutBatches

```text
GET /v1/creator-campaigns/{campaignId}/payout-batches
Security  bearerAuth
List payout batches
The campaign's payout batches, newest first, with each creator's item.
Source  zernio-python/openapi.yaml:147802
path campaignId  string
query limit?  integer default=20 minimum=1 maximum=100
query skip?  integer default=0 minimum=0
200  application/json {batches: array of PayoutBatch, total: integer}  Payout batches.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## previewCampaignPayoutBatch

```text
POST /v1/creator-campaigns/{campaignId}/payout-batches/preview
Security  bearerAuth
Preview a payout batch
What `POST /v1/creator-campaigns/{campaignId}/payout-batches` with the same body would charge your card now. Holds and charges nothing.
Source  zernio-python/openapi.yaml:147837
path campaignId  string
body  application/json {participantIds?: array of string minItems=1 maxItems=500, excludeParticipantIds?: array of string minItems=1 maxItems=500}
200  application/json {payoutCount: integer, amountCents: integer, feeCents: integer, taxCents: integer, totalCents: integer, taxLabel: ['string', 'null'], reverseCharge: boolean}  The charge a payout batch would make now.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createCampaignInviteLink

```text
POST /v1/creator-campaigns/{campaignId}/invite-link
Security  bearerAuth
Create campaign invite link
Creates the campaign's open invite link: anyone with it can join as a participant (up to
`caps.maxParticipants`). Creating a new link revokes the previous one. The URL is returned only
here. Answers 409 on a closed campaign.
Source  zernio-python/openapi.yaml:147889
path campaignId  string
201  application/json {inviteUrl: string format="uri"}  Invite link created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignSubmissions

```text
GET /v1/creator-campaigns/{campaignId}/submissions
Security  bearerAuth
List campaign submissions
Lists submitted posts with views, earnings, authenticity score and flags. Filter by status,
participant, flag, platform or score range to build a review queue, for example
`status=pending_review`.
Source  zernio-python/openapi.yaml:147924
path campaignId  string
query status?  string enum=["received", "tracking", "pending_review", "approved", "rejected", "expired", "withdrawn"]
query participantId?  string
query flag?  string enum=["duplicate_media", "duplicate_post", "view_spike", "linked_accounts", "cross_operator", "unreachable", "post_deleted", "account_restricted", "low_authenticity", "x_read_cap", "paid_views", "organic_unverified"]
query platform?  string enum=["tiktok", "instagram", "youtube", "threads", "pinterest", "facebook", "twitter"]
query minScore?  integer minimum=0 maximum=100
query maxScore?  integer minimum=0 maximum=100
query q?  string minLength=1 maxLength=100
query sort?  string enum=["submittedAt", "viewsEligible", "engagementsLatest", "earnedCents", "authenticityScore"] default="submittedAt"
query order?  string enum=["asc", "desc"] default="desc"
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {submissions: array of CampaignSubmission, total: integer}  Submissions
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignSubmission

```text
GET /v1/creator-campaigns/{campaignId}/submissions/{submissionId}
Security  bearerAuth
Get campaign submission
Returns one submission with its per-sync samples (views, likes, comments, shares, saves).
Source  zernio-python/openapi.yaml:147996
path campaignId  string
path submissionId  string
200  application/json {submission: CampaignSubmissionDetail}  Submission
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## approveCampaignSubmission

```text
POST /v1/creator-campaigns/{campaignId}/submissions/{submissionId}/approve
Security  bearerAuth
Approve campaign submission
Approves a `tracking` or `pending_review` submission of an active campaign and fires `campaign_submission.approved`.
Source  zernio-python/openapi.yaml:148033
path campaignId  string
path submissionId  string
header Idempotency-Key?  string maxLength=255
200  application/json {submission: CampaignSubmission}  Submission approved
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409    The campaign or submission is not in a state that allows approval, or the same post is already approved in another of your campaigns (`invalid_resource_state`, "This post is already approved in another campaign of yours."). Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## rejectCampaignSubmission

```text
POST /v1/creator-campaigns/{campaignId}/submissions/{submissionId}/reject
Security  bearerAuth
Reject campaign submission
Rejects a submission (also one already approved) and fires `campaign_submission.rejected`. Its
tracking window is cancelled and its unsettled earnings return to the campaign budget.
Rejecting a rejected submission returns it unchanged; an expired or withdrawn one answers 409.
Source  zernio-python/openapi.yaml:148091
path campaignId  string
path submissionId  string
header Idempotency-Key?  string maxLength=255
body  application/json {reason: string minLength=1 maxLength=1000}
200  application/json {submission: CampaignSubmission}  Submission rejected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## reopenCampaignSubmission

```text
POST /v1/creator-campaigns/{campaignId}/submissions/{submissionId}/reopen
Security  bearerAuth
Reopen campaign submission
Puts a rejected submission back to `pending_review` so it can be decided again. No webhook fires.
Source  zernio-python/openapi.yaml:148142
path campaignId  string
path submissionId  string
header Idempotency-Key?  string maxLength=255
200  application/json {submission: CampaignSubmission}  Submission reopened
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignDrafts

```text
GET /v1/creator-campaigns/{campaignId}/drafts
Security  bearerAuth
List campaign drafts
Lists the drafts creators uploaded for review on a campaign with `requireDraftApproval`, newest first.
Source  zernio-python/openapi.yaml:148193
path campaignId  string
query status?  string enum=["submitted", "approved", "revision_requested", "rejected"]
query participantId?  string
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {drafts: array of CampaignDraft, total: integer}  Drafts
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignDraft

```text
GET /v1/creator-campaigns/{campaignId}/drafts/{draftId}
Security  bearerAuth
Get campaign draft
Returns one draft version and every version of its chain (`versions`, newest first, including this one), each with its review comments.
Source  zernio-python/openapi.yaml:148244
path campaignId  string
path draftId  string
200  application/json {draft: CampaignDraft, versions: array of CampaignDraft}  Draft
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## approveCampaignDraft

```text
POST /v1/creator-campaigns/{campaignId}/drafts/{draftId}/approve
Security  bearerAuth
Approve campaign draft
Approves a `submitted` draft version, emails the creator and fires `campaign_draft.approved`. The creator can then publish it and submit the live post with this `draftId`; each approved draft backs one post only.
Source  zernio-python/openapi.yaml:148285
path campaignId  string
path draftId  string
header Idempotency-Key?  string maxLength=255
200  application/json {draft: CampaignDraft}  Draft approved
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## requestCampaignDraftRevision

```text
POST /v1/creator-campaigns/{campaignId}/drafts/{draftId}/request-revision
Security  bearerAuth
Request changes on a campaign draft
Marks a `submitted` draft version `revision_requested`, emails the creator and fires `campaign_draft.revision_requested`. The creator answers with one new version (`revisionOf` set to this version).
Source  zernio-python/openapi.yaml:148327
path campaignId  string
path draftId  string
header Idempotency-Key?  string maxLength=255
body  application/json {note?: string maxLength=5000, comments?: array of {atMs?: ['integer', 'null'] minimum=0, body: string minLength=1 maxLength=2000} default=[] maxItems=50}
200  application/json {draft: CampaignDraft}  Changes requested
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## rejectCampaignDraft

```text
POST /v1/creator-campaigns/{campaignId}/drafts/{draftId}/reject
Security  bearerAuth
Reject campaign draft
Rejects a `submitted` draft version for good, emails the creator and fires `campaign_draft.rejected`. The reason is stored as `reviewNote`. A rejected draft takes no new version and backs no post.
Source  zernio-python/openapi.yaml:148389
path campaignId  string
path draftId  string
header Idempotency-Key?  string maxLength=255
body  application/json {reason: string minLength=1 maxLength=2000}
200  application/json {draft: CampaignDraft}  Draft rejected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignSamples

```text
GET /v1/creator-campaigns/{campaignId}/samples
Security  bearerAuth
List campaign sample requests
Lists the free product samples creators asked for, newest first. `contentOwed` marks an approved or shipped sample whose creator submitted no post in the `sampleContentDueDays` since the approval.
Source  zernio-python/openapi.yaml:148440
path campaignId  string
query status?  string enum=["pending", "approved", "shipped", "declined"]
query participantId?  string
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {samples: array of CampaignSample, total: integer}  Sample requests
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## approveCampaignSample

```text
POST /v1/creator-campaigns/{campaignId}/samples/{sampleId}/approve
Security  bearerAuth
Approve campaign sample request
Approves a `pending` sample request. Zernio creates a 100%-off, single-use discount code (`SAMPLE-XXXXXXXX`) limited to the requested product in the campaign's store (Shopify or WooCommerce), returns it as `discountCode`, emails it to the creator and fires `campaign_sample.approved`. The creator redeems it at checkout.
Source  zernio-python/openapi.yaml:148489
path campaignId  string
path sampleId  string
header Idempotency-Key?  string maxLength=255
200  application/json {sample: CampaignSample}  Sample approved
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409    The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The store did not answer (`platform_api_error`). No code was created and the request stays `pending`.
```

## declineCampaignSample

```text
POST /v1/creator-campaigns/{campaignId}/samples/{sampleId}/decline
Security  bearerAuth
Decline campaign sample request
Declines a `pending` sample request with a reason, emails the creator and fires `campaign_sample.declined`. The creator can ask for the same product again. Any other status answers 409.
Source  zernio-python/openapi.yaml:148556
path campaignId  string
path sampleId  string
header Idempotency-Key?  string maxLength=255
body  application/json {reason: string minLength=1 maxLength=1000}
200  application/json {sample: CampaignSample}  Sample declined
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## shipCampaignSample

```text
POST /v1/creator-campaigns/{campaignId}/samples/{sampleId}/ship
Security  bearerAuth
Mark campaign sample shipped
Records that you sent an `approved` sample yourself, with an optional tracking link, emails the creator and fires `campaign_sample.shipped`. No store call or money is involved. Any other status answers 409.
Source  zernio-python/openapi.yaml:148605
path campaignId  string
path sampleId  string
header Idempotency-Key?  string maxLength=255
body?  application/json {trackingUrl?: string maxLength=2048 format="uri"}
200  application/json {sample: CampaignSample}  Sample marked shipped
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignPayables

```text
GET /v1/creator-campaigns/{campaignId}/payables
Security  bearerAuth
List campaign payables
Lists every participant with a payable balance (earnings past their hold), with the ledger
entries behind it. Pay these, then record each payout with the settle endpoint.
Source  zernio-python/openapi.yaml:148654
path campaignId  string
200  application/json {payables: array of CampaignPayable}  Payables
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createCampaignAdjustment

```text
POST /v1/creator-campaigns/{campaignId}/adjustments
Security  bearerAuth
Create campaign adjustment
Posts a manual adjustment to a participant's payable balance against the campaign budget: a
positive amount credits the participant (a bonus), a negative one claws back. `cause` is kept
on the ledger entry. A claw-back larger than the payable balance answers 409.
Source  zernio-python/openapi.yaml:148689
path campaignId  string
header Idempotency-Key?  string maxLength=255
body  application/json {participantId: string, amountCents: integer, cause: string minLength=1 maxLength=500}
201  application/json {entry: CampaignAdjustment}  Adjustment posted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409  CreatorCampaignConflict  The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignLedger

```text
GET /v1/creator-campaigns/{campaignId}/ledger
Security  bearerAuth
List campaign ledger
Lists ledger entries, newest first.
Source  zernio-python/openapi.yaml:148737
path campaignId  string
query participantId?  string
query kind?  string enum=["accrual", "approval", "hold_release", "adjustment", "settling", "settlement", "reversal", "topup", "transfer", "fee", "usage", "grant"]
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {entries: array of CampaignLedgerEntry, pagination: {total: integer, limit: integer, skip: integer}}  Ledger entries
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignOrders

```text
GET /v1/creator-campaigns/{campaignId}/orders
Security  bearerAuth
List campaign orders
Lists the store orders a commission or smart retainer campaign credited to its creators, newest first, and every
active creator's discount code and tracking link.
Source  zernio-python/openapi.yaml:148799
path campaignId  string
query participantId?  string
query status?  string enum=["pending", "matched", "unmatched"]
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {orders: array of {id: string, platformOrderId: string, orderNumber: string, status: string enum=["pending", "matched", "unmatched"], participantId: ['string', 'null'], creatorName: ['string', 'null'], creatorAvatarUrl: ['string', 'null'], matchedBy: ['string', 'null'] enum=["code", "link", null], discountCode: ['string', 'null'], currency: string, salesCents: integer, refundedCents: integer, commissionCents: integer, orderCreatedAt: string format="date-time", approvedAt: ['string', 'null'] format="date-time"}, total: integer, referrals: array of {participantId: string, creatorName: string, creatorAvatarUrl: ['string', 'null'], code: ['string', 'null'], codeStatus: ['string', 'null'] enum=["ready", "failed", null], codeFailureReason: ['string', 'null'], trackingUrl: ['string', 'null']}}  Orders and creator codes
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignReport

```text
GET /v1/creator-campaigns/{campaignId}/report
Security  bearerAuth
Get campaign report
Returns spend against budget, views, submission counts, the top ten participants by earnings
and the authenticity score distribution.
Source  zernio-python/openapi.yaml:148883
path campaignId  string
200  application/json {report: CampaignReport}  Campaign report
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## launchCampaignAds

```text
POST /v1/creator-campaigns/{campaignId}/ads/launch
Security  bearerAuth
Launch campaign posts as ads
Runs approved posts of an active campaign as ads, each post on its own: a post that cannot run is reported
in `results` and never stops the rest.
Source  zernio-python/openapi.yaml:148916
path campaignId  string
header Idempotency-Key?  string maxLength=255
body  application/json {submissionIds: array of string minItems=1 maxItems=50, network: string enum=["meta", "tiktok"], accountId: string, adAccountId: string minLength=1, adSetId?: string minLength=1, existingCampaignId?: string minLength=1, dailyBudget?: number, identity: string enum=["brand", "creator"], body?: string minLength=1 maxLength=2200, headline?: string minLength=1 maxLength=255, callToAction?: string minLength=1, linkUrl?: string format="uri", status?: string enum=["ACTIVE", "PAUSED"] default="PAUSED"}
200  application/json {results: array of {submissionId: string, outcome: string enum=["launched", "already_launched", "in_progress", "failed"], identity: string enum=["brand", "creator"], adId: ['string', 'null'], error: ['string', 'null']}}  One result per distinct submission ID, in no particular order.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No ads access (`ads_addon_required`), over the managed ads allowance (`ads_allowance_exceeded`), or a restricted API key without the `creator_campaigns` resource group (`insufficient_permissions`).
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
409    The campaign, participant, submission, draft or sample request is not in a state that allows this action (code `invalid_resource_state`); the message names the current state. Also returned while the same `Idempotency-Key` is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignAdResults

```text
GET /v1/creator-campaigns/{campaignId}/ad-results
Security  bearerAuth
Get campaign ad results
What the campaign's posts did as ads: totals, each post with its ads and launches, and the creators ranked
by `rankBy`.
Source  zernio-python/openapi.yaml:149012
path campaignId  string
query rankBy?  string enum=["spend", "roas", "purchases"] default="spend"
query from?  string format="date"
query to?  string format="date"
200  application/json {adResults: CreatorCampaignAdResults}  Campaign ad results
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CreatorCampaignForbidden  Refused.
404  CreatorCampaignNotFound  The campaign, participant, submission, draft or sample request does not exist, belongs to another team, or sits in a profile this key cannot reach (code `resource_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Conversions](35-conversions.md)

Next · [Version 1 · Creator Portal](37-creator-portal.md)
