---
location: /Volumes/MacSSD/GitSources/src.Zernio/openapi-specs
repository: git@github.com:zernio-dev/openapi-specs.git
explored_at: 2026-12-26T15:56:32+00:00
revision: eb2afd5feea4627026068be4cd46e5abe1462c14
language: YAML
---

# openapi-specs · Distinguish platform contracts from Zernio operations

These OpenAPI files describe individual social platforms. Use them to understand which resources a provider exposes. The Zernio client addresses a different server.

```mermaid
flowchart TD
    N0_0["Instagram description"] --> N0_1["Graph server"] --> N0_2["Media resource"] --> N0_3["Comments"]
```

## Trace the boundary

Take an Instagram media item. The provider document nests comments under a media identifier. It nests replies under a comment identifier. Neither path takes the ZernFlow contact identifier. Check the server field before copying a path.

`openapi-specs/instagram.yaml:18`

```yaml
servers:
  - url: https://graph.instagram.com
    description: Instagram Graph API

security:
  - facebook_auth: []
```


`openapi-specs/instagram.yaml:165`

```yaml
  /{media-id}/comments:
    get:
      summary: Get media comments
      description: Returns comments for a media object
      operationId: getMediaComments
      tags: [Comments]
      parameters:
        - $ref: '#/components/parameters/media_id'
        - $ref: '#/components/parameters/fields_comment'
        - $ref: '#/components/parameters/limit'
        - $ref: '#/components/parameters/after'
      responses:
        '200':
          description: List of comments
```


```mermaid
flowchart TD
    N0_0["Media identifier"] --> N0_1["Comments collection"]
    N1_0["Comment identifier"] --> N1_1["Replies collection"]
```

## What to check

**Key insight** A unified comment call can hide provider-specific resource shapes. The definitions show those shapes. They cannot establish which internal calls Zernio makes or in what order.

`openapi-specs/instagram.yaml:262`

```yaml
  /{comment-id}/replies:
    get:
      summary: Get comment replies
      description: Returns replies to a comment
      operationId: getCommentReplies
      tags: [Comments]
      parameters:
        - name: comment-id
          in: path
          required: true
          schema:
            type: string
        - $ref: '#/components/parameters/fields_comment'
        - $ref: '#/components/parameters/limit'
      responses:
```


## Reading order

- [Distinguish platform contracts from Zernio operations](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`eb2afd5feea4627026068be4cd46e5abe1462c14` · YAML · MIT License

The source contains 20 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/openapi-specs`.
