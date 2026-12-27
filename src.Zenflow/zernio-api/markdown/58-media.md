# Version 1 · Media

The Media group contains 2 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Media operation"]
```


```mermaid
flowchart TD
    N0_0["getMediaPresignedUrl"] --> N0_1["Success 200"]
    N1_0["Other responses for getMediaPresignedUrl"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getMediaPresignedUrl

```text
POST /v1/media/presign
Security  bearerAuth
Get upload URL
Get a presigned URL to upload files directly to cloud storage (up to 5GB). Returns an uploadUrl and publicUrl. PUT your file to the uploadUrl, then use the publicUrl in your posts. An empty or corrupt file is refused with 400 `media_empty_or_corrupt`.
Source  zernio-python/openapi.yaml:51259
body  application/json {filename: string, contentType: MediaContentType, size?: integer}
200  application/json {uploadUrl?: string format="uri", publicUrl?: string format="uri", key?: string, expiresIn?: integer}  Presigned URL generated successfully
400    Invalid request (missing filename, unsupported contentType, or size out of range)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## prepareMedia

```text
POST /v1/media/prepare
Security  bearerAuth
Prepare media for a platform
Turn any image or video into a version the target platform accepts, using the same per-platform processing Zernio runs before publishing.
Source  zernio-python/openapi.yaml:146353
body  application/json {url: string format="uri", target: string enum=["instagram", "instagram_story", "facebook", "facebook_reel", "facebook_story", "threads", "tiktok", "linkedin", "twitter", "bluesky", "pinterest", "reddit", "snapchat", "telegram", "googlebusiness", "youtube_thumbnail"]}
200  application/json {target: string, url: string format="uri", changed: boolean, mediaType: string enum=["image", "video"], originalSize: ['integer', 'null'], outputSize: ['integer', 'null']}  Prepared media
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
413    The video is over the 200MB this endpoint prepares.
422    The media could not be processed (for example a corrupt file).
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Logs](57-logs.md)

Next · [Version 1 · Mentions](59-mentions.md)
