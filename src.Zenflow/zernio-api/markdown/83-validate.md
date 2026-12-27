# Version 1 · Validate

The Validate group contains 4 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Validate operation"]
```


```mermaid
flowchart TD
    N0_0["validatePostLength"] --> N0_1["Success 200"]
    N1_0["Other responses for validatePostLength"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## validatePostLength

```text
POST /v1/tools/validate/post-length
Security  bearerAuth
Validate character count
Check weighted character count per platform and whether the text is within each platform's limit.
Source  zernio-python/openapi.yaml:41199
body  application/json {text: string}
200  application/json {text?: string, platforms?: object}  Character counts per platform
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## validatePost

```text
POST /v1/tools/validate/post
Security  bearerAuth
Validate post content
Dry-run the full post validation pipeline without publishing. Catches issues like missing media for Instagram/TikTok/YouTube, hashtag limits, invalid thread formats, Facebook Reel requirements, and character limit violations.
Source  zernio-python/openapi.yaml:41272
body  application/json {content?: string, platforms: array of {platform: string enum=["twitter", "instagram", "tiktok", "youtube", "facebook", "linkedin", "bluesky", "threads", "reddit", "pinterest", "telegram", "snapchat", "googlebusiness", "discord", "slack"], accountId?: string, customContent?: string, platformSpecificData?: object, customMedia?: array of MediaItem}, mediaItems?: array of MediaItem}
200  application/json oneOf({valid?: boolean, message?: string, warnings?: array of {platform?: string, warning?: string}}, {valid?: boolean, errors?: array of {platform?: string, error?: string, code?: string enum=["MEDIA_UNDECODABLE"]}, warnings?: array of {platform?: string, warning?: string}})  Validation result
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## validateMedia

```text
POST /v1/tools/validate/media
Security  bearerAuth
Validate media URL
Check that a media URL is reachable and that its bytes are a real image, video or PDF, then return metadata (detected format, file size, dimensions) plus per-platform size limit comparisons.
Source  zernio-python/openapi.yaml:41371
body  application/json {url: string format="uri"}
200  application/json {valid?: boolean, url?: string format="uri", error?: string, code?: string enum=["MEDIA_UNDECODABLE", "MEDIA_URL_UNREACHABLE", "MEDIA_URL_NOT_ALLOWED"], contentType?: string, size?: ['integer', 'null'], sizeFormatted?: string, type?: string enum=["image", "video", "document"], format?: string, width?: integer, height?: integer, inspection?: string enum=["decoded", "header"], platformLimits?: object}  Media validation result
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## validateSubreddit

```text
GET /v1/tools/validate/subreddit
Security  bearerAuth
Check subreddit existence
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:41450
query name  string
query accountId?  string
200  application/json oneOf({exists?: boolean, subreddit?: {name?: string, title?: string, description?: string, subscribers?: integer, isNSFW?: boolean, type?: string enum=["public", "private", "restricted"], allowImages?: boolean, allowVideos?: boolean}}, {exists?: boolean, error?: string})  Subreddit lookup result
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Users](82-users.md)

Next · [Version 1 · Verify](84-verify.md)
