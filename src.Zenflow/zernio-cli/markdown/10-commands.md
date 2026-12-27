# Commands · metrics:query-google-ads to queues:delete-queue

This command reference maps version 2 operations to their arguments and remote routes. The generated definitions supply the spellings. A question mark means optional in the operation definition. The parser requires positionals and mandatory query flags. A required body field can also come from the whole body.

**Key insight** A flag can populate a header, a query or a body. Inspect its location before translating a command into a client call.


```mermaid
flowchart TD
    N0_0["Command"] --> N0_1["Positional arguments and flags"] --> N0_2["Operation name"]
```


```mermaid
flowchart TD
    N0_0["Parsed options"] --> N0_1["Header query and body"] --> N0_2["Remote route"]
```

## metrics:query-google-ads

```text
POST /v2/metrics/platform-queries/google-ads
queryGoogleAds
Run a Google Ads Query Language search on one customer and get Google's rows unchanged
zernio-cli/src/commands/operations.gen.ts:726
--accountId  string in body The Zernio id of the connected Google Ads account.
--adAccountId?  string in body The Google Ads customer to query. Defaults to the connection's own customer.
--query  string in body A GAQL SELECT statement, up to 10,000 characters. Read only.
--cursor?  string in body The pagination.nextCursor of the previous page, unchanged.
Raw body flag --body
Paged result  --all
```

## metrics:query-google-analytics

```text
POST /v2/metrics/platform-queries/google-analytics
queryGoogleAnalytics
Run a GA4 standard or realtime report on one property and get Google's rows unchanged
zernio-cli/src/commands/operations.gen.ts:727
--reportType?  string in body A GA4 report over date ranges, paged with a cursor.
--accountId?  string in body The Zernio id of the connected Google Analytics property.
--dimensions?  string-array in body GA4 dimension names, up to 9.
--metrics?  string-array in body GA4 metric names, 1 to 10.
--dimensionFilter?  json in body A GA4 FilterExpression on dimensions, sent to Google unchanged.
--metricFilter?  json in body A GA4 FilterExpression on metrics, sent to Google unchanged.
--orderBys?  json in body GA4 OrderBy objects, up to 10.
--limit?  number in body Rows per page, up to 10,000. Defaults to 10,000.
--dateRanges?  json in body Up to 4 GA4 date ranges of at most 366 days each. Defaults to the 28 days ending yesterday.
--keepEmptyRows?  boolean in body Keep rows whose metrics are all 0.
--currencyCode?  string in body ISO 4217 code for money metrics.
--cursor?  string in body The pagination.nextCursor of the previous page, unchanged.
--minuteRanges?  json in body Up to 2 GA4 minute ranges. Defaults to the last 30 minutes.
Raw body flag --body
Paged result  --all
```

## metrics:query-meta-ads

```text
POST /v2/metrics/platform-queries/meta-ads
queryMetaAds
Run a Meta Marketing API insights query on one ad account and get Meta's rows unchanged
zernio-cli/src/commands/operations.gen.ts:728
--accountId  string in body The Zernio id of the connected Meta ads account.
--adAccountId  string in body The Meta ad account, act_<n>. Read its campaigns, ad sets or ads with level and filtering.
--level?  string in body The level of each row. Defaults to the ad account.
--fields?  string-array in body Meta insights fields, such as spend or impressions, up to 100.
--breakdowns?  string-array in body Meta breakdowns, up to 5.
--actionBreakdowns?  string-array in body An empty array asks Meta for no action breakdown at all.
--actionAttributionWindows?  string-array in body Meta attribution windows, such as 7d_click or 1d_view.
--actionReportTime?  string in body impression, conversion or mixed.
--useUnifiedAttributionSetting?  boolean in body Use each ad set's own attribution setting.
--filtering?  json in body Meta filters of field, operator and value, up to 25.
--datePreset?  string in body A Meta date preset, such as last_30d. Not with fromDate and toDate.
--fromDate?  string in body First day, YYYY-MM-DD, inclusive, sent with toDate. The range is at most 366 days.
--toDate?  string in body Last day, YYYY-MM-DD, inclusive, sent with fromDate.
--timeIncrement?  json in body Days per row, 1 to 90, or monthly or all_days.
--objectId?  string in body A campaign, ad set or ad of adAccountId, by its Meta id: the query reads that object instead of the whole ad account. It must be one Zernio has synced for the ad account.
--limit?  number in body Rows per page, up to 500. Defaults to 500.
--cursor?  string in body The pagination.nextCursor of the previous page, unchanged.
Raw body flag --body
Paged result  --all
```

## metrics:query-tiktok-ads

```text
POST /v2/metrics/platform-queries/tiktok-ads
queryTikTokAds
Run a TikTok Marketing API report on one advertiser and get TikTok's rows unchanged
zernio-cli/src/commands/operations.gen.ts:729
--accountId  string in body The Zernio id of the connected TikTok ads account.
--adAccountId  string in body The numeric TikTok advertiser id.
--reportType?  string in body Defaults to BASIC.
--dataLevel  string in body The level of each row.
--dimensions  string-array in body TikTok dimensions, 1 to 4.
--metrics  string-array in body TikTok metrics, up to 100.
--filtering?  json in body TikTok filters of field, operator and value, up to 25. A filter on an entity finer than dataLevel is refused.
--fromDate  string in body First day, YYYY-MM-DD, inclusive.
--toDate  string in body Last day, YYYY-MM-DD, inclusive.
--pageSize?  number in body Rows per page, up to 1,000. Defaults to 1,000.
--cursor?  string in body The pagination.nextCursor of the previous page, unchanged.
Raw body flag --body
Paged result  --all
```

## operations:list

```text
GET /v2/operations
listOperations
Search the API operations
zernio-cli/src/commands/operations.gen.ts:730
--q?  string in query
```

## payouts:cancel-batch

```text
POST /v2/payouts/batches/{batchId}/cancel
cancelPayoutBatch
Give up on paying a payout batch and return every hold
zernio-cli/src/commands/operations.gen.ts:731
positional batchId
--idempotency-key?  string in header
```

## payouts:confirm-batch

```text
POST /v2/payouts/batches/{batchId}/confirm
confirmPayoutBatch
Credit a payout batch once its charge succeeded, after 3D Secure
zernio-cli/src/commands/operations.gen.ts:732
positional batchId
--idempotency-key?  string in header
```

## payouts:create-batch

```text
POST /v2/payouts/batches
createPayoutBatch
Pay a campaign's ready creators with one charge on the saved card
zernio-cli/src/commands/operations.gen.ts:733
--idempotency-key?  string in header
--campaignId  string in body The treasury campaign whose creators are paid.
--participantIds?  string-array in body
--excludeParticipantIds?  string-array in body
--paymentMethodId?  string in body
Raw body flag --body
```

## payouts:get-balances

```text
GET /v2/payouts/balances
getPayoutBalances
Read the ledger balances of one scope, per bucket
zernio-cli/src/commands/operations.gen.ts:734
--scopeType  string in query campaign, participant, operator, ...
--scopeId  string in query
--currency?  string in query Defaults to usd.
```

## payouts:get-batch

```text
GET /v2/payouts/batches/{batchId}
getPayoutBatch
Get a payout batch with its items and their transfers
zernio-cli/src/commands/operations.gen.ts:735
positional batchId
```

## payouts:list-batches

```text
GET /v2/payouts/batches
listPayoutBatches
List payout batches, newest first, each with its items and their transfers
zernio-cli/src/commands/operations.gen.ts:736
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--campaignId?  string in query Only this campaign's batches; without it, every campaign the key reads.
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## payouts:list-ledger-entries

```text
GET /v2/payouts/ledger-entries
listPayoutLedgerEntries
List the ledger entries behind campaign earnings, holds and payouts, newest first
zernio-cli/src/commands/operations.gen.ts:737
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--campaignId?  string in query Entries of the campaign and its participants.
--participantId?  string in query Only this participant's entries; send campaignId with it.
--scopeType?  string in query Entries touching accounts of this scope type, such as campaign, participant or operator.
--scopeId?  string in query Entries touching this scope; send scopeType with it.
--kind?  string in query
--referenceType?  string in query
--referenceId?  string in query Send referenceType with it.
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## payouts:list-payables

```text
GET /v2/payouts/payables
listPayoutPayables
List what each participant of a campaign can be paid now, highest first
zernio-cli/src/commands/operations.gen.ts:738
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--campaignId  string in query
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## payouts:preview-batch

```text
POST /v2/payouts/batch-previews
previewPayoutBatch
What paying a campaign's creators now would charge the card. Charges nothing
zernio-cli/src/commands/operations.gen.ts:739
--campaignId  string in body The treasury campaign whose creators are paid.
--participantIds?  string-array in body
--excludeParticipantIds?  string-array in body
Raw body flag --body
```

## phone-numbers:cancel-port-in

```text
DELETE /v2/phone-numbers/port-ins/{portInId}
cancelPhoneNumberPortIn
Cancel a port-in. A completed port cannot be cancelled; release the number instead
zernio-cli/src/commands/operations.gen.ts:740
positional portInId
```

## phone-numbers:check-kyc-address

```text
POST /v2/phone-numbers/kyc-address-checks
checkPhoneNumberKycAddress
Check an end customer's address with the carrier before submitting, and get the corrections it accepts
zernio-cli/src/commands/operations.gen.ts:741
--country  string in body
--street_address  string in body
--extended_address?  string in body
--locality  string in body
--administrative_area?  string in body
--postal_code  string in body
Raw body flag --body
```

## phone-numbers:check-portability

```text
POST /v2/phone-numbers/port-in-checks
checkPhoneNumberPortability
Check whether numbers can be ported to Zernio, with their line type and current carrier
zernio-cli/src/commands/operations.gen.ts:742
--phoneNumbers  string-array in body
--claims?  boolean in body Also answer a claimId for each portable number, which GET /phone-numbers/port-in-claims/{claimId} resolves.
Raw body flag --body
```

## phone-numbers:create-kyc-link

```text
POST /v2/phone-numbers/kyc-links
createPhoneNumberKycLink
A hosted KYC form for your end customer to fill in. Submitting it orders the number on your account
zernio-cli/src/commands/operations.gen.ts:743
--profileId  string in body
--country  string in body
--numberType?  string in body
--branding?  json in body
--redirectUrl?  string in body Where the end customer goes after submitting.
--areaCode?  string in body
--language?  string in body The hosted page's language. Without it, the end customer's browser decides.
--purchaseIntentId?  string in body
Raw body flag --body
```

## phone-numbers:create-port-in

```text
POST /v2/phone-numbers/port-ins
createPhoneNumberPortIn
Port numbers from your current carrier. Numbers of one country only; each carrier gets its own order
zernio-cli/src/commands/operations.gen.ts:744
--profileId?  string in body The profile for the ported numbers. Without it, the next profile with no number.
--phoneNumbers  string-array in body
--endUser  json in body
--loaDocumentId  string in body The signed letter of authorization, from POST /phone-numbers/port-in-documents with kind loa.
--invoiceDocumentId  string in body A recent invoice of the current carrier, from POST /phone-numbers/port-in-documents with kind invoice.
--focDatetimeRequested?  string in body When the port should complete (US and CA). Without it, the earliest date the carrier accepts.
--customerReference?  string in body
--portType?  string in body
--requirements?  json in body Answers to the country requirements outside US and CA, from GET /phone-numbers/port-in-requirements.
Raw body flag --body
```

## phone-numbers:create-sip-trunk

```text
POST /v2/phone-numbers/sip-trunks
createSipTrunk
Create a SIP trunk to your voice platform. The digest password is answered once. Needs usage-based billing
zernio-cli/src/commands/operations.gen.ts:745
--label  string in body
--sipHost  string in body
--sipPort?  number in body
--transport?  string in body
Raw body flag --body
```

## phone-numbers:create-stock-watch

```text
POST /v2/phone-numbers/stock-watches
createStockWatch
Be told when numbers of a sold-out country, type or area are back. The same watch twice answers the existing one
zernio-cli/src/commands/operations.gen.ts:746
--country  string in body
--numberType?  string in body
--areaCode?  string in body Needs numberType.
Raw body flag --body
```

## phone-numbers:delete-sip-trunk

```text
DELETE /v2/phone-numbers/sip-trunks/{sipTrunkId}
deleteSipTrunk
Delete a SIP trunk. Its numbers route back to Zernio
zernio-cli/src/commands/operations.gen.ts:747
positional sipTrunkId
```

## phone-numbers:delete-stock-watch

```text
DELETE /v2/phone-numbers/stock-watches/{stockWatchId}
deleteStockWatch
Stop a stock watch
zernio-cli/src/commands/operations.gen.ts:748
positional stockWatchId
```

## phone-numbers:disable-sms

```text
DELETE /v2/phone-numbers/{phoneNumberId}/sms
disablePhoneNumberSms
Turn SMS off for a number
zernio-cli/src/commands/operations.gen.ts:749
positional phoneNumberId
```

## phone-numbers:disable-voice

```text
DELETE /v2/phone-numbers/{phoneNumberId}/voice
disablePhoneNumberVoice
Turn calls off for a number. Its settings are kept for when calls are turned on again
zernio-cli/src/commands/operations.gen.ts:750
positional phoneNumberId
```

## phone-numbers:download-kyc-document

```text
GET /v2/phone-numbers/kyc-documents/{documentId}
downloadPhoneNumberKycDocument
A KYC document on file for one of your numbers, as a PDF
zernio-cli/src/commands/operations.gen.ts:751
positional documentId
```

## phone-numbers:enable-sms

```text
POST /v2/phone-numbers/{phoneNumberId}/sms
enablePhoneNumberSms
Turn SMS on for a number. Answers whether it is on now, pending at the carrier, or not possible for this number
zernio-cli/src/commands/operations.gen.ts:752
positional phoneNumberId
```

## phone-numbers:enable-voice

```text
POST /v2/phone-numbers/{phoneNumberId}/voice
enablePhoneNumberVoice
Turn calls on for a number and set where they go. Fields left out keep their current value
zernio-cli/src/commands/operations.gen.ts:753
positional phoneNumberId
--forwardTo?  string in body tel:+E164, sip: or wss://. An empty string clears it; leaving it out keeps the current one.
--ringInBrowser?  boolean in body
--recordingEnabled?  boolean in body
--transcriptionEnabled?  boolean in body
--transcriptionLanguage?  string in body
--voicemailEnabled?  boolean in body
--voicemailGreeting?  string in body
--businessHoursEnabled?  boolean in body
--businessHoursTimezone?  string in body IANA time zone, such as Europe/Madrid.
--businessHours?  json in body
--blockedCallers?  string-array in body Replaces the list. National numbers are read in the country of this number.
--forwardCallerId?  string in body
--ivrEnabled?  boolean in body
--ivrPrompt?  string in body
--ivrOptions?  json in body
Raw body flag --body
```

## phone-numbers:get

```text
GET /v2/phone-numbers/{phoneNumberId}
getPhoneNumber
A phone number you bought or ported in, released ones included
zernio-cli/src/commands/operations.gen.ts:754
positional phoneNumberId
```

## phone-numbers:get-availability

```text
GET /v2/phone-numbers/availability
getPhoneNumberAvailability
Stock, areas and address rules for a country and number type before buying, as last counted
zernio-cli/src/commands/operations.gen.ts:755
--country  string in query ISO 3166-1 alpha-2 country code.
--numberType?  string in query
--sms?  boolean in query Only numbers that can also send SMS.
```

## phone-numbers:get-claim

```text
GET /v2/phone-numbers/claims/{claimId}
getPhoneNumberClaim
The number, country, price and area a number link from the public search points at
zernio-cli/src/commands/operations.gen.ts:756
positional claimId
```

## phone-numbers:get-kyc-form

```text
GET /v2/phone-numbers/kyc-form
getPhoneNumberKycForm
What the end customer must provide before a number in a regulated country can be ordered, and the verifications it can …
zernio-cli/src/commands/operations.gen.ts:757
--country  string in query ISO country code.
--numberType?  string in query Without it, the country's default type.
--profileId?  string in query Only list verifications held by this profile's numbers. A key limited to some profiles must pass it to see any.
```

## phone-numbers:get-port-in-claim

```text
GET /v2/phone-numbers/port-in-claims/{claimId}
getPhoneNumberPortInClaim
The number a porting link from the public checker points at
zernio-cli/src/commands/operations.gen.ts:758
positional claimId
```

## phone-numbers:get-port-in-country-requirements

```text
GET /v2/phone-numbers/port-in-requirements
getPhoneNumberPortInCountryRequirements
What a port from a country needs before it is submitted. US and CA need nothing extra
zernio-cli/src/commands/operations.gen.ts:759
--country  string in query
--numberType?  string in query
```

## phone-numbers:get-port-in-requirements

```text
GET /v2/phone-numbers/port-ins/{portInId}/requirements
getPhoneNumberPortInRequirements
What a port-in still needs, read live from the carrier, with which requirements are filled
zernio-cli/src/commands/operations.gen.ts:760
positional portInId
```

## phone-numbers:get-remediation

```text
GET /v2/phone-numbers/{phoneNumberId}/remediation
getPhoneNumberRemediation
What the carrier reviewer sent back about a regulated number: the flagged fields, the answers on file and the reviewer …
zernio-cli/src/commands/operations.gen.ts:761
positional phoneNumberId
```

## phone-numbers:get-sip-trunk

```text
GET /v2/phone-numbers/sip-trunks/{sipTrunkId}
getSipTrunk
A SIP trunk and the numbers it routes
zernio-cli/src/commands/operations.gen.ts:762
positional sipTrunkId
```

## phone-numbers:get-voice

```text
GET /v2/phone-numbers/{phoneNumberId}/voice
getPhoneNumberVoice
Whether calls are on for a number, and where they go: forward, recording, voicemail, hours, menu and blocked callers
zernio-cli/src/commands/operations.gen.ts:763
positional phoneNumberId
```

## phone-numbers:list

```text
GET /v2/phone-numbers
listPhoneNumbers
The phone numbers you bought or ported in, newest first. Released numbers are left out unless you filter by that status
zernio-cli/src/commands/operations.gen.ts:764
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--status?  string in query
--profileId?  string in query Only the numbers on this profile.
Paged result  --all
```

## phone-numbers:list-countries

```text
GET /v2/phone-numbers/countries
listPhoneNumberCountries
The countries you can buy numbers in, with each number type, its price, documents and stock
zernio-cli/src/commands/operations.gen.ts:765
```

## phone-numbers:list-port-ins

```text
GET /v2/phone-numbers/port-ins
listPhoneNumberPortIns
Your port-in orders, newest first (the last 50), with their carrier status, completion date and refusal reason
zernio-cli/src/commands/operations.gen.ts:766
```

## phone-numbers:list-sip-trunks

```text
GET /v2/phone-numbers/sip-trunks
listSipTrunks
Your SIP trunks with how many numbers each routes, and whether SIP trunking is on for the account
zernio-cli/src/commands/operations.gen.ts:767
```

## phone-numbers:list-stock-watches

```text
GET /v2/phone-numbers/stock-watches
listStockWatches
The sold-out countries, types and areas you asked to be told about when numbers come back
zernio-cli/src/commands/operations.gen.ts:768
```

## phone-numbers:purchase

```text
POST /v2/phone-numbers
purchasePhoneNumber
Buy a phone number, billed on usage. Numbers in countries that need documents answer documents_required instead of bein…
zernio-cli/src/commands/operations.gen.ts:769
--idempotency-key?  string in header
--profileId  string in body The profile the number is for. A profile that already has a WhatsApp number gets the next free one.
--country?  string in body ISO 3166-1 alpha-2. Defaults to US.
--numberType?  string in body
--areaCode?  string in body Only a number in this area code; answers 409 when it has none.
--phoneNumber?  string in body A number from GET /v2/phone-numbers/search, in E.164; answers 409 when it is gone.
--connectWhatsApp?  boolean in body Connect WhatsApp on the number once bought. Defaults to true; false buys it for calls and SMS.
--whatsAppLater?  boolean in body With connectWhatsApp false: you will connect WhatsApp later, so a number WhatsApp refuses is swapped at purchase.
--sms?  boolean in body Buy from numbers that can send SMS.
--allowMultiple?  boolean in body Confirms a second purchase within 10 minutes of the last one, which answers 409 otherwise.
Raw body flag --body
```

## phone-numbers:release

```text
DELETE /v2/phone-numbers/{phoneNumberId}
releasePhoneNumber
Release a number: it leaves the carrier and WhatsApp and stops billing from next month. Cannot be undone
zernio-cli/src/commands/operations.gen.ts:770
positional phoneNumberId
```

## phone-numbers:request-whatsapp-code

```text
POST /v2/phone-numbers/{phoneNumberId}/whatsapp/verification-code
requestPhoneNumberWhatsAppCode
Start or restart WhatsApp verification of a number bought from Zernio. Meta sends the code to the number and Zernio cap…
zernio-cli/src/commands/operations.gen.ts:771
positional phoneNumberId
--method?  string in body How Meta sends the code. Without it, SMS when the number can receive it, else a voice call.
Raw body flag --body
```

## phone-numbers:respond-to-remediation

```text
POST /v2/phone-numbers/{phoneNumberId}/remediation/responses
respondToPhoneNumberRemediation
Answer the carrier reviewer with corrections, a message, or both. Corrections resubmit the number and the others on the…
zernio-cli/src/commands/operations.gen.ts:772
positional phoneNumberId
--values?  json in body Corrected text and date answers, keyed by requirementId.
--documents?  json in body Replacement documents, from POST /phone-numbers/kyc-documents.
--address?  json in body
--addresses?  json in body
--entityType?  string in body
--endUserFirstName?  string in body
--endUserLastName?  string in body
--message?  string in body A message to the carrier's reviewer.
--attachments?  json in body Files for the reviewer, at public https URLs.
--bypassDocReview?  boolean in body Resubmit even when the document review flags the new documents.
Raw body flag --body
```

## phone-numbers:reuse-sms-registration

```text
POST /v2/phone-numbers/{phoneNumberId}/sms/registration
reusePhoneNumberSmsRegistration
Add a US number to your approved SMS registration (10DLC campaign) instead of registering again. Turn SMS on first
zernio-cli/src/commands/operations.gen.ts:773
positional phoneNumberId
--registrationId?  string in body Which registration. Without it, the most recent one that can take the number.
Raw body flag --body
```

## phone-numbers:review-kyc

```text
POST /v2/phone-numbers/kyc-reviews
reviewPhoneNumberKyc
Review the KYC values and documents before submitting, and get what the carrier is likely to refuse. Can take up to a m…
zernio-cli/src/commands/operations.gen.ts:774
--country  string in body
--numberType  string in body
--values?  json in body
--address?  json in body
--docs  json in body
--areaCode?  string in body
--sms?  boolean in body
Raw body flag --body
```

## phone-numbers:rotate-sip-trunk-credentials

```text
POST /v2/phone-numbers/sip-trunks/{sipTrunkId}/credentials
rotateSipTrunkCredentials
Replace the digest password of a SIP trunk. The old one stops working at once and the new one is answered once
zernio-cli/src/commands/operations.gen.ts:775
positional sipTrunkId
```

## phone-numbers:search

```text
GET /v2/phone-numbers/search
searchPhoneNumbers
Numbers you can buy now, searched live by area code, city or digits
zernio-cli/src/commands/operations.gen.ts:776
--country?  string in query Defaults to US.
--numberType?  string in query Defaults to the country's default type.
--areaCode?  string in query
--locality?  string in query A city; searched by its area codes.
--contains?  string in query
--sms?  boolean in query Only numbers that can also send SMS.
--limit?  number in query
```

## phone-numbers:submit-kyc

```text
POST /v2/phone-numbers/kyc-submissions
submitPhoneNumberKyc
Submit the KYC of a regulated country and order the numbers. They wait in carrier review, usually 1 to 3 days, or activ…
zernio-cli/src/commands/operations.gen.ts:777
--idempotency-key?  string in header
--profileId  string in body The profile of the first number.
--country  string in body
--numberType?  string in body
--values?  json in body Text and date answers, keyed by requirementId.
--documents?  json in body
--address?  json in body
--addresses?  json in body
--entityType?  string in body
--endUserFirstName?  string in body
--endUserLastName?  string in body
--reuse?  boolean in body Reuse a verification the form listed in reusable instead of the answers.
--reuseOptionId?  string in body Which reusable option, from reusable.options[].id. Without it, the approved default.
--areaCode?  string in body Only a number in this area code.
--phoneNumber?  string in body A number from GET /phone-numbers/search, in E.164.
--preOrder?  boolean in body With areaCode: order the area even when it is sold out, filled when stock arrives.
--quantity?  number in body Up to 5 numbers on one verification, each on its own profile.
--connectWhatsApp?  boolean in body Connect WhatsApp once the number is approved. Defaults to true.
--whatsAppLater?  boolean in body With connectWhatsApp false: you will connect WhatsApp later, so a number WhatsApp refuses is swapped.
--sms?  boolean in body Turn SMS on when the number activates.
--purchaseIntentId?  string in body The Idempotency-Key of the POST /phone-numbers that answered documents_required, to keep its choices.
--reviewAdvisories?  json in body What POST /phone-numbers/kyc-reviews answered, kept with the submission.
Raw body flag --body
```

## phone-numbers:update

```text
PATCH /v2/phone-numbers/{phoneNumberId}
updatePhoneNumber
Move a number to another profile (its telephony and WhatsApp accounts move with it), or attach it to a SIP trunk or det…
zernio-cli/src/commands/operations.gen.ts:778
positional phoneNumberId
--profileId?  string in body The profile to move the number to. You need access to both profiles.
--sipTrunkId?  string in body A SIP trunk of yours to route the number to, or null to route it back to Zernio. Needs usage-based billing.
Raw body flag --body
```

## phone-numbers:upload-kyc-document

```text
POST /v2/phone-numbers/kyc-documents
uploadPhoneNumberKycDocument
Store a KYC document (a PDF, JPEG or PNG under 20 MB at a public https URL, or the two sides of an ID) and get its id f…
zernio-cli/src/commands/operations.gen.ts:779
--url?  string in body Where the document is, for example a file uploaded with POST /media/uploads.
--frontUrl?  string in body
--backUrl?  string in body The two sides of an ID, merged into one PDF.
Raw body flag --body
```

## phone-numbers:upload-port-in-document

```text
POST /v2/phone-numbers/port-in-documents
uploadPhoneNumberPortInDocument
Store a port-in document from a public https URL and get its id for the port-in
zernio-cli/src/commands/operations.gen.ts:780
--url  string in body A PDF, JPEG or PNG under 10 MB at a public https URL.
--kind?  string in body loa and invoice go to the porting order; document answers a country requirement.
Raw body flag --body
```

## posts:create

```text
POST /v2/posts
createPost
Create a post
zernio-cli/src/commands/operations.gen.ts:781
--idempotency-key?  string in header
--content?  string in body
--title?  string in body
--mediaItems?  json in body
--platforms?  json in body
--scheduledFor?  string in body ISO 8601 with Z or an offset, or a local date and time without one (YYYY-MM-DDTHH:mm or YYYY-MM-DDTHH:mm:ss), read in timezone: the one sent; else, on create, the profile's timezone (the queue's profile, or the one the accounts' profiles s…
--publishNow?  boolean in body
--isDraft?  boolean in body
--requiresApproval?  boolean in body
--timezone?  string in body
--visibility?  string in body
--tags?  string-array in body
--hashtags?  string-array in body
--mentions?  string-array in body
--metadata?  json in body
--recycling?  json in body
--queuedFromProfile?  string in body
--queueId?  string in body
--profileId?  string in body
--externalId?  string in body
Raw body flag --body
Job operation  --wait
```

## posts:create-job

```text
POST /v2/post-jobs
createPostJob
Import posts from a CSV, delete posts, or reshuffle a queue
zernio-cli/src/commands/operations.gen.ts:782
--idempotency-key?  string in header
--type?  string in body
--csv?  string in body
--postIds?  string-array in body
--filters?  json in body The filters GET /v2/posts accepts: with accountId or profileId and a status, send fromDate and toDate at most 31 days apart.
--profileId?  string in body
--queueId?  string in body
Raw body flag --body
Job operation  --wait
```

## posts:create-platform-deletion

```text
POST /v2/posts/{postId}/platform-deletions
createPostPlatformDeletion
Delete a published post from one platform
zernio-cli/src/commands/operations.gen.ts:783
positional postId
--idempotency-key?  string in header
--platform  string in body
--accountId?  string in body
Raw body flag --body
Job operation  --wait
```

## posts:create-youtube-video-edit

```text
POST /v2/accounts/{accountId}/youtube-videos/{videoId}/edits
createYouTubeVideoEdit
Edit a YouTube video of the account, including one not published with Zernio
zernio-cli/src/commands/operations.gen.ts:784
positional accountId
positional videoId
--idempotency-key?  string in header
--content?  string in body
--platformOptions?  json in body
Raw body flag --body
Job operation  --wait
```

## posts:delete

```text
DELETE /v2/posts/{postId}
deletePost
Delete a post that is not published
zernio-cli/src/commands/operations.gen.ts:785
positional postId
```

## posts:delete-pin

```text
DELETE /v2/posts/{postId}/pin
deletePostPin
Unpin a published post from its Facebook Page
zernio-cli/src/commands/operations.gen.ts:786
positional postId
--platform  string in query
--accountId?  string in query
```

## posts:delete-recycling

```text
DELETE /v2/posts/{postId}/recycling
deletePostRecycling
Stop recycling a post
zernio-cli/src/commands/operations.gen.ts:787
positional postId
Job operation  --wait
```

## posts:edit

```text
POST /v2/posts/{postId}/edits
createPostEdit
Edit a published post on its platform
zernio-cli/src/commands/operations.gen.ts:788
positional postId
--idempotency-key?  string in header
--platform?  string in body
--accountId?  string in body
--content?  string in body
--platformOptions?  json in body
Raw body flag --body
Job operation  --wait
```

## posts:get

```text
GET /v2/posts/{postId}
getPost
Get a post
zernio-cli/src/commands/operations.gen.ts:789
positional postId
--include?  string in query
```

## posts:list

```text
GET /v2/posts
listPosts
List posts
zernio-cli/src/commands/operations.gen.ts:790
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--status?  string in query With accountId or profileId, also send fromDate and toDate at most 31 days apart.
--profileId?  string in query
--accountId?  string in query
--fromDate?  string in query
--toDate?  string in query
--externalId?  string in query Takes status, fromDate and toDate with the scheduled sorts, and no accountId or profileId.
--sort?  string in query created-desc and created-asc list every post of the team and take no other filter. Filters use the scheduled sorts.
--include?  string in query Comma-separated fields to add to each post, and total for pagination.total.
Paged result  --all
```

## posts:pin

```text
POST /v2/posts/{postId}/pin
createPostPin
Pin a published post to the top of its Facebook Page
zernio-cli/src/commands/operations.gen.ts:791
positional postId
--platform  string in body
--accountId?  string in body
Raw body flag --body
```

## posts:retry

```text
POST /v2/posts/{postId}/retries
createPostRetry
Retry the failed platforms of a post
zernio-cli/src/commands/operations.gen.ts:792
positional postId
--platforms?  json in body
Raw body flag --body
Job operation  --wait
```

## posts:review

```text
POST /v2/posts/{postId}/reviews
createPostReview
Approve or reject a post waiting for approval
zernio-cli/src/commands/operations.gen.ts:793
positional postId
--decision  string in body
--comment?  string in body
Raw body flag --body
Job operation  --wait
```

## posts:update

```text
PATCH /v2/posts/{postId}
updatePost
Update a post
zernio-cli/src/commands/operations.gen.ts:794
positional postId
--content?  string in body
--title?  string in body
--mediaItems?  json in body
--platforms?  json in body
--scheduledFor?  json in body
--publishNow?  boolean in body
--isDraft?  boolean in body
--requiresApproval?  boolean in body
--timezone?  string in body
--visibility?  string in body
--tags?  string-array in body
--hashtags?  string-array in body
--mentions?  string-array in body
--metadata?  json in body
--queuedFromProfile?  string in body
--queueId?  string in body
--recycling?  json in body
--externalId?  json in body
Raw body flag --body
Job operation  --wait
```

## posts:update-comment-settings

```text
PATCH /v2/posts/{postId}/comment-settings
updatePostCommentSettings
Turn comments on or off on a published Instagram post
zernio-cli/src/commands/operations.gen.ts:795
positional postId
--platform  string in body
--accountId?  string in body
--enabled  boolean in body
Raw body flag --body
```

## posts:update-recycling

```text
PATCH /v2/posts/{postId}/recycling
updatePostRecycling
Change how a post recycles, in any status
zernio-cli/src/commands/operations.gen.ts:796
positional postId
--enabled?  boolean in body
--gap?  number in body
--gapFreq?  string in body
--startDate?  string in body
--expireCount?  json in body
--expireDate?  json in body
--contentVariations?  string-array in body
Raw body flag --body
Job operation  --wait
```

## posts:validate

```text
POST /v2/posts/validations
validatePost
Check a post for each of its destinations without creating it
zernio-cli/src/commands/operations.gen.ts:797
--content?  string in body
--title?  string in body
--mediaItems?  json in body
--platforms?  json in body
--scheduledFor?  string in body ISO 8601 with Z or an offset, or a local date and time without one (YYYY-MM-DDTHH:mm or YYYY-MM-DDTHH:mm:ss), read in timezone: the one sent; else, on create, the profile's timezone (the queue's profile, or the one the accounts' profiles s…
--publishNow?  boolean in body
--isDraft?  boolean in body
--requiresApproval?  boolean in body
--timezone?  string in body
--visibility?  string in body
--tags?  string-array in body
--hashtags?  string-array in body
--mentions?  string-array in body
--metadata?  json in body
--recycling?  json in body
--queuedFromProfile?  string in body
--queueId?  string in body
--profileId?  string in body
--externalId?  string in body
Raw body flag --body
```

## posts:validate-job

```text
POST /v2/post-jobs/validations
validatePostJob
Check a CSV of posts without creating any
zernio-cli/src/commands/operations.gen.ts:798
--csv  string in body
Raw body flag --body
```

## profiles:create

```text
POST /v2/profiles
createProfile
Create a profile
zernio-cli/src/commands/operations.gen.ts:799
--idempotency-key?  string in header
--name  string in body
--description?  string in body
--color?  string in body
--timezone?  string in body
--externalId?  string in body
--contentRetention?  string in body
--maxOutboundCallsPerHour?  json in body
--maxDailyCallSpendUsd?  json in body
--maxForwardedMinutesPerDay?  json in body
Raw body flag --body
```

## profiles:delete

```text
DELETE /v2/profiles/{profileId}
deleteProfile
Delete a profile with no connected accounts
zernio-cli/src/commands/operations.gen.ts:800
positional profileId
--idempotency-key?  string in header
Job operation  --wait
```

## profiles:get

```text
GET /v2/profiles/{profileId}
getProfile
Get a profile
zernio-cli/src/commands/operations.gen.ts:801
positional profileId
```

## profiles:list

```text
GET /v2/profiles
listProfiles
List profiles
zernio-cli/src/commands/operations.gen.ts:802
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--name?  string in query
--externalId?  string in query
--includeOverLimit?  boolean in query Also list the profiles past the plan limit (the oldest fill the plan first), each with isOverLimit.
Paged result  --all
```

## profiles:update

```text
PATCH /v2/profiles/{profileId}
updateProfile
Update a profile
zernio-cli/src/commands/operations.gen.ts:803
positional profileId
--name?  string in body
--description?  string in body
--color?  string in body
--timezone?  string in body
--externalId?  json in body
--isDefault?  boolean in body
--contentRetention?  string in body
--maxOutboundCallsPerHour?  json in body
--maxDailyCallSpendUsd?  json in body
--maxForwardedMinutesPerDay?  json in body
Raw body flag --body
```

## queues:create

```text
POST /v2/profiles/{profileId}/queues
createQueue
Create a queue
zernio-cli/src/commands/operations.gen.ts:804
positional profileId
--idempotency-key?  string in header
--name  string in body
--description?  json in body
--timezone  string in body
--slots  json in body
--active?  boolean in body
Raw body flag --body
```

## queues:delete-queue

```text
DELETE /v2/profiles/{profileId}/queues/{queueId}
deleteQueue
Delete a queue, keeping its posts at their times
zernio-cli/src/commands/operations.gen.ts:805
positional profileId
positional queueId
--idempotency-key?  string in header
Job operation  --wait
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · email:update-thread to metrics:get-tracking](09-commands.md)

Next · [Commands · queues:delete-queues to tracking:get-tag-diagnostics](11-commands.md)
