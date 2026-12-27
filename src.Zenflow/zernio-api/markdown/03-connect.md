# Version 1 · Connect

The Connect group contains 128 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Connect operation"]
```


```mermaid
flowchart TD
    N0_0["createPlatformInvite"] --> N0_1["Success 200"]
    N1_0["Other responses for createPlatformInvite"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## createPlatformInvite

```text
POST /v1/platform-invites
Security  bearerAuth
Create a connect link
Create a single-use link that lets someone else connect their account to one of your profiles, without a Zernio login.
Source  zernio-python/openapi.yaml:59077
body  application/json {profileId: string, platform: string enum=["facebook", "instagram", "linkedin", "twitter", "threads", "tiktok", "youtube", "pinterest", "reddit", "bluesky", "snapchat", "googlebusiness"], accountId?: string, loginMethod?: string enum=["instagram_login", "facebook_login"], expiresInDays?: integer default=7 minimum=1 maximum=30}
200  application/json {invite?: {_id?: string, platform?: string, loginMethod?: ['string', 'null'] enum=["instagram_login", "facebook_login", null], accountId?: ['string', 'null'], expiresAt?: string format="date-time", inviteUrl?: string format="uri"}}  Connect link created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## getConnectUrl

```text
GET /v1/connect/{platform}
Security  bearerAuth
Get OAuth connect URL
Initiate an OAuth connection flow. Returns an authUrl to redirect the user to.
Source  zernio-python/openapi.yaml:59150
path platform  string enum=["facebook", "instagram", "linkedin", "twitter", "tiktok", "youtube", "threads", "reddit", "pinterest", "bluesky", "googlebusiness", "googlechat", "telegram", "snapchat", "discord", "slack", "whatsapp", "google", "microsoft"]
query profileId  string
query reconnectAccountId?  string
query oauthAppId?  string
query purpose?  string enum=["notifications"]
query expectedPlatformUserId?  string maxLength=100
query expectedUsername?  string maxLength=100
query expectedPhoneNumber?  string
query forceReauth?  boolean default=false
query allowNoLocation?  boolean default=false
query redirect_url?  string format="uri"
query scopes?  string
query loginHint?  string format="email"
query headless?  boolean default=false
query loginMethod?  string enum=["instagram_login", "facebook_login"] default="instagram_login"
query onboarding?  string enum=["api", "business_app"]
query signup?  string enum=["hosted"]
query brandName?  string minLength=1 maxLength=60
query primaryColor?  string
query welcome?  boolean
query welcomeTheme?  string maxLength=4000
query logoUrl?  string maxLength=2048 format="uri"
query language?  string enum=["en", "es", "pt-BR"]
query handoff?  boolean default=false
200  application/json {authUrl?: string format="uri", state?: string, handoff?: ConnectHandoffLink}  OAuth authorization URL to redirect user to
400    Missing/invalid parameters (e.g., invalid profileId format, a non-absolute redirect_url, or a redirect_url too long for X's 500-character state)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    No access to profile, BYOK required for AppSumo X, or Snapchat closed beta (code PLATFORM_BETA_RESTRICTED)
404    Profile not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## handleOAuthCallback

```text
POST /v1/connect/{platform}
Security  bearerAuth
Complete OAuth callback
Exchange the OAuth authorization code for tokens and connect the account to the specified profile.
Source  zernio-python/openapi.yaml:59597
path platform  string enum=["instagram", "twitter", "threads", "linkedin", "youtube", "tiktok", "reddit", "pinterest", "google", "googlechat", "microsoft"]
body  application/json {code: string, state: string, profileId: string}
200    Account connected
400    Invalid params, the platform requires choosing a destination (code: platform_requires_destination), or an X state without the verifier or with an invalid or expired signature (code: invalid_field_value, param: state)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    No access to the profile, or BYOK required for AppSumo X.
404    Profile not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Internal error while connecting the account
502    The platform rejected the token exchange (type: platform_error; an upstream 4xx status is forwarded instead of 502)
503    Connections for this platform are temporarily disabled (code: platform_disabled)
```

## connectAds

```text
GET /v1/connect/{platform}/ads
Security  bearerAuth
Connect ads for a platform
Starts connecting a platform's ads account, giving you a dedicated ads connection to manage campaigns without touching posting accounts. It creates a dedicated ads SocialAccount for the specified platform.
Source  zernio-python/openapi.yaml:59641
query identityProvider?  string enum=["microsoft", "google"] default="microsoft"
query loginMode?  string enum=["classic", "business"] default="classic"
query permissionLevel?  string enum=["full", "advertise"] default="full"
query scopes?  string enum=["ads", "ads_read", "ads_only"]
query pageId?  string
path platform  string enum=["facebook", "instagram", "linkedin", "tiktok", "twitter", "pinterest", "googleads", "redditads", "microsoftads", "snapchatads"]
query profileId  string
query accountId?  string
query redirect_url?  string format="uri"
query headless?  boolean default=false
query force?  boolean default=false
query rebind?  boolean default=false
query adAccountId?  string
query adAccountIds?  array of string
query welcome?  boolean
query brandName?  string minLength=1 maxLength=60
query logoUrl?  string maxLength=2048 format="uri"
query primaryColor?  string
query welcomeTheme?  string maxLength=4000
200  application/json oneOf({alreadyConnected?: boolean, accountId?: string, platform?: string, username?: string, displayName?: string, tokenType?: string enum=["system-user"], scopedAdAccountIds?: array of string}, {authUrl?: string format="uri", state?: string})  Either an OAuth URL to redirect to, or confirmation that ads are already connected
400    Platform doesn't support ads, missing accountId for X Ads, or a non-absolute redirect_url
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or no access to profile.
404    Profile or posting account not found
409    Conflict. One of:
422    None of the requested ad accounts could be added. `details.failed` lists each one with the reason.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Business login is not configured or the platform is temporarily unavailable.
```

## completeMetaAdsBusinessLogin

```text
GET /v1/connect/meta-ads/callback
Security  no scheme declared
Complete Meta business login
Finishes a Meta business login after the user approves access, connects the Meta ads account and sends them back to your app.
Source  zernio-python/openapi.yaml:60718
query state  string
query code?  string
query error?  string
307    Redirect to the original callback URL with connected=metaads, profileId and accountId on success; authorization denial redirects with an error. Dashboard logins requiring a Page choice redirect to /connect/facebook/select-page with selectionToken.
400  BadRequest  Invalid request
403    Ads access or profile access required.
409    The new token grants do not match the existing connection, or its previous grants cannot be verified.
503    Business login state signing is not configured.
```

## getShopifyConnectUrl

```text
GET /v1/connect/shopify
Security  bearerAuth
Get Shopify OAuth connect URL
Initiate the Shopify OAuth flow for a store. Returns an `authUrl` to redirect the merchant to.
Source  zernio-python/openapi.yaml:60759
query profileId  string
query shop  string
query redirect_url?  string format="uri"
200  application/json {authUrl?: string format="uri", state?: string}  OAuth authorization URL to redirect the merchant to
400    Invalid `profileId` format, `shop` is not a myshopify.com store domain, or `redirect_url` is not an absolute http(s) URL or custom app scheme.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Shopify API not configured (missing credentials).
```

## connectShopifyWithToken

```text
POST /v1/connect/shopify/token
Security  bearerAuth
Connect a Shopify store with a custom-app Admin token
Token-paste alternative to the OAuth flow: connect a store using the Admin API access token of a custom app the merchant created in their own Shopify admin.
Source  zernio-python/openapi.yaml:60832
body  application/json {profileId: string, shop: string, accessToken: string}
200  application/json {account?: {_id?: string, platform?: string enum=["shopify"], username?: string, displayName?: string, profileId?: string}}  Store connected as a platform account
400    Invalid `profileId` format, `shop` is not a myshopify.com store domain, or Shopify rejected the access token for that store.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getGoogleAnalyticsConnectUrl

```text
GET /v1/connect/googleanalytics
Security  bearerAuth or connectToken
Get Google Analytics OAuth connect URL
Starts OAuth for Google Analytics (GA4). Each connected GA4 property becomes its own account with platform `googleanalytics`; it reads reports and does not post.
Source  zernio-python/openapi.yaml:60895
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
query welcome?  boolean
query brandName?  string minLength=1 maxLength=60
query logoUrl?  string maxLength=2048 format="uri"
query primaryColor?  string
query welcomeTheme?  string maxLength=4000
200  application/json {authUrl: string format="uri", state: string}  OAuth authorization URL and authenticated state
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile, or the key is read-only.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Google Analytics OAuth is not configured.
```

## listGoogleAnalyticsProperties

```text
GET /v1/connect/googleanalytics/properties
Security  bearerAuth or connectToken
List Google Analytics properties for a pending connect
For headless flows: lists the GA4 properties of a pending Google Analytics connect, so you can show your own picker.
Source  zernio-python/openapi.yaml:61011
query pendingDataToken  string
200  application/json {properties?: array of {propertyId?: string, displayName?: string, accountId?: string, accountName?: string}}  Properties the Google account can read
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
404    The pending sign-in expired or was already used. Start the connect again.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## selectGoogleAnalyticsProperty

```text
POST /v1/connect/googleanalytics/select-property
Security  bearerAuth or connectToken
Connect the chosen Google Analytics property
For headless flows. Connects the property the user picked as a `googleanalytics` account and returns where to send the user next.
Source  zernio-python/openapi.yaml:61071
body  application/json {pendingDataToken: string, propertyId: string}
200  application/json {redirect_url?: string, account?: {accountId?: string, platform?: string, username?: string, displayName?: string}}  The property is connected, or the connect was refused with a reason in redirect_url
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
404    The pending sign-in expired or was already used. Start the connect again.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Google or Zernio failed while saving. The pendingDataToken stays usable; retry.
```

## getGoogleSearchConsoleConnectUrl

```text
GET /v1/connect/googlesearchconsole
Security  bearerAuth or connectToken
Get Google Search Console OAuth connect URL
Starts OAuth for Google Search Console. Each connected site becomes its own account with platform `googlesearchconsole`; it reads Google Search data and does not post.
Source  zernio-python/openapi.yaml:61129
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
query welcome?  boolean
query brandName?  string minLength=1 maxLength=60
query logoUrl?  string maxLength=2048 format="uri"
query primaryColor?  string
query welcomeTheme?  string maxLength=4000
200  application/json {authUrl: string format="uri", state: string}  OAuth authorization URL and authenticated state
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile, or the key is read-only.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Google Search Console OAuth is not configured.
```

## listGoogleSearchConsoleSites

```text
GET /v1/connect/googlesearchconsole/sites
Security  bearerAuth or connectToken
List Search Console sites for a pending connect
For headless flows: lists the verified Search Console sites of a pending connect, so you can show your own picker.
Source  zernio-python/openapi.yaml:61247
query pendingDataToken  string
200  application/json {sites?: array of {siteUrl?: string, permissionLevel?: string enum=["siteOwner", "siteFullUser", "siteRestrictedUser"]}}  Sites the Google account can read
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
404    The pending sign-in expired or was already used. Start the connect again.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## selectGoogleSearchConsoleSite

```text
POST /v1/connect/googlesearchconsole/select-site
Security  bearerAuth or connectToken
Connect the chosen Search Console site
For headless flows. Connects the site the user picked as a `googlesearchconsole` account and returns where to send the user next.
Source  zernio-python/openapi.yaml:61306
body  application/json {pendingDataToken: string, siteUrl: string}
200  application/json {redirect_url?: string, account?: {accountId?: string, platform?: string, username?: string, displayName?: string}}  The site is connected, or the connect was refused with a reason in redirect_url
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
404    The pending sign-in expired or was already used. Start the connect again.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Google or Zernio failed while saving. The pendingDataToken stays usable; retry.
```

## getCampaignManagerConnectUrl

```text
GET /v1/connect/campaignmanager360
Security  bearerAuth or connectToken
Get Campaign Manager 360 OAuth connect URL
Starts Google OAuth for Campaign Manager 360 (Floodlight). Each connected CM360 user profile becomes an account with platform `campaignmanager360`; it receives the conversions you forward to its Floodlight activities and does not post.
Source  zernio-python/openapi.yaml:61366
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
200  application/json {authUrl: string format="uri", state: string}  OAuth authorization URL and authenticated state
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile, or the key is read-only.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Campaign Manager 360 OAuth is not configured.
```

## listCampaignManagerProfiles

```text
GET /v1/connect/campaignmanager360/profiles
Security  bearerAuth or connectToken
List Campaign Manager 360 profiles for a pending connect
For headless flows: lists the Campaign Manager 360 user profiles (one per CM360 account) of a pending connect, so you can show your own picker.
Source  zernio-python/openapi.yaml:61465
query pendingDataToken  string
200  application/json {profiles?: array of {profileId?: string, accountId?: string, accountName?: string, userName?: string}}  CM360 user profiles the Google account holds
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
404    The pending sign-in expired or was already used. Start the connect again.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## selectCampaignManagerProfile

```text
POST /v1/connect/campaignmanager360/select-profile
Security  bearerAuth or connectToken
Connect the chosen Campaign Manager 360 profile
For headless flows. Connects the CM360 user profile the user picked as a `campaignmanager360` account and returns where to send the user next.
Source  zernio-python/openapi.yaml:61517
body  application/json {pendingDataToken: string, cmProfileId: string}
200  application/json {redirect_url?: string, account?: {accountId?: string, platform?: string, username?: string, displayName?: string}}  The profile is connected, or the connect was refused with a reason in redirect_url
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
404    The pending sign-in expired or was already used. Start the connect again.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Google or Zernio failed while saving. The pendingDataToken stays usable; retry.
```

## getAmazonAdsConnectUrl

```text
GET /v1/connect/amazonads
Security  bearerAuth or connectToken
Get Amazon Ads OAuth connect URL
Starts Login with Amazon for Amazon Ads (scope `advertising::campaign_management`). The Amazon login becomes an account with platform `amazonads`.
Source  zernio-python/openapi.yaml:61571
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
query region?  string enum=["NA", "EU", "FE"] default="NA"
200  application/json {authUrl: string format="uri", state: string}  OAuth authorization URL and authenticated state
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile, or the key is read-only.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Amazon Ads is not configured on this server, code FEATURE_NOT_AVAILABLE.
```

## getHubSpotConnectUrl

```text
GET /v1/connect/hubspot
Security  bearerAuth or connectToken
Get HubSpot OAuth connect URL
Initiates OAuth for a HubSpot portal. HubSpot is a connect-only CRM platform: the connected account does not post, read analytics or run ads.
Source  zernio-python/openapi.yaml:61646
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
200  application/json {authUrl: string format="uri", state: string}  OAuth authorization URL and authenticated state
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile, or the key is read-only.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    HubSpot OAuth is not configured.
```

## getGohighlevelConnectUrl

```text
GET /v1/connect/gohighlevel
Security  bearerAuth or connectToken
Get LeadConnector OAuth connect URL
Initiates OAuth (authorization code, no PKCE) for the Zernio LeadConnector Marketplace app. Each LeadConnector sub-account (location) becomes one connected account with `platform: gohighlevel`. An agency that installs the app across its sub-accounts gets one connected account per installed sub-account.
Source  zernio-python/openapi.yaml:61727
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
200  application/json {authUrl: string format="uri", state: string}  OAuth authorization URL and authenticated state
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    API key does not have access to this profile, or the key is read-only.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    LeadConnector OAuth is not configured.
```

## getSalesforceConnectUrl

```text
GET /v1/connect/salesforce
Security  bearerAuth or connectToken
Get Salesforce OAuth connect URL
Initiates OAuth (authorization code with PKCE) for a Salesforce org. Salesforce is a connect-only CRM platform: inbox contacts are matched to Contacts and Leads, and each day of conversation is logged as a Task.
Source  zernio-python/openapi.yaml:61803
query profileId  string
query environment?  string enum=["production", "sandbox"] default="production"
query redirect_url?  string
query reconnectAccountId?  string
200  application/json {authUrl: string format="uri", state: string}  OAuth authorization URL and authenticated state
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile, or the key is read-only.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Salesforce OAuth is not configured.
```

## getStripeConnectUrl

```text
GET /v1/connect/stripe
Security  bearerAuth or connectToken
Get Stripe connect URL
Initiates Stripe Connect OAuth for the customer's own Stripe account. Zernio only reads its payments. Stripe is a connect-only sales source: each paid charge becomes a `Purchase` event in `GET /v1/events` (source `stripe`), and refunds lower or retract it.
Source  zernio-python/openapi.yaml:61893
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
200  application/json {authUrl: string format="uri", state: string}  OAuth authorization URL and authenticated state
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile, or the key is read-only.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Stripe Connect is not configured.
```

## getWordPressAuthUrl

```text
GET /v1/connect/wordpress
Security  bearerAuth or connectToken
Get WordPress.com OAuth connect URL
Initiates OAuth for a WordPress.com site or a Jetpack-connected site.
Source  zernio-python/openapi.yaml:61971
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
200  application/json {authUrl: string format="uri", state: string}  OAuth authorization URL and authenticated state
400    Invalid `profileId` or `redirect_url`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    WordPress.com OAuth or state signing is not configured.
```

## getWixConnectUrl

```text
GET /v1/connect/wix
Security  bearerAuth or connectToken
Get Wix site install URL
Returns the Wix installer link for the Zernio app.
Source  zernio-python/openapi.yaml:62033
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
200  application/json {authUrl: string format="uri", state: string}  Wix installer URL and authenticated state
400    Invalid `profileId` or `redirect_url`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    The Wix app or state signing is not configured.
```

## getWebflowConnectUrl

```text
GET /v1/connect/webflow
Security  bearerAuth or connectToken
Get Webflow OAuth URL
Returns Webflow's consent URL for the Zernio Webflow app.
Source  zernio-python/openapi.yaml:62091
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
200  application/json {authUrl: string format="uri", state: string}  Webflow consent URL and authenticated state
400    Invalid `profileId` or `redirect_url`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    The Webflow app or state signing is not configured.
```

## connectWebflowWithSiteToken

```text
POST /v1/connect/webflow/token
Security  bearerAuth or connectToken
Connect Webflow with a site API token
Connects one Webflow site using a site API token. Zernio checks the token's scopes, reads its site, and stores the token encrypted.
Source  zernio-python/openapi.yaml:62150
body  application/json {profileId: string, siteToken: string minLength=1 maxLength=512, reconnectAccountId?: string}
200  application/json {account: {_id: string, platform: string enum=["webflow"], username: string, displayName: string, profileId: string}}  Webflow site connected as a platform account
400    Malformed body, or a token Webflow rejects, that is not scoped to one site, or that lacks Sites read or CMS write access.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    API key does not have access to this profile.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Webflow returned an unclassified upstream error.
```

## getEmailConnectUrl

```text
GET /v1/connect/email
Security  bearerAuth
Get a hosted link to connect any mailbox
One link for any address. The page asks for the email first, sends Gmail, Google Workspace, Outlook.com and Microsoft 365 (found by domain or MX) to their OAuth connect, and every other mailbox to IMAP with the provider's app-password steps. Valid for one hour.
Source  zernio-python/openapi.yaml:62210
query profileId  string
query redirect_url?  string format="uri"
query email?  string format="email"
query name?  string
query reconnectAccountId?  string
200  application/json {authUrl?: string format="uri", expiresAt?: string format="date-time"}  The hosted page URL
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectWordPressWithApplicationPassword

```text
POST /v1/connect/wordpress/token
Security  bearerAuth or connectToken
Connect self-hosted WordPress with an application password
Connects one self-hosted WordPress site using a WordPress username and application password.
Source  zernio-python/openapi.yaml:62240
body  application/json {profileId: string, siteUrl: string format="uri", username: string minLength=1 maxLength=255, applicationPassword: string minLength=1 maxLength=1024, reconnectAccountId?: string}
200  application/json {account: {_id: string, platform: string enum=["wordpress"], username: string, displayName: string, profileId: string}}  WordPress site connected as a platform account
400    Malformed body, non-HTTPS `siteUrl`, invalid username, unavailable REST API, or a site that cannot support the required WordPress operations.
401    Invalid API key or WordPress application password.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    No access to the Zernio profile, or the WordPress user lacks required capabilities.
404    Zernio profile not found or WordPress REST endpoint not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The WordPress site returned an unclassified upstream error.
503    The WordPress site could not be reached.
```

## configureTikTokAdsBrandIdentity

```text
PATCH /v1/connect/tiktok-ads
Security  bearerAuth
Set TikTok brand identity
Set or update the Brand Identity (display name + avatar) for a `tiktokads` SocialAccount.
Source  zernio-python/openapi.yaml:62300
body  application/json {accountId: string, displayName: string minLength=1 maxLength=40, imageUrl: string format="uri"}
200  application/json {success?: boolean, identityId?: string, displayName?: string}  Brand identity configured (or updated)
400    Missing fields, invalid JSON body, invalid accountId format, invalid lengths, or no advertiser found on the account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    TikTok Ads account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Unexpected server error while caching the identity
502    TikTok rejected the image upload or the identity creation (type: platform_error; an upstream 4xx status is forwarded instead of 502)
```

## listFacebookPages

```text
GET /v1/connect/facebook/select-page
Security  bearerAuth or connectToken
List Facebook pages
Lists the Facebook Pages a user can pick from after signing in, so they can choose which Page to connect.
Source  zernio-python/openapi.yaml:62379
query profileId?  string
query tempToken?  string
header X-Temp-Token?  string
query connectFlow?  string
query selectionToken?  string
200  application/json {pages?: array of {id?: string, name?: string, username?: string, access_token?: string, category?: string, tasks?: array of string}, truncated?: boolean}  List of Facebook Pages available for connection
400    Invalid or expired selectionToken, no granted Pages, or missing classic profileId and tempToken.
403    The caller is not the initiating user or no longer has profile access.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429    Meta is rate limiting Page reads for this Facebook account (code `rate_limited`). Retry after `Retry-After` seconds; the listing stops at the first throttle instead of retrying.
500    Failed to fetch pages (e.g., invalid token, insufficient permissions)
```

## selectFacebookPage

```text
POST /v1/connect/facebook/select-page
Security  bearerAuth or connectToken
Select Facebook page
Connects the Facebook Page the user picked after signing in, completing the Facebook or Meta Ads connection.
Source  zernio-python/openapi.yaml:62469
body  application/json oneOf({profileId: string, pageId?: string, pageIds?: array of string minItems=1 maxItems=25, tempToken?: string, connectFlow?: string, scopes?: string, userProfile: {id?: string, name?: string, profilePicture?: string}, redirect_url?: string format="uri"}, {selectionToken: string, pageId: string})
200  application/json {message?: string, redirect_url?: string, adsAccountId?: string, account?: {accountId?: string, platform?: string enum=["facebook"], username?: string, displayName?: string, profilePicture?: string, isActive?: boolean, selectedPageName?: string}, accounts?: array of object, failed?: array of {id?: string, code?: string, message?: string}}  Facebook Page connected or business-login redirect returned.
400    Invalid or expired selectionToken, invalid Page choice, forbidden grant overrides, or missing classic connection fields.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429    Meta is rate limiting Page reads for this Facebook account (code `rate_limited`). Retry after `Retry-After` seconds; the listing stops at the first throttle instead of retrying.
403    User does not have access to the specified profile.
404    Selected page not found in available pages
422    pageIds only. None of the Pages could be connected; `details.failed` lists each one with its reason.
409    Reconnect identity mismatch. The OAuth was initiated as a `force=true` token-recovery re-auth (`GET /v1/connect/{platform}/ads`), but the grant landed on a different Facebook user or page than the connected account. The existing account is left untouched.
500    Failed to save Facebook connection
```

## listInstagramPages

```text
GET /v1/connect/instagram/select-account
Security  bearerAuth or connectToken
List Pages with a linked Instagram account
Completes the `loginMethod=facebook_login` Instagram flow, i.e. "Instagram API with Facebook Login".
Source  zernio-python/openapi.yaml:62650
query profileId  string
query tempToken?  string
header X-Temp-Token?  string
query connectFlow?  string
200  application/json {pages?: array of {id?: string, name?: string, access_token?: string, instagram_business_account?: {id?: string, username?: string, profile_picture_url?: string, followers_count?: integer}}}  Facebook Pages that have a linked Instagram professional account
400    Missing required parameters (profileId or tempToken)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429    Meta is rate limiting Page reads for this Facebook account (code `rate_limited`). Retry after `Retry-After` seconds; the listing stops at the first throttle instead of retrying.
403    User does not have access to the specified profile.
```

## selectInstagramAccount

```text
POST /v1/connect/instagram/select-account
Security  bearerAuth or connectToken
Select the Page whose Instagram account to connect
Saves the selected Page as an Instagram account connected via Facebook Login. The Page access token becomes the account's access token, so every Instagram call for it runs against the Facebook Graph host.
Source  zernio-python/openapi.yaml:62730
body  application/json {profileId: string, pageId?: string, pageIds?: array of string minItems=1 maxItems=25, tempToken?: string, connectFlow?: string, scopes?: string, redirect_url?: string format="uri"}
200  application/json {message?: string, redirect_url?: string, adsAccountId?: string, account?: {accountId?: string, platform?: string enum=["instagram"], username?: string, displayName?: string, profilePicture?: string, isActive?: boolean, loginMethod?: string enum=["facebook_login"]}, accounts?: array of object, failed?: array of {id?: string, code?: string, message?: string}}  Instagram account connected
400    Missing required fields, or the selected Page has no linked Instagram professional account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
429    Meta is rate limiting Page reads for this Facebook account (code `rate_limited`). Retry after `Retry-After` seconds; the listing stops at the first throttle instead of retrying.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    User does not have access to the specified profile.
404    Selected page not found among the pages this token can manage
409    Nothing is written. Standard error envelope, with one of these codes:
422    pageIds only. None of the accounts could be connected; `details.failed` lists each Page with its reason.
```

## listGoogleBusinessLocations

```text
GET /v1/connect/googlebusiness/locations
Security  bearerAuth or connectToken
List Google Business Profile locations
For headless flows. Returns the list of Google Business Profile locations the user can manage. Use pendingDataToken (from the OAuth callback redirect) to list locations without consuming the token, so it remains available for select-location. Use X-Connect-Token header if connecting via API key.
Source  zernio-python/openapi.yaml:62860
query profileId?  string
query pendingDataToken?  string
query tempToken?  string
query search?  string
query filter?  string
200  application/json {locations?: array of {id?: string, name?: string, accountId?: string, accountName?: string, address?: string, category?: string, storeCode?: string}, hasMore?: boolean}  List of Google Business Profile locations available for connection
400    Missing required parameters (profileId or tempToken), or Google rejected the filter or search expression. In the second case `code` is `invalid_field_value`, `param` is `filter` (or `search` when only search was sent) and `error` quotes Google's reason.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
500    Failed to fetch locations (e.g., invalid token, insufficient permissions)
```

## selectGoogleBusinessLocation

```text
POST /v1/connect/googlebusiness/select-location
Security  bearerAuth or connectToken
Select Google Business Profile location
Complete the headless Google Business Profile flow by saving the user's selected location. The pendingDataToken is returned in your redirect URL after OAuth completes (step=select_location). Tokens and profile data are stored server-side, so only the pendingDataToken is needed here. Use X-Connect-Token header if connecting via API key.
Source  zernio-python/openapi.yaml:62963
body  application/json {profileId: string, locationId?: string, locations?: array of {locationId: string, accountId?: string} minItems=1 maxItems=25, accountId?: string, googleAccountId?: string, pendingDataToken: string, redirect_url?: string format="uri"}
200  application/json {message?: string, redirect_url?: string, account?: {accountId?: string, platform?: string enum=["googlebusiness"], username?: string, displayName?: string, isActive?: boolean, selectedLocationName?: ['string', 'null'], selectedLocationId?: ['string', 'null'], needsLocation?: boolean}, accounts?: array of object, failed?: array of {id?: string, code?: string, message?: string}}  Google Business Profile location connected successfully
400    Missing required fields (profileId, locationId, or tempToken), or the provided accountId is not one of the accounts this connection manages
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    User does not have access to the specified profile.
404    Selected location not found in available locations
422    locations only. None of the locations could be connected; `details.failed` lists each one with its reason.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to save Google Business Profile connection
```

## listGoogleBusinessCategories

```text
GET /v1/accounts/{accountId}/gmb-categories
Security  bearerAuth
List Google Business Profile categories
Lists the business categories Google accepts for a region, localized to `languageCode`.
Use the returned `name` (e.g. `categories/gcid:afghani_restaurant`) as the primary category when creating or updating a location.
Source  zernio-python/openapi.yaml:64623
path accountId  string
query regionCode  string
query languageCode  string
query query?  string
query pageToken?  string
200  application/json {success?: boolean, accountId?: string, categories?: array of {name?: string, displayName?: string}, nextPageToken?: string}  Categories fetched successfully
400    Invalid request (missing regionCode or languageCode, wrong platform, or Google rejected a field)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getConnectHandoff

```text
GET /v1/connect/handoffs/{handoffId}
Security  bearerAuth
Get a phone handoff
Shows where a connect started with `handoff=true` on `GET /v1/connect/{platform}` stands.
Source  zernio-python/openapi.yaml:65610
path handoffId  string format="uuid"
200  application/json ConnectHandoff  The handoff.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The handoff expired, does not exist, or belongs to another workspace (code RESOURCE_NOT_FOUND).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getConnectWelcomeScreen

```text
GET /v1/connect/welcome-screen
Security  bearerAuth
Get the saved welcome screen
The workspace's saved welcome screen settings, shared by the whole team. With `showByDefault` on, every `GET /v1/connect/{platform}` made with your API key shows the welcome screen before the platform's authorization screen, without `welcome=true` or any branding parameter. Connects started from the Zernio dashboard always show it, with this branding when saved.
Source  zernio-python/openapi.yaml:65662
200  application/json ConnectWelcomeScreen  The saved settings. A workspace that never saved any gets `showByDefault` false and null fields.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateConnectWelcomeScreen

```text
PUT /v1/connect/welcome-screen
Security  bearerAuth
Save the welcome screen
Replaces the workspace's welcome screen settings: a field left out is cleared. Only the account owner or a full-access team member can save, and not with a profile-scoped API key. Parameters sent on a connect call still win over these values for that call.
Source  zernio-python/openapi.yaml:65683
body  application/json {showByDefault: boolean, brandName?: string minLength=1 maxLength=60, logoUrl?: string maxLength=2048 format="uri", theme?: object}
200  application/json ConnectWelcomeScreen  The saved settings.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot change workspace settings (code INSUFFICIENT_PERMISSIONS).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listConnectCustomDomains

```text
GET /v1/connect/custom-domains
Security  bearerAuth
List the workspace's custom domains
The custom domains of the workspace the request acts in. A custom domain puts the hosted connect screens (the welcome screen and the result screen) on your own subdomain, such as `connect.yourbrand.com`, instead of zernio.com.
Source  zernio-python/openapi.yaml:65728
200  application/json {customDomains: array of ConnectCustomDomain}  The workspace's custom domains.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createConnectCustomDomain

```text
POST /v1/connect/custom-domains
Security  bearerAuth
Add a custom domain
Adds a subdomain you control. The answer lists the two DNS records to add at your DNS provider: a CNAME that points the subdomain at Zernio and a TXT record that proves it is yours.
Source  zernio-python/openapi.yaml:65761
body  application/json {hostname: string maxLength=253}
201  application/json {customDomain: ConnectCustomDomain}  The domain, with the DNS records to add.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot change workspace settings.
409    The workspace already has a custom domain, or another workspace verified this hostname (`custom_hostname_taken`).
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## getConnectCustomDomain

```text
GET /v1/connect/custom-domains/{domainId}
Security  bearerAuth
Get a custom domain
The custom domain with its status and DNS records.
Source  zernio-python/openapi.yaml:65826
path domainId  string
200  application/json {customDomain: ConnectCustomDomain}  The custom domain.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateConnectCustomDomain

```text
PATCH /v1/connect/custom-domains/{domainId}
Security  bearerAuth
Turn a custom domain on or off for connect
With `connectEnabled` true, new connect links open on the domain once it is active; with false they open on zernio.com again. Links already sent keep working. Requires the workspace settings permission (owner or admin).
Source  zernio-python/openapi.yaml:65858
path domainId  string
body  application/json {connectEnabled: boolean}
200  application/json {customDomain: ConnectCustomDomain}  The updated custom domain.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot change workspace settings.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteConnectCustomDomain

```text
DELETE /v1/connect/custom-domains/{domainId}
Security  bearerAuth
Remove a custom domain
Removes the domain and its certificate. New connect links open on zernio.com again and links already sent on the domain stop working; you can then delete both DNS records. Requires the workspace settings permission (owner or admin).
Source  zernio-python/openapi.yaml:65908
path domainId  string
204    The custom domain was removed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot change workspace settings.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## verifyConnectCustomDomain

```text
POST /v1/connect/custom-domains/{domainId}/verify
Security  bearerAuth
Check a custom domain's DNS records now
Looks for the DNS records right away instead of waiting for the hourly check, and asks the certificate authority to validate again. Calls within 30 seconds of the last check answer that check.
Source  zernio-python/openapi.yaml:65940
path domainId  string
200  application/json {customDomain: ConnectCustomDomain}  The custom domain after the check.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## listOAuthApps

```text
GET /v1/connect/oauth-apps
Security  bearerAuth
List your OAuth apps
Lists your own OAuth apps on social platforms. Add as many as you need, any number per platform.
Source  zernio-python/openapi.yaml:65984
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
200  application/json {apps: array of OAuthApp, pagination: {nextCursor: ['string', 'null']}, platforms: array of OAuthAppSetup}  Your apps, and the platforms that accept one.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createOAuthApp

```text
POST /v1/connect/oauth-apps
Security  bearerAuth
Add an OAuth app
Saves your app's client ID and secret for a platform.
Source  zernio-python/openapi.yaml:66033
body  application/json {platform: string, label: string minLength=1 maxLength=80, clientId: string minLength=1 maxLength=500, clientSecret: string minLength=1 maxLength=1000, metaAppId?: string, metaAppSecret?: string minLength=1 maxLength=1000, slackSigningSecret?: string minLength=1 maxLength=1000, scopeAreas?: array of string enum=["posting", "analytics", "comments", "messaging"], callbackOnConnectDomain?: boolean default=false}
201  application/json {app: OAuthApp}  The app was saved.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot change workspace settings (INSUFFICIENT_PERMISSIONS).
409    The workspace already has an app with this client ID on this platform (OAUTH_APP_ALREADY_EXISTS); `details.appId` names it. Rotate its secret with PATCH instead.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getOAuthApp

```text
GET /v1/connect/oauth-apps/{appId}
Security  bearerAuth
Get an OAuth app
Source  zernio-python/openapi.yaml:66111
path appId  string
200  application/json {app: OAuthApp}  The app.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateOAuthApp

```text
PATCH /v1/connect/oauth-apps/{appId}
Security  bearerAuth
Update an OAuth app
Renames the app or rotates its secret.
Source  zernio-python/openapi.yaml:66138
path appId  string
body  application/json {label?: string minLength=1 maxLength=80, clientSecret?: string minLength=1 maxLength=1000, metaAppId?: string, metaAppSecret?: string minLength=1 maxLength=1000, slackSigningSecret?: string minLength=1 maxLength=1000, scopeAreas?: array of string enum=["posting", "analytics", "comments", "messaging"], callbackOnConnectDomain?: boolean}
200  application/json {app: OAuthApp}  The updated app.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot change workspace settings (INSUFFICIENT_PERMISSIONS).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteOAuthApp

```text
DELETE /v1/connect/oauth-apps/{appId}
Security  bearerAuth
Remove an OAuth app
Removes the app. Accounts connected through it can no longer refresh their tokens, so when any are connected the call returns 409 OAUTH_APP_IN_USE with `details.accountCount` unless `confirm=true` is passed. With confirm, those accounts are marked as needing reconnection and each fires `account.disconnected`.
Source  zernio-python/openapi.yaml:66193
path appId  string
query confirm?  boolean default=false
200  application/json {disconnectedAccounts: integer}  The app was removed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot change workspace settings (INSUFFICIENT_PERMISSIONS).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Accounts are still connected through the app (OAUTH_APP_IN_USE); resend with confirm=true.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## testOAuthApp

```text
POST /v1/connect/oauth-apps/{appId}/test
Security  bearerAuth
Check an OAuth app's keys
Checks the saved keys with the platform again and records the outcome in `status` and `lastError`.
Source  zernio-python/openapi.yaml:66232
path appId  string
200  application/json {app: OAuthApp}  The app with the new check result.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPendingOAuthData

```text
GET /v1/connect/pending-data
Security  bearerAuth
Get pending OAuth data
Fetch pending OAuth data for headless mode using the pendingDataToken from the redirect URL. No authentication required.
Source  zernio-python/openapi.yaml:66265
query token  string
200  application/json {platform?: string, profileId?: string, tempToken?: string, refreshToken?: string, expiresIn?: number, userProfile?: object, selectionType?: string enum=["organizations", "pages", "boards", "locations", "profiles"], organizations?: array of {id?: string, urn?: string, name?: string, vanityName?: string}}  OAuth data fetched successfully
400    Missing token parameter
404    Token not found or expired.
```

## listLinkedInOrganizations

```text
GET /v1/connect/linkedin/organizations
Security  bearerAuth
List LinkedIn orgs
Fetch full LinkedIn organization details (logos, vanity names, websites) for custom UI. No authentication required, only the tempToken from OAuth.
Source  zernio-python/openapi.yaml:66376
query tempToken?  string
header X-Temp-Token?  string
query orgIds  string
200  application/json {organizations?: array of {id?: string, logoUrl?: string format="uri", vanityName?: string, website?: string format="uri", industry?: string, description?: string}}  Organization details fetched successfully
400    Missing required parameters or too many organization IDs
500    Failed to fetch organization details
```

## selectLinkedInOrganization

```text
POST /v1/connect/linkedin/select-organization
Security  bearerAuth
Select LinkedIn org
Complete the LinkedIn connection flow. Set accountType to "personal" or "organization" to connect as a company page. Use X-Connect-Token if connecting via API key.
Source  zernio-python/openapi.yaml:66446
body  application/json {profileId: string, tempToken: string, userProfile: object, accountType?: string enum=["personal", "organization"], selections?: array of {accountType: string enum=["personal", "organization"], selectedOrganization?: object} minItems=1 maxItems=25, selectedOrganization?: {id: string minLength=1, urn: string, name: string minLength=1, logoUrl?: string format="uri", vanityName?: string}, redirect_url?: string format="uri"}
200  application/json {message?: string, redirect_url?: string, account?: {accountId?: string, platform?: string enum=["linkedin"], username?: string, displayName?: string, profilePicture?: string, isActive?: boolean, accountType?: string enum=["personal", "organization"]}, accounts?: array of object, failed?: array of {id?: string, code?: string, message?: string}, bulkRefresh?: {updatedCount?: integer, errors?: integer}}  LinkedIn account connected
400    Missing required fields
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
422    selections only. None of the accounts could be connected; `details.failed` lists each one with its reason.
409    The sign-in behind tempToken was already used by an earlier selection or has expired (code oauth_sign_in_consumed); start a new sign-in or send refreshToken
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to connect LinkedIn account
```

## listPinterestBoardsForSelection

```text
GET /v1/connect/pinterest/select-board
Security  bearerAuth
List Pinterest boards
For headless flows. Returns Pinterest boards the user can post to. Use X-Connect-Token from the redirect URL.
Source  zernio-python/openapi.yaml:66610
header X-Connect-Token  string
query profileId  string
query tempToken  string
200  application/json {boards?: array of {id?: string, name?: string, description?: string, privacy?: string}}  List of Pinterest Boards available for connection
400    Missing required parameters
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No access to profile.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to fetch boards
```

## selectPinterestBoard

```text
POST /v1/connect/pinterest/select-board
Security  bearerAuth
Select Pinterest board
Complete the Pinterest connection flow. After OAuth, use this endpoint to save the selected board and complete the account connection. Use the X-Connect-Token header if you initiated the connection via API key.
Source  zernio-python/openapi.yaml:66666
body  application/json {profileId: string, boardId: string, boardName?: string, tempToken: string, userProfile?: object, refreshToken?: string, expiresIn?: integer, redirect_url?: string format="uri", oauthAppId?: string}
200  application/json {message?: string, redirect_url?: string, account?: {accountId?: string, platform?: string enum=["pinterest"], username?: string, displayName?: string, profilePicture?: string, isActive?: boolean, defaultBoardName?: string}}  Pinterest Board connected successfully
400    Missing required fields
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No access to profile or profile limit exceeded.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to save Pinterest connection
```

## listSnapchatProfiles

```text
GET /v1/connect/snapchat/select-profile
Security  bearerAuth
List Snapchat profiles
For headless flows. Returns Snapchat Public Profiles the user can post to. Use X-Connect-Token from the redirect URL.
Source  zernio-python/openapi.yaml:66781
header X-Connect-Token  string
query profileId  string
query tempToken  string
200  application/json {publicProfiles?: array of {id?: string, display_name?: string, username?: string, profile_image_url?: string, subscriber_count?: integer}}  List of Snapchat Public Profiles available for connection
400    Missing required parameters (profileId or tempToken)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No access to profile.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to fetch public profiles
```

## selectSnapchatProfile

```text
POST /v1/connect/snapchat/select-profile
Security  bearerAuth
Select Snapchat profile
Complete the Snapchat connection flow by saving the selected Public Profile. Snapchat requires a Public Profile to publish content. Use X-Connect-Token if connecting via API key.
Source  zernio-python/openapi.yaml:66840
header X-Connect-Token?  string
body  application/json {profileId: string, selectedPublicProfile: {id: string, display_name: string, username?: string, profile_image_url?: string, subscriber_count?: integer}, tempToken: string, userProfile: object, refreshToken?: string, expiresIn?: integer, redirect_url?: string format="uri", oauthAppId?: string}
200  application/json {message?: string, redirect_url?: string, account?: {accountId?: string, platform?: string enum=["snapchat"], username?: string, displayName?: string, profilePicture?: string, isActive?: boolean, publicProfileName?: string}}  Snapchat Public Profile connected successfully
400    Missing required fields
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No access to profile or profile limit exceeded.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to connect Snapchat account
```

## connectBlueskyCredentials

```text
POST /v1/connect/bluesky/credentials
Security  bearerAuth
Connect Bluesky account
Connect a Bluesky account using identifier (handle or email) and an app password.
To get your userId for the state parameter, call GET /v1/users which includes a currentUserId field.
Source  zernio-python/openapi.yaml:66982
body  application/json {identifier: string, appPassword: string, state: string, redirect_url?: string format="uri", redirectUri?: string format="uri"}
200  application/json {message?: string, account?: SocialAccount}  Bluesky connected successfully
400    Invalid request - missing fields or invalid state format
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Internal error
```

## connectOpenAIAdsCredentials

```text
POST /v1/connect/openai-ads/credentials
Security  bearerAuth
Connect an OpenAI Ads account
Connect an OpenAI Ads account using an API key from ChatGPT Ads Manager.
Source  zernio-python/openapi.yaml:67049
body  application/json {apiKey: string, profileId: string, state?: string, redirect_url?: string format="uri", redirectUri?: string format="uri"}
200  application/json {accountId?: string, adAccountName?: string, redirectUrl?: string}  OpenAI Ads connected successfully
400  BadRequest  Invalid request
401    Unauthorized, or the API key could not read an OpenAI ad account (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectAppLovinAdsCredentials

```text
POST /v1/connect/applovin-ads/credentials
Security  bearerAuth
Connect an AppLovin account (not available yet)
**Not available yet.** AppLovin has not given Zernio access to its Campaign Management API, so this call answers 403 `platform_not_available_yet` and saves nothing. The rest of this description is how it will work once AppLovin opens.
Source  zernio-python/openapi.yaml:67122
body  application/json {apiKey?: string, eventKey?: string, campaignApiKey?: string, accountId?: string, reconnectAccountId?: string, reportKey?: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, eventKey?: string, axonAccountId?: string, accountName?: string, redirectUrl?: string}  AppLovin Axon connected
400  BadRequest  Invalid request
401    Unauthorized, or AppLovin did not accept the Conversion API key and Event Key, the Campaign Management key or the Report Key (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    AppLovin is not available yet (code platform_not_available_yet), or ads access is required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Axon or AppLovin could not confirm the keys right now, so nothing was saved (code platform_api_error). Retry in a minute.
```

## connectSnapchatAdsCredentials

```text
POST /v1/connect/snapchat-ads/credentials
Security  bearerAuth
Connect a Snapchat Ads pixel
Connect a Snap Pixel with its Pixel ID and a Conversions API token generated in Snapchat Ads Manager (Business Details, Conversions API Tokens, visible to Organization Admins).
Source  zernio-python/openapi.yaml:67222
body  application/json {accessToken: string, pixelId: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, pixelId?: string, accountName?: string, redirectUrl?: string}  Snapchat Ads pixel connected
400  BadRequest  Invalid request
401    Unauthorized, or Snapchat did not accept the Conversions API token for this pixel (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Snapchat could not confirm the token right now, so nothing was saved (code platform_api_error). Retry in a minute.
```

## connectKlaviyoCredentials

```text
POST /v1/connect/klaviyo/credentials
Security  bearerAuth
Connect a Klaviyo account
Connect Klaviyo with a private API key (Settings, API keys) that has the Events (write) and Accounts (read) scopes.
Source  zernio-python/openapi.yaml:67295
body  application/json {apiKey: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, klaviyoAccountId?: string, testAccount?: boolean, accountName?: string, redirectUrl?: string}  Klaviyo account connected
400  BadRequest  Invalid request
401    Unauthorized, or Klaviyo did not accept the key (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Klaviyo could not confirm the key right now, so nothing was saved (code platform_api_error). Retry in a minute.
```

## connectMailchimpCredentials

```text
POST /v1/connect/mailchimp/credentials
Security  bearerAuth
Connect a Mailchimp account
Connect Mailchimp with an API key (Profile, Extras, API keys). The key ends with its data center, such as `-us6`.
Source  zernio-python/openapi.yaml:67361
body  application/json {apiKey: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, mailchimpAccountId?: string, accountName?: string, redirectUrl?: string}  Mailchimp account connected
400  BadRequest  Invalid request
401    Unauthorized, or Mailchimp did not accept the key (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Mailchimp could not confirm the key right now, so nothing was saved (code platform_api_error). Retry in a minute.
```

## connectPaddleCredentials

```text
POST /v1/connect/paddle/credentials
Security  bearerAuth
Connect a Paddle account
Connect Paddle Billing with an API key (Developer tools, Authentication) that has the Notification settings (write), Transactions (read) and Customers (read) permissions. A sandbox key connects the sandbox account.
Source  zernio-python/openapi.yaml:67428
body  application/json {apiKey: string, name?: string maxLength=100, profileId: string, redirect_url?: string}
200  application/json {accountId?: string, platformUserId?: string, accountName?: string, redirectUrl?: string}  Paddle account connected
400  BadRequest  Invalid request
401    Unauthorized, or Paddle did not accept the key (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Write access required.
409    The profile already holds a different Paddle account (code profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Paddle could not confirm the key or did not accept the webhook right now (code platform_api_error). Retry in a minute.
```

## connectChargebeeCredentials

```text
POST /v1/connect/chargebee/credentials
Security  bearerAuth
Connect a Chargebee site
Connect a Chargebee site with its name (the part of its URL before `.chargebee.com`) and a Full-Access API key (Settings, Configure Chargebee, API Keys). A test site (`<name>-test`) connects the same way.
Source  zernio-python/openapi.yaml:67506
body  application/json {site: string, apiKey: string, name?: string maxLength=100, profileId: string, redirect_url?: string}
200  application/json {accountId?: string, platformUserId?: string, accountName?: string, redirectUrl?: string}  Chargebee site connected
400  BadRequest  Invalid request
401    Unauthorized, or Chargebee did not accept the site and key (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Write access required.
409    The profile already holds a different Chargebee site (code profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Chargebee could not confirm the key or did not accept the webhook endpoint right now, for example because the site already holds five (code platform_api_error).
```

## connectCustomEndpointCredentials

```text
POST /v1/connect/custom-endpoint/credentials
Security  bearerAuth
Connect a custom endpoint
Connect your own HTTP endpoint as a conversions destination. It then works like any other destination: `GET /v1/ads/conversions/destinations` lists it, forwarding rules send to it with their filters, value rules, dedup and consent, and every send shows in the delivery log.
Source  zernio-python/openapi.yaml:67595
body  application/json {url: string maxLength=2048, headers?: object, signingSecret?: string maxLength=256, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, endpointId?: string, accountName?: string, signingSecret?: string, redirectUrl?: string}  Custom endpoint connected
400    Invalid request, or the endpoint did not accept the test event (code invalid_field_value, param url, with the reason).
401    Unauthorized.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectAttentiveCredentials

```text
POST /v1/connect/attentive/credentials
Security  bearerAuth
Connect an Attentive company
Connect Attentive with the API key of a custom app (Integrations, Custom apps) that can write Custom Events and eCommerce events.
Source  zernio-python/openapi.yaml:67722
body  application/json {apiKey: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, companyId?: string, accountName?: string, redirectUrl?: string}  Attentive company connected
400  BadRequest  Invalid request
401    Unauthorized, or Attentive did not accept the key (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Attentive could not confirm the key right now, so nothing was saved (code platform_api_error). Retry in a minute.
```

## connectImpactCredentials

```text
POST /v1/connect/impact/credentials
Security  bearerAuth
Connect an Impact program
Connect impact.com with an access token (Settings, API) that can read Campaigns and write Conversions, the program the conversions count in and the event type they count as.
Source  zernio-python/openapi.yaml:67787
body  application/json {accountSid: string, authToken: string, programId: string, eventTypeId: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, destinationId?: string, accountName?: string, redirectUrl?: string}  Impact program connected
400  BadRequest  Invalid request
401    Unauthorized, or Impact did not accept the Account SID and Auth Token (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Impact could not confirm the credentials right now, so nothing was saved (code platform_api_error). Retry in a minute.
```

## connectAwinCredentials

```text
POST /v1/connect/awin/credentials
Security  bearerAuth
Connect an Awin advertiser
Connect Awin with your advertiser id and an API key (Settings, User settings, API credentials).
Source  zernio-python/openapi.yaml:67864
body  application/json {apiKey: string, advertiserId: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, advertiserId?: string, accountName?: string, redirectUrl?: string}  Awin advertiser connected
400  BadRequest  Invalid request
401    Unauthorized, or Awin did not accept the key for this advertiser (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Awin could not confirm the key right now, so nothing was saved (code platform_api_error). Retry in a minute.
```

## connectTradeDeskAdsCredentials

```text
POST /v1/connect/tradedesk-ads/credentials
Security  bearerAuth
Connect a Trade Desk tracking tag
Connect a Trade Desk advertiser and the tracking tag your conversions count against, for the Real-Time Conversions API. The API takes no secret, so nothing secret is stored: get the Advertiser ID from Advertiser Preferences and ask your Trade Desk representative for a Real-Time Conversion tracking tag.
Source  zernio-python/openapi.yaml:67933
body  application/json {advertiserId: string, trackerId: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, advertiserId?: string, trackerId?: string, accountName?: string, redirectUrl?: string}  Trade Desk tracking tag connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectTradeDeskAdsPartner

```text
POST /v1/connect/tradedesk-ads/partner
Security  bearerAuth
Connect a Trade Desk partner for ads management
Connects a Trade Desk partner with an API token for ads management. Sending conversions to a tracking tag is a separate connection: `POST /v1/connect/tradedesk-ads/credentials`.
Source  zernio-python/openapi.yaml:68006
body  application/json {partnerId: string, apiToken: string, adAccountIds?: array of string maxItems=500, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, partnerId?: string, accountName?: string, advertisers?: array of {id?: string, name?: string}, redirectUrl?: string}  Trade Desk partner connected
400  BadRequest  Invalid request
401    Unauthorized, or The Trade Desk refused the token or partner id (`invalid_credentials`).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
409    The profile already holds another Trade Desk partner.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The Trade Desk could not be reached to check the token. Nothing was saved.
```

## connectTaboolaAdsCredentials

```text
POST /v1/connect/taboola-ads/credentials
Security  bearerAuth
Connect a Taboola account
Connect a Taboola advertiser account by its numeric Account ID from Taboola Realize. Taboola's S2S postback takes no credential, so with the Account ID alone nothing secret is stored and nothing is checked with Taboola.
Source  zernio-python/openapi.yaml:68113
body  application/json {taboolaAccountId: string, clientId?: string, clientSecret?: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, taboolaAccountId?: string, accountName?: string, syncsMetrics?: boolean, redirectUrl?: string}  Taboola account connected
400    Invalid request, clientId sent without clientSecret (or the reverse), or Backstage API credentials that do not reach this Account ID (param taboolaAccountId).
401    Not authenticated, or Taboola refused the clientId and clientSecret (code invalid_credentials). Nothing was saved.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
409    This profile already has another Taboola account connected (code profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Taboola could not be reached to check the credentials. Nothing was saved.
```

## connectOutbrainAdsCredentials

```text
POST /v1/connect/outbrain-ads/credentials
Security  bearerAuth
Connect an Outbrain marketer
Connect an Outbrain marketer by its marketer id from Outbrain Amplify. Outbrain's server-to-server pixel takes no credential, so nothing secret is stored and nothing is checked with Outbrain.
Source  zernio-python/openapi.yaml:68209
body  application/json {outbrainMarketerId: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, outbrainMarketerId?: string, accountName?: string, redirectUrl?: string}  Outbrain marketer connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
409    This profile already has another Outbrain marketer connected (code profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectCriteoAdsCredentials

```text
POST /v1/connect/criteo-ads/credentials
Security  bearerAuth
Connect a Criteo partner
Connect a Criteo partner by its partner ID, the account your Criteo OneTag sets. Criteo's server-to-server website events endpoint takes no credential, so nothing secret is stored and nothing is checked with Criteo.
Source  zernio-python/openapi.yaml:68279
body  application/json {criteoPartnerId: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, criteoPartnerId?: string, accountName?: string, redirectUrl?: string}  Criteo partner connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
409    This profile already has another Criteo partner connected (code profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectSpotifyAdsCredentials

```text
POST /v1/connect/spotify-ads/credentials
Security  bearerAuth
Connect Spotify Ads conversions
Connect a Spotify Ads Conversions API connection with its Connection ID and the long-lived access token Spotify Ads Manager generates for it (Events, Connect data source, Conversions API, Generate token; Business Admins only). The token is stored encrypted.
Source  zernio-python/openapi.yaml:68348
body  application/json {accessToken: string, spotifyConnectionId: string format="uuid", name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, spotifyConnectionId?: string, accountName?: string, redirectUrl?: string}  Spotify Ads connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
409    This profile already has another Spotify Ads connection (code profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectQuoraAdsCredentials

```text
POST /v1/connect/quora-ads/credentials
Security  bearerAuth
Connect Quora Ads conversions
Connect a Quora Ads account with its Account ID and a Conversion API token from Quora Ads Manager (Conversion API tab, Generate Token). The token is stored encrypted.
Source  zernio-python/openapi.yaml:68427
body  application/json {accessToken: string, quoraAccountId: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, quoraAccountId?: string, accountName?: string, redirectUrl?: string}  Quora Ads connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
409    This profile already has another Quora Ads connection (code profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectNextdoorAdsCredentials

```text
POST /v1/connect/nextdoor-ads/credentials
Security  bearerAuth
Connect Nextdoor Ads conversions
Connect a Nextdoor pixel with its pixel ID and a Conversions API access token. The token is stored encrypted.
Source  zernio-python/openapi.yaml:68505
body  application/json {accessToken: string, nextdoorPixelId: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, nextdoorPixelId?: string, accountName?: string, redirectUrl?: string}  Nextdoor Ads connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
409    This profile already has another Nextdoor Ads connection (code profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectAdRollAdsCredentials

```text
POST /v1/connect/adroll-ads/credentials
Security  bearerAuth
Connect AdRoll conversions
Connect an AdRoll advertisable with its Advertisable EID, its Pixel EID and the Server Access Token for the AdRoll Conversions and Events API. The token is stored encrypted.
Source  zernio-python/openapi.yaml:68585
body  application/json {accessToken: string, advertisableEid: string, pixelEid: string, name?: string maxLength=100, profileId: string, state?: string, redirect_url?: string}
200  application/json {accountId?: string, advertisableEid?: string, pixelEid?: string, accountName?: string, redirectUrl?: string}  AdRoll connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
409    This profile already has another AdRoll advertisable connected (code profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectWhopAdsCredentials

```text
POST /v1/connect/whop-ads/credentials
Security  bearerAuth
Connect a Whop account
Connect a Whop account with an Account API key from the Whop dashboard (Developer >
API keys). The key only has to be able to read its own account: Zernio calls
`GET /accounts/me` once to learn the account id (`biz_...`) and name, then stores the key.
Source  zernio-python/openapi.yaml:68670
body  application/json {apiKey: string, profileId: string, state?: string, redirect_url?: string format="uri"}
200  application/json {accountId?: string, whopAccountId?: string, accountName?: string, salesWebhookRegistered?: boolean, redirectUrl?: string}  Whop account connected
400  BadRequest  Invalid request
401    Unauthorized, or the API key could not read its Whop account (code invalid_credentials).
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
409    The profile already has a different Whop account connected (code PROFILE_PLATFORM_CONFLICT).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectWhatsAppCredentials

```text
POST /v1/connect/whatsapp/credentials
Security  bearerAuth
Connect WhatsApp via credentials
Connect a WhatsApp Business Account by providing Meta credentials directly. This is the headless alternative to the Embedded Signup browser flow.
Source  zernio-python/openapi.yaml:68749
body  application/json {profileId: string, accessToken: string, wabaId: string, phoneNumberId: string, pin?: string, oauthAppId?: string}
200  application/json {message?: string, registrationWarning?: string, webhookNotice?: string, webhookWarning?: string, account?: {accountId?: string, platform?: string enum=["whatsapp"], username?: string, displayName?: string, isActive?: boolean, phoneNumber?: string, verifiedName?: string, qualityRating?: string}}  WhatsApp connected successfully
400    Invalid request. Missing fields, a `pin` that is not 6 digits, or the
phoneNumberId was not found in the specified WABA. If the phone was not
found, the response includes availablePhoneNumbers to help identify the
correct ID.
401    Invalid or expired access token
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Profile limit exceeded for this plan.
409    Conflict with an existing connection. A number can only be live on one profile. Cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listWhatsAppPhoneNumbers

```text
GET /v1/connect/whatsapp/select-phone-number
Security  bearerAuth
List numbers for selection
Fetch the WhatsApp phone numbers available across the user's WhatsApp Business Accounts (WABAs) after a headless OAuth flow.
Source  zernio-python/openapi.yaml:68878
query profileId  string
query tempToken?  string
header X-Temp-Token?  string
query connectFlow?  string
header X-Connect-Token?  string
200  application/json {phoneNumbers?: array of {id?: string, display_phone_number?: string, verified_name?: string, quality_rating?: string, name_status?: string, messaging_limit_tier?: string, wabaId?: string, wabaName?: string}}  Phone numbers fetched successfully
400    Missing profileId, or none of tempToken, the X-Temp-Token header or connectFlow
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to fetch phone numbers (Meta API error, expired token, or insufficient permissions)
```

## completeWhatsAppPhoneSelection

```text
POST /v1/connect/whatsapp/select-phone-number
Security  bearerAuth
Complete number selection
Bind a specific WhatsApp phone number to the Zernio profile after the user picks one from `listWhatsAppPhoneNumbers`. Exchanges the short-lived OAuth token for a long-lived token, subscribes the WABA to webhooks, and creates the SocialAccount.
Source  zernio-python/openapi.yaml:68966
header X-Connect-Token?  string
header X-Temp-Token?  string
body  application/json {profileId: string, phoneNumberId: string, wabaId: string, tempToken?: string, connectFlow?: string, userProfile?: object, redirect_url?: string, acknowledgeLiveOnAnotherApp?: boolean}
200  application/json {message?: string, redirect_url?: string, warning?: WhatsAppConnectWarning, account?: {accountId?: string, platform?: string enum=["whatsapp"], username?: string, displayName?: string, isActive?: boolean, selectedPhoneNumber?: string}}  Phone number connected successfully
400    Missing required fields (profileId, phoneNumberId, wabaId), or none of tempToken, the X-Temp-Token header or connectFlow
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Profile limit exceeded for the user's plan (PROFILE_LIMIT_EXCEEDED)
404    Selected phone number not found in the specified WABA
409    Conflict with an existing connection. A number can only be live on one profile. One of:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to bind phone number
```

## connectWhatsAppEmbeddedSignup

```text
POST /v1/connect/whatsapp/embedded-signup
Security  bearerAuth
Connect WhatsApp from Embedded Signup
Exchange the authorization code Meta's Embedded Signup popup returned.
Source  zernio-python/openapi.yaml:69079
header X-Connect-Token?  string
body  application/json {code: string, profileId: string, wabaId?: string, phoneNumberId?: string, isCoexistence?: boolean, expectedPhoneNumber?: string, redirect_url?: string, echoConnectToken?: boolean}
200  application/json {message?: string, account?: {accountId?: string, platform?: string enum=["whatsapp"], username?: string, displayName?: string, isActive?: boolean, selectedPhoneNumber?: string}, redirectUrl?: string, warning?: WhatsAppConnectWarning}  Number connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    The number is already connected on another profile or team
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppSdkConfig

```text
GET /v1/connect/whatsapp/sdk-config
Security  bearerAuth
Get Embedded Signup SDK config
Returns the Meta app id and Embedded Signup configuration id the Zernio-hosted signup page uses to open Meta's popup.
Source  zernio-python/openapi.yaml:69148
header X-Connect-Token?  string
200  application/json {appId: string, configId: string, branding: {brandName?: ['string', 'null'], primaryColor?: ['string', 'null'], language?: ['string', 'null'] enum=["en", "es", "pt-BR", null]}}  Meta app configuration for Embedded Signup
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectDiscordChannel

```text
POST /v1/connect/discord
Security  bearerAuth
Connect a Discord channel
Finalize a Discord connect by binding channels to a profile. Served by a dedicated route, so it is not reachable through POST /v1/connect/{platform}. One connected account per channel: send channelIds to connect several channels of the server at once, or repeat the call with a different channelId.
Source  zernio-python/openapi.yaml:69192
body  application/json {guildId: string, channelId?: string, channelIds?: array of string minItems=1 maxItems=25, profileId: string, redirect_url?: string}
200    Channel connected
400  BadRequest  Invalid request
422    channelIds only. None of the channels could be connected; `details.failed` lists each one with its reason.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
404    Profile not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listSlackChannels

```text
GET /v1/connect/slack
Security  bearerAuth
List Slack channels for the channel picker
Serves the channel picker of the Slack connect flow. Slack's OAuth installs the bot into a workspace, not a channel, so after the redirect the caller lists the workspace's channels here and finalizes one with `POST /v1/connect/slack`.
Source  zernio-python/openapi.yaml:69233
query profileId  string
query pendingDataToken?  string minLength=16
query accountId?  string
query redirect_url?  string format="uri"
query scopes?  string
query purpose?  string enum=["notifications"]
200  application/json oneOf({team: {id?: string, name?: ['string', 'null'], icon?: ['string', 'null'] format="uri"}, channels: array of {id: string, name: string, isPrivate: boolean, isMember: boolean}}, {authUrl: string format="uri", state: string})  Channel list (picker mode), or the OAuth URL when neither `pendingDataToken` nor `accountId` is sent
400    Invalid profileId or accountId format, or pendingDataToken invalid, expired or issued for another profile (code: invalid_field_value)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No access to the profile, or Slack connections are temporarily unavailable (code: feature_not_available), or the connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS)
404    Profile not found (start-OAuth mode), or no active Slack account with that accountId for this user or their team (code: account_not_found)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectSlackChannel

```text
POST /v1/connect/slack
Security  bearerAuth
Connect a Slack channel
Finalize a Slack connect by creating the per-channel account. Served by a dedicated route, so it is not reachable through POST /v1/connect/{platform}. Send pendingDataToken for a first connect (the nonce from the OAuth redirect) or accountId to add another channel to a workspace already connected.
Source  zernio-python/openapi.yaml:69344
body  application/json {profileId: string, channelId?: string, channelIds?: array of string minItems=1 maxItems=25, redirect_url?: string, pendingDataToken?: string, accountId?: string}
200    Channel connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Slack connections are temporarily unavailable, or the connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS)
404    Profile not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    channelIds only. None of the channels could be connected; `details.failed` lists each one with its reason.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectLineCredentials

```text
POST /v1/connect/line/credentials
Security  bearerAuth
Connect LINE Official Account
Connect a LINE Official Account with the Channel ID and Channel secret of its Messaging API channel (LINE Official Account Manager > Settings > Messaging API, also shown in the LINE Developers Console under the channel's Basic settings).
Source  zernio-python/openapi.yaml:69387
body  application/json {channelId: string, channelSecret: string, state: string, redirect_url?: string format="uri"}
200  application/json {message?: string, account?: ConnectedMessagingAccount, webhook?: {url?: string format="uri", configured?: boolean, testSucceeded?: boolean, active?: ['boolean', 'null'], detail?: string, previousUrl?: string}, nextSteps?: array of string, redirectUrl?: string}  LINE connected
400    Invalid request. `code` is `invalid_field_value` with `param` `channelSecret` when LINE rejected the Channel ID and Channel secret.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWechatConnectUrl

```text
GET /v1/connect/wechat
Security  bearerAuth or connectToken
Get WeChat QR authorization URL
Connects a WeChat Official Account by QR code authorization through Zernio's WeChat Open Platform third-party platform. The account admin scans a QR code with WeChat and confirms; no AppSecret, IP whitelist or server configuration is needed, and messages reach Zernio as soon as the account is connected.
Source  zernio-python/openapi.yaml:69524
query profileId  string
query redirect_url?  string
query reconnectAccountId?  string
200  application/json {authUrl: string format="uri"}  Authorization URL
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    API key does not have access to this profile, the key is read-only, or the QR authorization is not available to this caller yet (`platform_not_available_yet`).
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectWechatCredentials

```text
POST /v1/connect/wechat/credentials
Security  bearerAuth
Connect WeChat Official Account
Connect a verified WeChat Official Account (Service Account) with its AppID and AppSecret (Weixin Official Accounts Platform > Settings and Development > Basic Configuration).
Source  zernio-python/openapi.yaml:69598
body  application/json {appId: string, appSecret: string, state: string, displayName?: string, redirect_url?: string format="uri"}
200  application/json {message?: string, account?: ConnectedMessagingAccount, server?: {url?: string format="uri", token?: string, encodingAESKey?: string, encryptionMode?: string enum=["safe"]}, ipWhitelist?: array of string, nextSteps?: array of string, redirectUrl?: string}  WeChat connected
400    Invalid request. `code` is `wechat_ip_not_whitelisted` when WeChat refused the call because Zernio's IPs are not on the account's API IP whitelist (`details.ips` lists them), and `invalid_field_value` with `param` set to `appId` or `appSecret` when WeChat rejected that value.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWechatIpWhitelist

```text
GET /v1/connect/wechat/ip-whitelist
Security  bearerAuth
Get WeChat IP whitelist
The IPs Zernio calls WeChat from. Add all of them to the Official Account's API IP whitelist before calling POST /v1/connect/wechat/credentials.
Source  zernio-python/openapi.yaml:69738
200  application/json {ips: array of string}  The IPs to whitelist
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTelegramConnectStatus

```text
GET /v1/connect/telegram
Security  bearerAuth
Generate Telegram code
Generate an access code (valid 15 minutes) for connecting a Telegram channel or group. Add the bot as admin, then send the code + @yourchannel to the bot. Poll PATCH /v1/connect/telegram to check status.
Source  zernio-python/openapi.yaml:69774
query profileId  string
query purpose?  string enum=["notifications"]
200  application/json {code?: string, expiresAt?: string format="date-time", expiresIn?: integer, botUsername?: string, instructions?: array of string}  Access code generated
400    Profile ID required or invalid format
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No access to this profile, or the connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS)
404    Profile not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Internal error
```

## initiateTelegramConnect

```text
POST /v1/connect/telegram
Security  bearerAuth
Connect Telegram directly
Connect a Telegram channel/group directly using the chat ID. Alternative to the access code flow. The bot must already be an admin in the channel/group.
Source  zernio-python/openapi.yaml:69840
body  application/json {chatId: string, profileId: string, purpose?: string enum=["notifications"]}
200  application/json {message?: string, account?: {_id?: string, platform?: string enum=["telegram"], username?: string, displayName?: string, isActive?: boolean, chatType?: string enum=["channel", "group", "supergroup", "private"]}}  Telegram channel connected successfully
400    Chat ID required, bot not admin, or cannot access chat
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No access to this profile, or the connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS)
404    Profile not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Internal error
```

## completeTelegramConnect

```text
PATCH /v1/connect/telegram
Security  bearerAuth
Check Telegram status
Poll this endpoint to check if a Telegram access code has been used to connect a channel/group. Recommended polling interval: 3 seconds.
Status values: pending (waiting for user), connected (channel/group linked), expired (generate a new code).
Source  zernio-python/openapi.yaml:69902
query code  string
200  application/json oneOf({status?: string enum=["pending"], expiresAt?: string format="date-time", expiresIn?: integer}, {status?: string enum=["connected"], chatId?: string, chatTitle?: string, chatType?: string enum=["channel", "group", "supergroup"], account?: {_id?: string, platform?: string, username?: string, displayName?: string}}, {status?: string enum=["expired"], message?: string})  Connection status
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connect token was issued for a different profile or platform (INSUFFICIENT_PERMISSIONS).
404    Code not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Internal error
```

## getPageWebhookSubscription

```text
GET /v1/accounts/{accountId}/webhook-subscription
Security  bearerAuth
Read an account's webhook subscription
Returns the webhook fields Zernio's app is subscribed to on the connected Page, read live from Meta.
Use it to confirm `leadgen` is present: a Page missing it keeps delivering every other event while
lead ads stop arriving, with nothing to indicate it.
Source  zernio-python/openapi.yaml:69983
path accountId  string
200  application/json {pageId?: string, appSubscribed?: boolean, leadgen?: boolean, subscribedFields?: array of string, warning?: ['string', 'null'], instagramUserId?: string, subscriptionId?: ['string', 'null'], missingFields?: array of string}  The Page's current subscription
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The Facebook connection has no selected Page, or the Instagram account connected through Facebook Login, is disconnected, or has no access token
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## resyncPageWebhookSubscription

```text
POST /v1/accounts/{accountId}/webhook-subscription
Security  bearerAuth
Re-subscribe an account to Zernio's webhooks
Re-sends the full field set to Meta and returns the subscription read back afterwards.
Meta only honours the field set sent at subscribe time, so a Page connected before a field
existed stays without it until this runs. The response reflects what Meta actually granted,
not what was requested.
Source  zernio-python/openapi.yaml:70029
path accountId  string
200  application/json {resubscribed?: boolean, pageId?: string, appSubscribed?: boolean, leadgen?: boolean, subscribedFields?: array of string, warning?: ['string', 'null'], instagramUserId?: string, subscriptionId?: ['string', 'null'], previousSubscriptionId?: ['string', 'null'], recreated?: boolean, missingFields?: array of string}  The subscription after re-subscribing
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The Facebook connection has no selected Page, or the Instagram account connected through Facebook Login, is disconnected, or has no access token
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the subscription, or (Instagram) the account has no webhook subscription right now
```

## getFacebookPages

```text
GET /v1/accounts/{accountId}/facebook-page
Security  bearerAuth
List Facebook pages
Returns all Facebook Pages the connected account has access to, including the currently selected Page and the Instagram professional account linked to each Page.
Source  zernio-python/openapi.yaml:70237
path accountId  string
query refresh?  boolean
200  application/json {pages?: array of {id?: string, name?: string, username?: string, category?: string, fan_count?: integer, instagramAccount?: {id?: string, username?: ['string', 'null']}}, selectedPageId?: ['string', 'null'], cached?: boolean}  Pages list
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found, or not a facebook or metaads account
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateFacebookPage

```text
PUT /v1/accounts/{accountId}/facebook-page
Security  bearerAuth
Update Facebook page
Switch which Facebook Page is active for a connected account.
Source  zernio-python/openapi.yaml:70314
path accountId  string
body  application/json {selectedPageId: string}
200  application/json {message?: string, selectedPage?: {id?: string, name?: string}}  Page updated
400    Page not in available pages, missing selectedPageId, or a classic metaads connection (no default Page)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found, or not a facebook or metaads account
409    Another account on this profile is already connected to that destination (profile_platform_conflict), or the Page has no stored access token (reconnect_required).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getLinkedInOrganizations

```text
GET /v1/accounts/{accountId}/linkedin-organizations
Security  bearerAuth
List LinkedIn orgs
Returns LinkedIn organizations (company pages) the connected account has admin access to.
Source  zernio-python/openapi.yaml:70743
path accountId  string
200  application/json {organizations?: array of {id?: string, name?: string, vanityName?: string, localizedName?: string}}  Organizations list
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateLinkedInOrganization

```text
PUT /v1/accounts/{accountId}/linkedin-organization
Security  bearerAuth
Switch LinkedIn account type
Switch a LinkedIn account between personal profile and organization (company page) posting.
Source  zernio-python/openapi.yaml:71272
path accountId  string
body  application/json {accountType: string enum=["personal", "organization"], selectedOrganization?: object}
200  application/json {message?: string, accountType?: string enum=["personal", "organization"], accountName?: string}  Account updated
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found.
409    Another account on this profile is already connected to that destination (profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPinterestBoards

```text
GET /v1/accounts/{accountId}/pinterest-boards
Security  bearerAuth
List Pinterest boards
Returns the boards available for a connected Pinterest account. Use this to get a board ID when creating a Pinterest post.
Source  zernio-python/openapi.yaml:72472
path accountId  string
200  application/json {boards?: array of {id?: string, name?: string, description?: string, privacy?: string}}  Boards list
400    Not a Pinterest account
401    Missing or invalid API key (missing_credentials / invalid_credentials), or the stored Pinterest token was revoked or expired (reconnect_required): reconnect the account.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found.
409    The account has no stored access token (ads_connection_required). Reconnect it.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Pinterest rejected or failed the request.
```

## updatePinterestBoards

```text
PUT /v1/accounts/{accountId}/pinterest-boards
Security  bearerAuth
Set default Pinterest board
Sets the default board used when publishing pins for this account.
Source  zernio-python/openapi.yaml:72524
path accountId  string
body  application/json {defaultBoardId: string, defaultBoardName?: string}
200  application/json {message?: string, account?: SocialAccount}  Default board set
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createPinterestBoard

```text
POST /v1/accounts/{accountId}/pinterest-boards
Security  bearerAuth
Create Pinterest board
Creates a new board on the connected Pinterest account. The returned board ID can be used immediately as `platformSpecificData.boardId` when creating a Pinterest post.
Source  zernio-python/openapi.yaml:72573
path accountId  string
body  application/json {name: string, description?: string, privacy?: string enum=["PUBLIC", "PROTECTED", "SECRET"] default="PUBLIC"}
201  application/json {board?: {id?: string, name?: string, description?: string, privacy?: string, url?: string}}  Board created
400    Invalid request or not a Pinterest account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Pinterest rejected the request (e.g. duplicate board name)
```

## getYoutubeCaptions

```text
GET /v1/accounts/{accountId}/youtube-captions
Security  bearerAuth
Get a YouTube video transcript
Returns the caption track YouTube already holds for one of the connected channel's own videos, as plain text plus timed cues. Use it instead of downloading and transcribing the video yourself.
Source  zernio-python/openapi.yaml:72640
path accountId  string
query videoId  string
query language?  string
query format?  string enum=["json", "srt"] default="json"
query refresh?  boolean default=false
200  application/json {accountId?: string, videoId?: string, language?: string, trackId?: string, trackKind?: string enum=["asr", "standard"], source?: string enum=["cache", "youtube"], fetchedAt?: string format="date-time", text?: string, cues?: array of {start?: number, end?: number, text?: string}, srt?: string, availableTracks?: array of {trackId?: string, language?: string, trackKind?: string enum=["asr", "standard"], name?: string}}  The transcript.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found, the video does not belong to this channel (`video_not_found`), or the video has no caption track in the requested language (`captions_not_found`).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getYoutubePlaylists

```text
GET /v1/accounts/{accountId}/youtube-playlists
Security  bearerAuth
List YouTube playlists
Returns the playlists available for a connected YouTube account. Use this to get a playlist ID when creating a YouTube post with the playlistId field.
Source  zernio-python/openapi.yaml:72768
path accountId  string
200  application/json {playlists?: array of {id?: string, title?: string, description?: string, privacy?: string enum=["public", "private", "unlisted"], itemCount?: integer, thumbnailUrl?: string}, defaultPlaylistId?: ['string', 'null']}  Playlists list
400    Not a YouTube account
401    Missing or invalid API key (missing_credentials / invalid_credentials), or the stored YouTube token was revoked or expired (reconnect_required): reconnect the account.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createYoutubePlaylist

```text
POST /v1/accounts/{accountId}/youtube-playlists
Security  bearerAuth
Create YouTube playlist
Creates an empty playlist on the connected YouTube channel. Requires a title; privacy defaults to private.
Source  zernio-python/openapi.yaml:72823
path accountId  string
body  application/json {title: string minLength=1, description?: string, privacy?: string enum=["private", "public", "unlisted"] default="private"}
201  application/json {playlist: {id: string, title: string, description: string, privacy: string enum=["private", "public", "unlisted"], itemCount: integer, thumbnailUrl: string}}  Playlist created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    API key lacks access to the account or YouTube denied permission.
404    Account not found or inaccessible.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    YouTube rate limit exceeded.
502    YouTube request failed. Check existing playlists before retrying, because the playlist may have been created.
```

## updateYoutubeDefaultPlaylist

```text
PUT /v1/accounts/{accountId}/youtube-playlists
Security  bearerAuth
Set default YouTube playlist
Sets the default playlist used when publishing videos for this account. When a post does not specify a playlistId, the default playlist is not automatically used (it is stored for client-side convenience).
Source  zernio-python/openapi.yaml:72901
path accountId  string
body  application/json {defaultPlaylistId: string minLength=1, defaultPlaylistName?: string}
200  application/json {success?: boolean}  Default playlist set
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getGmbLocations

```text
GET /v1/accounts/{accountId}/gmb-locations
Security  bearerAuth
List Google Business Profile locations
Returns Google Business Profile locations the connected account can access, plus the currently selected location.
Source  zernio-python/openapi.yaml:72945
path accountId  string
query search?  string
query filter?  string
query limit?  integer default=100 minimum=1 maximum=500
200  application/json {locations?: array of {id?: string, name?: string, accountId?: string, accountName?: string, address?: string, category?: string, websiteUrl?: string, storeCode?: string}, hasMore?: boolean, selectedLocationId?: string}  Locations list
400    Invalid query parameter (e.g. limit out of range), or Google rejected the filter or search expression. In the second case `code` is `invalid_field_value`, `param` is `filter` (or `search` when only search was sent) and `error` quotes Google's reason.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Google refused access to one of the Business Profile accounts the connection can see (`code` is `platform_api_error`).
404    Account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## updateGmbLocation

```text
PUT /v1/accounts/{accountId}/gmb-locations
Security  bearerAuth
Update Google Business Profile location
Switch which Google Business Profile location is active for a connected account.
Source  zernio-python/openapi.yaml:73032
path accountId  string
body  application/json {selectedLocationId: string minLength=1, googleAccountId?: string minLength=1}
200  application/json {message?: string, selectedLocation?: {id?: string, name?: string}}  Location updated
400    Location not in available locations, or the provided googleAccountId is not one of the accounts this connection manages
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found.
409    Another account on this profile is already connected to that destination (profile_platform_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createGoogleBusinessLocation

```text
POST /v1/accounts/{accountId}/gmb-locations
Security  bearerAuth
Create Google Business Profile location
Creates a Google Business Profile listing under the Google account of this Zernio account and attaches it to this account, so verification, details, posts and reviews work on it right away.
Source  zernio-python/openapi.yaml:73099
path accountId  string
header Idempotency-Key?  string maxLength=255
body  application/json {title: string minLength=1, languageCode: string minLength=1, primaryCategory: string, additionalCategories?: array of string, storefrontAddress?: {regionCode: string, languageCode?: string, postalCode?: string, administrativeArea?: string, locality?: string, addressLines: array of string minItems=1}, serviceArea?: {businessType: string enum=["CUSTOMER_LOCATION_ONLY", "CUSTOMER_AND_BUSINESS_LOCATION"], regionCode?: string, places?: {placeInfos?: array of {placeName: string, placeId: string} maxItems=20}}, phone?: string, websiteUri?: string, description?: string, regularHours?: object, validateOnly?: boolean}
200  application/json {success?: boolean, accountId?: string, validateOnly?: boolean, location?: object, voiceOfMerchantState?: ['object', 'null']}  Listing created and attached (or validated, when `validateOnly` is true)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409    The account already has a location (code `profile_platform_conflict`), or the same `Idempotency-Key` is still processing; retry after a short backoff.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Google created the listing but it could not be attached to this account. The message names the created `locations/<id>`; attach it with `PUT /v1/accounts/{accountId}/gmb-locations`.
```

## searchGoogleBusinessLocations

```text
POST /v1/accounts/{accountId}/gmb-locations/search
Security  bearerAuth
Search existing Google listings
Searches Google Maps for listings that match a business name or a partial location, so you can check whether the business already exists before creating a new listing.
Source  zernio-python/openapi.yaml:73240
path accountId  string
body  application/json {query?: string minLength=1, location?: {title: string minLength=1, storefrontAddress?: object}, pageSize?: integer minimum=1 maximum=10}
200  application/json {success?: boolean, accountId?: string, googleLocations?: array of {name?: string, location?: object, requestAdminRightsUri?: string}}  Matching Google listings
400    Invalid request (neither or both of query and location, pageSize out of range, wrong platform, or Google rejected a field)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Read-only API key, or the key is not scoped to this account.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## assignGoogleBusinessLocation

```text
POST /v1/accounts/{accountId}/gmb-locations/assign
Security  bearerAuth
Assign Google Business Profile location to another profile
Connect a Google Business Profile location onto a DIFFERENT profile by reusing the OAuth grant from an already-connected Google Business Profile account, with no browser and no re-authorization.
Source  zernio-python/openapi.yaml:73328
path accountId  string
body  application/json {profileId: string, selectedLocationId: string, googleAccountId?: string}
200  application/json {message?: string, account?: {accountId?: string, platform?: string, username?: string, displayName?: string, isActive?: boolean, selectedLocationName?: string, selectedLocationId?: string}}  Location assigned to the target profile
400    Invalid body, selected location not found under the Google account, or the provided googleAccountId is not one of the accounts this connection manages
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Payment required, or target profile exceeds plan limit.
404    Source Google Business Profile account not found.
409    Conflict with an existing connection
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getRedditSubreddits

```text
GET /v1/accounts/{accountId}/reddit-subreddits
Security  bearerAuth
List Reddit subreddits
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:73934
path accountId  string
200  application/json {subreddits?: array of {id?: string, name?: string, title?: string, url?: string, over18?: boolean}, defaultSubreddit?: string}  Subreddits list
400    Not a Reddit account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## updateRedditSubreddits

```text
PUT /v1/accounts/{accountId}/reddit-subreddits
Security  bearerAuth
Set default subreddit
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:73992
path accountId  string
body  application/json {defaultSubreddit: string minLength=1}
200  application/json {success?: boolean}  Default subreddit set
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## getSubredditRules

```text
GET /v1/accounts/{accountId}/reddit-subreddits/{subreddit}/rules
Security  bearerAuth
Get subreddit rules
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:74038
path accountId  string
path subreddit  string
200  application/json {rules?: array of {kind?: string, shortName?: string, description?: string, violationReason?: string, createdUtc?: number, priority?: integer}, siteRules?: array of string}  Subreddit and site rules
400    Not a Reddit account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account or subreddit not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Reddit was unreachable or returned an unclassified error. Reddit 4xx statuses are forwarded as-is.
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## voteRedditThing

```text
POST /v1/accounts/{accountId}/reddit-vote
Security  bearerAuth
Vote on a Reddit post or comment
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:74109
path accountId  string
body  application/json {thingId: string, direction: integer enum=[1, 0, -1]}
200  application/json {success?: boolean}  Vote registered
400    Not a Reddit account, or invalid thingId/direction
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Reddit was unreachable or returned an unclassified error. Reddit 4xx statuses are forwarded as-is.
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## getRedditFlairs

```text
GET /v1/accounts/{accountId}/reddit-flairs
Security  bearerAuth
List subreddit flairs
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:74173
path accountId  string
query subreddit  string minLength=1
200  application/json {flairs?: array of {id?: string, text?: string, textColor?: string, backgroundColor?: string}}  Flairs list
400    Not a Reddit account or missing subreddit parameter
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## setRedditPostFlair

```text
POST /v1/accounts/{accountId}/reddit-flairs
Security  bearerAuth
Set Reddit post flair
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:74228
path accountId  string
body  application/json {subreddit: string minLength=1, postId: string minLength=1, flairTemplateId: string minLength=1, text?: string}
200  application/json {success?: boolean}  Flair applied
400    Not a Reddit account, or missing subreddit/postId/flairTemplateId
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Reddit was unreachable or returned an unclassified error. Reddit 4xx statuses (e.g. subreddit does not allow user flair selection) are forwarded as-is.
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## startMicrosoftAdminConsent

```text
GET /v1/connect/microsoft/admin-consent
Security  bearerAuth
Admin-consent link for a Microsoft tenant
Returns the Microsoft Entra admin-consent link for the app, so a tenant administrator can grant mail or calendar access.
Source  zernio-python/openapi.yaml:81516
query accountId  string
query redirectUrl?  string format="uri"
200  application/json {data?: {adminConsentUrl?: string format="uri"}}  The link to hand to a tenant administrator
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createGoogleOrgConnection

```text
POST /v1/connect/google/org
Security  bearerAuth
Start a Google Workspace organization connection
Creates an organization connection for a Google Workspace domain. A super admin then delegates Zernio's client ID with the returned scopes, and you add mailboxes without each user signing in.
Source  zernio-python/openapi.yaml:81557
body  application/json {profileId: string, domain: string, scopes: array of string enum=["email", "calendar", "files", "contacts"], adminEmail?: string format="email", allowedEmails?: array of string}
201  application/json {data?: OrgConnection}  The connection, pending until verified
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  OrgConnectionForbidden  The key cannot write to the profile, the plan cannot take another account, or the address is not on `allowedEmails`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createMicrosoftOrgConnection

```text
POST /v1/connect/microsoft/org
Security  bearerAuth
Start a Microsoft 365 organization connection
Creates an organization connection for a Microsoft 365 tenant. An administrator opens `setup.adminConsentUrl` and approves Zernio's application permissions once, then you add mailboxes without each user signing in.
Source  zernio-python/openapi.yaml:81607
body  application/json {profileId: string, scopes: array of string enum=["email", "calendar", "files", "contacts"], allowedEmails?: array of string, redirectUrl?: string format="uri"}
201  application/json {data?: OrgConnection}  The connection, pending until an administrator consents
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  OrgConnectionForbidden  The key cannot write to the profile, the plan cannot take another account, or the address is not on `allowedEmails`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listOrgConnections

```text
GET /v1/org-connections
Security  bearerAuth
List organization connections
The Google Workspace and Microsoft 365 organization connections, newest first. Pass `profileId` to list one profile; omit it to list every profile the API key can access (a profile-restricted key or team member only sees its own profiles).
Source  zernio-python/openapi.yaml:81653
query profileId?  string
200  application/json {data?: array of OrgConnection}  The connections
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getOrgConnection

```text
GET /v1/org-connections/{orgConnectionId}
Security  bearerAuth
Get an organization connection
One organization connection with its status and setup instructions.
Source  zernio-python/openapi.yaml:81681
path orgConnectionId  string
200  application/json {data?: OrgConnection}  The connection
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateOrgConnection

```text
PATCH /v1/org-connections/{orgConnectionId}
Security  bearerAuth
Update an organization connection
Changes the allowlist or the Google directory admin.
Source  zernio-python/openapi.yaml:81704
path orgConnectionId  string
body  application/json {allowedEmails?: array of string, adminEmail?: ['string', 'null'] format="email"}
200  application/json {data?: OrgConnection}  The updated connection
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteOrgConnection

```text
DELETE /v1/org-connections/{orgConnectionId}
Security  bearerAuth
Delete an organization connection
Deletes the connection. Mailboxes added from it stay on the profile and answer `401` `reconnect_required` until you disconnect them or connect them another way.
Source  zernio-python/openapi.yaml:81740
path orgConnectionId  string
200  application/json {data?: {deleted?: boolean, mailboxAccountIds?: array of string}}  Deleted
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## verifyOrgConnection

```text
POST /v1/org-connections/{orgConnectionId}/verify
Security  bearerAuth
Verify an organization connection
Checks the administrator's grant and activates the connection.
Source  zernio-python/openapi.yaml:81771
path orgConnectionId  string
body?  application/json {email?: string format="email"}
200  application/json {data?: OrgConnection}  The active connection
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  OrgGrantIncomplete  `org_grant_incomplete`: the TXT record, the delegation, the consent or a permission is missing, or the connection is not active yet.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listOrgConnectionUsers

```text
GET /v1/org-connections/{orgConnectionId}/users
Security  bearerAuth
List an organization's users
The organization's users, 100 per page, with whether each is allowed and the `accountId` of those already added.
Source  zernio-python/openapi.yaml:81811
path orgConnectionId  string
query cursor?  string
200  application/json {data?: array of {id?: string, email?: string, name?: ['string', 'null'], allowed?: boolean, accountId?: ['string', 'null']}, nextCursor?: ['string', 'null']}  A page of users
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  OrgGrantIncomplete  `org_grant_incomplete`: the TXT record, the delegation, the consent or a permission is missing, or the connection is not active yet.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addOrgConnectionMailbox

```text
POST /v1/org-connections/{orgConnectionId}/mailboxes
Security  bearerAuth
Add a mailbox from an organization connection
Adds one mailbox from an active organization connection, with no sign-in from its user. It becomes a `google` or `microsoft` account on the connection's profile and works with every email, calendar, files and contacts endpoint.
Source  zernio-python/openapi.yaml:81852
path orgConnectionId  string
body  application/json {email: string format="email", name?: string}
200  application/json {data?: {_id?: string, platform?: string enum=["google", "microsoft"], username?: string, displayName?: string, profileId?: string, orgConnectionId?: string}}  The mailbox account
201  application/json {data?: {_id?: string, platform?: string enum=["google", "microsoft"], username?: string, displayName?: string, profileId?: string, orgConnectionId?: string}}  The mailbox account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  OrgConnectionForbidden  The key cannot write to the profile, the plan cannot take another account, or the address is not on `allowedEmails`.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  OrgGrantIncomplete  `org_grant_incomplete`: the TXT record, the delegation, the consent or a permission is missing, or the connection is not active yet.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Comments](02-comments.md)

Next · [Version 1 · Messages](04-messages.md)
