# Version 1 · RCS

The RCS group contains 13 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["RCS operation"]
```


```mermaid
flowchart TD
    N0_0["listRcsBrands"] --> N0_1["Success 200"]
    N1_0["Other responses for listRcsBrands"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listRcsBrands

```text
GET /v1/rcs/brands
Security  bearerAuth
List RCS brands
The team's RCS brands (vetted companies), to reuse one for another agent with `brandId`.
Source  zernio-python/openapi.yaml:91322
200  application/json {brands?: array of RcsBrand}  Brands, newest first.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listRcsAgents

```text
GET /v1/rcs/agents
Security  bearerAuth
List RCS agents
Source  zernio-python/openapi.yaml:91346
query includeClosed?  boolean
200  application/json {agents?: array of RcsAgent}  Agents, newest first.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createRcsAgent

```text
POST /v1/rcs/agents
Security  bearerAuth
Request an RCS agent
Requests a new agent for a profile, with a new company (`brand`) or an existing one (`brandId`, skips vetting when it is already verified). A profile can hold several agents.
Source  zernio-python/openapi.yaml:91370
header Idempotency-Key?  string maxLength=255
body  application/json {profileId: string, brandId?: string, brand?: RcsBrandInput, displayName: string maxLength=40, useCase: string enum=["MULTI_USE", "PROMOTIONAL", "TRANSACTIONAL", "OTP"], profile: RcsAgentProfile, smsFallbackFrom?: string}
201  application/json {agent?: RcsAgent}  Agent requested.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    No payment method on file (payment_method_required): add a card and retry. On balance billing, the balance must hold every fee up to launch plus what orders awaiting approval owe, unless auto top-up can refill it: insufficient_balance, add funds at `funding_url` (`required_cents` is the amount), then retry.
403    Your plan does not include the inbox, which RCS requires.
404    Profile or brand not found
409    The brand was rejected, or the Idempotency-Key is still in flight
422    Usage-based billing is not enabled for the workspace (USAGE_BILLING_REQUIRED), or the Idempotency-Key was reused with a different body
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getRcsAgent

```text
GET /v1/rcs/agents/{agentId}
Security  bearerAuth
Get an RCS agent
Source  zernio-python/openapi.yaml:91422
path agentId  string
200  application/json {agent?: RcsAgent}  The agent with its brand, carrier approvals and test devices.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
404    Agent not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateRcsAgent

```text
PATCH /v1/rcs/agents/{agentId}
Security  bearerAuth
Update an RCS agent
Edits the filing while the agent is `requested` or `changes_requested`; answering a change
request puts it back in our review. The company can only change until it is filed.
`smsFallbackFrom` stays editable in any status (null removes it).
Source  zernio-python/openapi.yaml:91447
path agentId  string
body  application/json {displayName?: string maxLength=40, useCase?: string enum=["MULTI_USE", "PROMOTIONAL", "TRANSACTIONAL", "OTP"], profile?: RcsAgentProfile, brand?: RcsBrandInput, smsFallbackFrom?: ['string', 'null']}
200  application/json {agent?: RcsAgent}  The updated agent.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
404    Agent not found
409    The filing is locked because it is already with the carriers
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deactivateRcsAgent

```text
DELETE /v1/rcs/agents/{agentId}
Security  bearerAuth
Deactivate an RCS agent
Stops sending, disconnects its inbox account and stops monthly billing. Fees already charged are not refunded.
Source  zernio-python/openapi.yaml:91490
path agentId  string
200  application/json {agent?: RcsAgent}  The deactivated agent.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
404    Agent not found
409    The agent is already rejected or deactivated
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## requestRcsAgentLaunch

```text
POST /v1/rcs/agents/{agentId}/launch-request
Security  bearerAuth
Send the launch filing
Sends the launch details the carriers review (campaign, consent and a public test video).
Source  zernio-python/openapi.yaml:91519
path agentId  string
body  application/json RcsLaunchRequest
200  application/json {agent?: RcsAgent}  The agent, now in launch_review.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
404    Agent not found
409    The agent is not in testing
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listRcsTestDevices

```text
GET /v1/rcs/agents/{agentId}/test-devices
Security  bearerAuth
List RCS test phones
Source  zernio-python/openapi.yaml:91559
path agentId  string
200  application/json {testDevices?: array of RcsTestDevice}  Invited test phones.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
404    Agent not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addRcsTestDevice

```text
POST /v1/rcs/agents/{agentId}/test-devices
Security  bearerAuth
Invite an RCS test phone
Invites a phone to try the agent before launch. It must accept the invite in its
messaging app. Available once the agent exists with the carriers (after brand vetting).
T-Mobile and AT&T numbers cannot be test phones.
Source  zernio-python/openapi.yaml:91584
path agentId  string
body  application/json {phoneNumber: string}
201  application/json {testDevice?: RcsTestDevice}  Invite sent.
400    Invalid phone number, or the carrier refused it as a test phone
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
404    Agent not found
409    The agent does not exist with the carriers yet
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeRcsTestDevice

```text
DELETE /v1/rcs/agents/{agentId}/test-devices/{testDeviceId}
Security  bearerAuth
Remove an RCS test phone
Source  zernio-python/openapi.yaml:91625
path agentId  string
path testDeviceId  string format="uuid"
200  application/json {success?: boolean}  Removed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
404    Agent or test phone not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadRcsAsset

```text
POST /v1/rcs/assets
Security  bearerAuth
Upload an RCS logo or banner
Uploads an image and returns a public URL for `profile.logoUrl` or `profile.heroUrl`.
The image is cropped and compressed to the carriers' exact rules (logo 224x224 under
50 KB, banner 1440x448 under 200 KB).
Source  zernio-python/openapi.yaml:91653
body  multipart/form-data {file: string format="binary", kind: string enum=["logo", "banner"]}
200  application/json {url?: string format="uri"}  Hosted URL.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
422    The image is unreadable, too small, or could not be compressed under the limit
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendRcsMessage

```text
POST /v1/rcs/messages
Security  bearerAuth
Send an RCS message
Sends an RCS message from one of your agents.
Source  zernio-python/openapi.yaml:91692
header Idempotency-Key?  string maxLength=255
body  application/json {agentId: string, to: string, text?: string maxLength=3072, content?: RcsContent, fallbackText?: string maxLength=3072, ttlSeconds?: integer minimum=1}
200  application/json {id?: string, conversationId?: string, status?: string enum=["sent"]}  Message accepted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The plan does not include the inbox, the recipient is not an accepted test phone before launch, or usage billing is not enabled.
404    Agent not found.
409    The agent cannot send yet, the recipient opted out (replied STOP), or the Idempotency-Key is still in flight
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Carrier-side send failed
```

## getRcsCapabilities

```text
GET /v1/rcs/capabilities
Security  bearerAuth
Check RCS capability
Which recipients can receive RCS from the agent and which rich features their phones support. Up to 100 numbers.
Source  zernio-python/openapi.yaml:91760
query agentId  string
query numbers  string
200  application/json {capabilities?: array of RcsCapability}  One entry per number, in input order.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox, which RCS requires.
404    Agent not found
409    The agent does not exist with the carriers yet
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Queue](68-queue.md)

Next · [Version 1 · Reach and Frequency](70-reach-and-frequency.md)
