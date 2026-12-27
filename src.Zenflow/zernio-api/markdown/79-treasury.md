# Version 1 · Treasury

The Treasury group contains 23 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Treasury operation"]
```


```mermaid
flowchart TD
    N0_0["getBalance"] --> N0_1["Success 200"]
    N1_0["Other responses for getBalance"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getBalance

```text
GET /v1/balance
Security  bearerAuth
Get balance
Returns your team's balance:
Source  zernio-python/openapi.yaml:46831
200  application/json {availableCents?: integer, negativeBreakdown?: {adSpendCents: integer, otherUsageCents: integer}, balanceBilling?: boolean, spendableCents?: integer, promoCents?: integer, bonusCents?: integer, held?: {cents: integer, count: integer}, payoutLockedCents?: integer, payoutLocks?: array of {topupId: string, amountCents: integer, chargedAt: string format="date-time", unlocksAt: string format="date-time"}, pendingCents?: integer, pendingReleases?: array of {topupId: string, amountCents: integer, availableAt: string format="date-time"}, pendingTopupCents?: integer, currency?: string enum=["usd"], recentTopups?: array of TreasuryTopup, recentCreditRecharges?: array of {id: string, amountCents: integer, createdAt: string format="date-time"}}  Balance in cents
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAutoRecharge

```text
GET /v1/balance/auto-recharge
Security  bearerAuth
Get auto top-up settings
Your balance's auto top-up rule: when your balance drops below `belowCents`, we bring it back to `toCents` from the billing owner's saved card, tax added on top as for any top-up.
Source  zernio-python/openapi.yaml:46920
200  application/json AutoRecharge  Auto top-up settings
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    Code `balance_billing_required`: the account is not on the prepaid balance.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAutoRecharge

```text
PATCH /v1/balance/auto-recharge
Security  bearerAuth
Update auto top-up settings
Changes the auto top-up rule. Omitted fields keep their value.
Source  zernio-python/openapi.yaml:46951
body  application/json {enabled?: boolean, belowCents?: integer minimum=100 maximum=9999600, toCents?: integer minimum=500 maximum=10000000, monthlyLimitCents?: ['integer', 'null'] minimum=500 maximum=10000000, alertBelowCents?: ['integer', 'null'] minimum=0 maximum=10000000, consentWording?: string minLength=1 maxLength=600}
200  application/json AutoRecharge  Updated settings
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    Code `balance_billing_required`: the account is not on the prepaid balance. Code `payment_method_required`: turning auto top-up on needs a saved card.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createTopup

```text
POST /v1/balance/top-ups
Security  bearerAuth
Add funds
Charges the billing owner's saved card (the default one, or `paymentMethodId`) `amountCents` plus tax, while the payer is present, and credits your balance `amountCents`. There is no card fee.
Source  zernio-python/openapi.yaml:47009
header Idempotency-Key?  string maxLength=255
body  application/json {amountCents: integer minimum=500 maximum=10000000, method: string enum=["card", "bank_transfer"], paymentMethodId?: string}
201  application/json {topupId: string, amountCents: integer, taxCents: integer, totalCents: integer, taxLabel: ['string', 'null'], reverseCharge: boolean, feeCents: integer, chargedCents: integer, feeIsExact: boolean, status: string enum=["succeeded", "processing", "requires_action"], clientSecret: ['string', 'null']}  The card was charged, or the bank asked for 3D Secure
400  BadRequest  Invalid request
402    No saved card (code `payment_required`), or the bank declined the charge (code `card_declined`, the message is the reason), or a billing gate.
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  IdempotencyKeyInFlight  Same Idempotency-Key still processing; retry after a short backoff
429  PaymentAttemptsLimited  Code `payment_attempts_limited`: five card payments of the billing owner (top-ups, auto top-ups, payout batches paid by card, cards that failed to save) were declined within 24 hours, so new card payments are refused without reaching the bank until 24 hours after the fifth decline. Nothing was charged.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
```

## listTopups

```text
GET /v1/balance/top-ups
Security  bearerAuth
List top-ups
Source  zernio-python/openapi.yaml:47090
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {topups?: array of TreasuryTopup}  Top-ups, newest first
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## previewTopup

```text
POST /v1/balance/top-ups/preview
Security  bearerAuth
Preview a top-up's tax
The tax a top-up of `amountCents` will carry and the total the card is charged, calculated by Stripe Tax from the billing owner's billing address and tax ids, as the top-up's invoice will be. Charges nothing.
Source  zernio-python/openapi.yaml:47121
body  application/json {amountCents: integer minimum=500 maximum=10000000}
200  application/json {amountCents: integer, taxCents: integer, totalCents: integer, taxLabel: ['string', 'null'], reverseCharge: boolean, country?: ['string', 'null']}  Tax and total for the amount
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createHostedTopup

```text
POST /v1/balance/top-ups/hosted
Security  bearerAuth
Add funds on a hosted payment page
Opens a Stripe hosted invoice page for a top-up of your balance (which also funds ad accounts by Zernio), for a workspace with no saved card or when the bank asks for 3D Secure. A person pays on `pageUrl`. Charges nothing itself.
Source  zernio-python/openapi.yaml:47164
body  application/json {fundingKey: string, amountCents: integer minimum=500 maximum=10000000, expectedTotalCents: integer minimum=500}
200  application/json {topupId: string, status: string enum=["processing", "paid", "credited", "requires_action"], pageUrl: ['string', 'null']}  Where the top-up stands
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    The hosted page ended unpaid, or a billing gate (no billing set up for the workspace).
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
409    Code `funding_attempt_superseded` (when protection is enabled, no new checkout), `funding_total_changed` (with `details.totalCents`), `balance_billing_required`, or a customer with a Stripe credit balance.
422    Code `idempotency_conflict`: the `fundingKey` was used with a different amount.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTopupReceipt

```text
GET /v1/balance/top-ups/{topupId}/receipt
Security  bearerAuth
Get a top-up receipt
The receipt for a paid top-up or creator payout payment (`purpose: payout_batch`). `url` is the payment's invoice PDF when it has one (`format: pdf`), else Stripe's card receipt page (`format: page`); `invoiceUrl` and `receiptUrl` give each on its own.
Source  zernio-python/openapi.yaml:47245
path topupId  string
query download?  boolean
200  application/pdf string format="binary" or application/json {url: string format="uri", format: string enum=["pdf", "page"], invoiceUrl?: ['string', 'null'] format="uri", receiptUrl?: ['string', 'null'] format="uri", amountCents: integer, feeCents: ['integer', 'null'], taxCents?: integer, chargedCents: integer}  Receipt link, or the receipt PDF with download=true
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTopupInvoice

```text
GET /v1/balance/top-ups/{topupId}/invoice
Security  bearerAuth
Get a top-up invoice
The invoice for funds added to the balance, once paid: the PDF of the Stripe invoice it was paid through.
Source  zernio-python/openapi.yaml:47290
path topupId  string
200  application/json {url: string format="uri", format: string enum=["pdf", "page"], pdfUrl: ['string', 'null'] format="uri", pageUrl: ['string', 'null'] format="uri", amountCents: integer, taxCents: integer, chargedCents: integer}  Invoice link
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTopupStatement

```text
GET /v1/balance/top-ups/{topupId}/statement
Security  bearerAuth
Deprecated  true
Get a top-up invoice (alias)
Alias of getTopupInvoice, kept for clients written against its first name.
Source  zernio-python/openapi.yaml:47335
path topupId  string
200  application/json {url: string format="uri", format: string enum=["pdf", "page"], pdfUrl: ['string', 'null'] format="uri", pageUrl: ['string', 'null'] format="uri", amountCents: integer, taxCents: integer, chargedCents: integer}  Invoice link
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## confirmTopup

```text
POST /v1/balance/top-ups/{topupId}/confirm
Security  bearerAuth
Confirm a top-up
Call after 3D Secure. Reads the payment from Stripe, then:
Source  zernio-python/openapi.yaml:47383
path topupId  string
200  application/json TreasuryTopup  The top-up after confirming
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## cancelTopup

```text
POST /v1/balance/top-ups/{topupId}/cancel
Security  bearerAuth
Cancel a top-up
Ends the payment of a pending top-up (3D Secure left unfinished), so it stops counting toward `pendingTopupCents`, and returns it as `expired`.
Source  zernio-python/openapi.yaml:47417
path topupId  string
200  application/json TreasuryTopup  The top-up after cancelling
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The top-up is a creator payout payment (code `invalid_resource_state`); cancel it from its campaign.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listPayees

```text
GET /v1/payees
Security  bearerAuth
List payees
Payees you can transfer to. A payee can receive transfers once `payoutsEnabled` is true. A profile-scoped key answers 403.
Source  zernio-python/openapi.yaml:47456
200  application/json {payees?: array of TreasuryPayee}  Payees
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createPayeeOnboardingLink

```text
POST /v1/payees/{payeeId}/onboarding-link
Security  bearerAuth
Create a payee onboarding link
Returns a Stripe-hosted link where the payee completes identity and bank details so they can receive payouts.
Source  zernio-python/openapi.yaml:47479
path payeeId  string
200  application/json {url?: string format="uri", expiresAt?: string format="date-time"}  Onboarding link
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The payee has already submitted their payout details (code `invalid_resource_state`). Only the payee can change them.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createTransfer

```text
POST /v1/transfers
Security  bearerAuth
Deprecated  true
Create a transfer (removed)
Removed on 2026-11-06: the balance no longer pays creators. Every call answers 410.
Source  zernio-python/openapi.yaml:47520
header Idempotency-Key?  string maxLength=255
body  application/json {payeeId: string minLength=24 maxLength=24, amountCents: integer minimum=1, reference?: {type: string, id: string}}
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
410    Transfers from the balance are no longer available (code `invalid_resource_state`). Pay creators with `POST /v1/creator-campaigns/{campaignId}/payout-batches`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listTransfers

```text
GET /v1/transfers
Security  bearerAuth
List transfers
Source  zernio-python/openapi.yaml:47560
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {transfers?: array of TreasuryTransfer}  Transfers, newest first
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTransfer

```text
GET /v1/transfers/{transferId}
Security  bearerAuth
Get a transfer
Source  zernio-python/openapi.yaml:47591
path transferId  string
200  application/json TreasuryTransfer  Transfer
400  BadRequest  Invalid request
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPayoutBatch

```text
GET /v1/payout-batches/{batchId}
Security  bearerAuth
Get a payout batch
One payout batch with its status and each creator's item. Poll it after the card payment to see when every creator is paid.
Source  zernio-python/openapi.yaml:48491
path batchId  string
200  application/json {batch: PayoutBatch}  The payout batch.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No payout batch with this id in a campaign you can see.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## confirmPayoutBatch

```text
POST /v1/payout-batches/{batchId}/confirm
Security  bearerAuth
Confirm a payout batch payment
Call after 3D Secure. Reads the batch's payment from Stripe, then:
Source  zernio-python/openapi.yaml:48526
path batchId  string
200  application/json {batch: PayoutBatch}  The payout batch after confirming.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## cancelPayoutBatch

```text
POST /v1/payout-batches/{batchId}/cancel
Security  bearerAuth
Cancel an unpaid payout batch
Ends the payment of a batch that is still `awaiting_payment` (3D Secure left unfinished) and makes every amount payable again right away.
Source  zernio-python/openapi.yaml:48565
path batchId  string
200  application/json {batch: PayoutBatch}  The payout batch after the cancel.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
404    No payout batch with this id in a campaign you can see.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listPaymentMethods

```text
GET /v1/billing/payment-methods
Security  bearerAuth
List saved cards
The billing owner's saved cards (and Stripe Link wallets), the default first: the cards top-ups, auto top-ups and bills are charged to. The same list as the dashboard's Billing page.
Source  zernio-python/openapi.yaml:51641
200  application/json {paymentMethods: array of {id: string, brand: string, last4: ['string', 'null'], expMonth: ['integer', 'null'], expYear: ['integer', 'null'], linkEmail?: ['string', 'null'], isDefault: boolean, payerWallet?: boolean}}  Saved cards, default first
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createPaymentMethodSetupLink

```text
POST /v1/billing/payment-methods/setup-link
Security  bearerAuth
Get a link to add a card
Opens a Stripe-hosted page where a person saves a card on the billing owner's account. Charges nothing. Hand `url` to the person: an agent or script must never fill in a card form itself, and Stripe may ask a person on that page to prove they are human.
Source  zernio-python/openapi.yaml:51684
body?  application/json {makeDefault?: boolean default=true, successUrl?: string maxLength=2048 format="uri", cancelUrl?: string maxLength=2048 format="uri"}
201  application/json {url: string format="uri", sessionId: string, expiresAt: string format="date-time", makeDefault: boolean}  The link to hand to a person
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
409    Code `plan_managed_manually`: the plan is managed by the Zernio team.
429  PaymentAttemptsLimited  Code `payment_attempts_limited`: five card payments of the billing owner (top-ups, auto top-ups, payout batches paid by card, cards that failed to save) were declined within 24 hours, so new card payments are refused without reaching the bank until 24 hours after the fifth decline. Nothing was charged.
```

## getPaymentMethodSetupLink

```text
GET /v1/billing/payment-methods/setup-link/{sessionId}
Security  bearerAuth
Get where a card link stands
Where a link from `POST /v1/billing/payment-methods/setup-link` stands.
Source  zernio-python/openapi.yaml:51750
path sessionId  string
200  application/json {sessionId: string, status: string enum=["open", "complete", "expired"], expiresAt: string format="date-time", paymentMethodId: ['string', 'null'], verification: {required: boolean, amountCents: integer}}  Where the link stands
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MoneyForbidden  Refused (`insufficient_permissions`). One of:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Tracking links](78-tracking-links.md)

Next · [Version 1 · Twitter Engagement](80-twitter-engagement.md)
