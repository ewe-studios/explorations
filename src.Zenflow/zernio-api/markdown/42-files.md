# Version 1 · Files

The Files group contains 9 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Files operation"]
```


```mermaid
flowchart TD
    N0_0["listFiles"] --> N0_1["Success 200"]
    N1_0["Other responses for listFiles"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listFiles

```text
GET /v1/files
Security  bearerAuth
List files in a folder or search the drive
Lists the children of `folderId` (the root by default), folders first.
Source  zernio-python/openapi.yaml:81179
query accountId  string
query folderId?  string
query q?  string maxLength=200
query cursor?  string
query limit?  integer default=50 minimum=1 maximum=100
200  application/json {data?: array of FileItem, pagination?: {hasMore?: boolean, nextCursor?: ['string', 'null']}}  Files
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadFile

```text
POST /v1/files
Security  bearerAuth
Upload a file
Either `multipart/form-data` with the file under `file` plus `accountId`, `name` (defaults to the file name) and `parentId`, or JSON with a public `url` the file is fetched from (100 MB cap). Large files go through the provider's resumable upload.
Source  zernio-python/openapi.yaml:81220
body  application/json {accountId: string, name: string maxLength=255, contentType: string, parentId?: string, url: string format="uri", convertTo?: string enum=["application/vnd.google-apps.document", "application/vnd.google-apps.spreadsheet", "application/vnd.google-apps.presentation"]} or multipart/form-data {accountId: string, file: string format="binary", name?: string, parentId?: string, convertTo?: string}
201  application/json {data?: FileItem}  The stored file
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createFolder

```text
POST /v1/files/folders
Security  bearerAuth
Create a folder
Source  zernio-python/openapi.yaml:81268
body  application/json {accountId: string, name: string maxLength=255, parentId?: string}
201  application/json {data?: FileItem}  The folder
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createFilePickerSession

```text
POST /v1/files/picker-sessions
Security  bearerAuth
Create a hosted Google Picker session
Creates a hosted Google Picker session so your end user can grant Zernio access to Drive files.
Source  zernio-python/openapi.yaml:81302
body  application/json {accountId: string, redirectUrl?: string maxLength=2048 format="uri", fileIds?: array of string maxItems=50, mimeTypes?: array of string maxItems=30, multiselect?: boolean default=true}
201  application/json {data?: FilePickerSession}  The session
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getFile

```text
GET /v1/files/{fileId}
Security  bearerAuth
Get a file or folder
On Google Drive, a file Zernio neither created nor was given through Google Picker answers 404 `resource_not_found` with `details: { fileId, reason: file_not_granted }`; send the user through `POST /v1/files/picker-sessions` (pass the id in `fileIds` to show it first). The same 404 applies to download, update, trash and share-link.
Source  zernio-python/openapi.yaml:81367
path fileId  string
query accountId  string
200  application/json {data?: FileItem}  The item
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateFile

```text
PATCH /v1/files/{fileId}
Security  bearerAuth
Rename or move a file
`parentId` moves the item into another folder; `name` renames it. At least one is required.
Source  zernio-python/openapi.yaml:81394
path fileId  string
body  application/json {accountId: string, name?: string maxLength=255, parentId?: string}
200  application/json {data?: FileItem}  The updated item
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## trashFile

```text
DELETE /v1/files/{fileId}
Security  bearerAuth
Move a file to the trash
Drive trash or the OneDrive recycle bin; nothing is destroyed and the user can restore it on the provider.
Source  zernio-python/openapi.yaml:81431
path fileId  string
query accountId  string
200  application/json {data?: {id?: string, trashed?: boolean}}  Trashed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## downloadFile

```text
GET /v1/files/{fileId}/download
Security  bearerAuth
Download a file
Streams the bytes with `Content-Disposition: attachment`. Google Docs, Slides and Drawings arrive as PDF/PNG and Sheets as XLSX, named with the export extension. Folders answer 400.
Source  zernio-python/openapi.yaml:81463
path fileId  string
query accountId  string
200  application/octet-stream string format="binary"  The file bytes
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getFileShareLink

```text
GET /v1/files/{fileId}/share-link
Security  bearerAuth
Get an anyone-with-the-link share link
Grants read access to anyone holding the link (Drive `anyone` permission, OneDrive anonymous view link) and returns it. The grant stays until it is revoked on the provider.
Source  zernio-python/openapi.yaml:81488
path fileId  string
query accountId  string
200  application/json {data?: FileShareLink}  The link
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Feedback](41-feedback.md)

Next · [Version 1 · GMB Attributes](43-gmb-attributes.md)
