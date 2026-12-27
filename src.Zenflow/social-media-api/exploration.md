---
location: /Volumes/MacSSD/GitSources/src.Zernio/social-media-api
repository: git@github.com:zernio-dev/social-media-api.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 4bcefe0164a5381ce64c6830b1480fb7915a1a7a
language: TypeScript
---

# social-media-api · Recognize the compatibility interface

This TypeScript package preserves a familiar social publishing interface for applications migrating from Ayrshare. It has a separate request helper and route vocabulary.

```mermaid
flowchart TD
    N0_0["CreatePostOptions"] --> N0_1["post method"] --> N0_2["POST /post"] --> N0_3["Compatibility service"]
```

## Trace the boundary

A post can include platform names and media addresses. The wrapper forwards options as the body. Deletion uses the same path with a different method. Retry uses another route. None of these operations selects a ZernFlow conversation.

`social-media-api/src/index.ts:17`

```ts
export interface CreatePostOptions {
  post?: string;
  platforms?: string[];
  mediaUrls?: string[];
  isVideo?: boolean;
  scheduleDate?: string;
  title?: string;
  visibility?: string;
  shortenLinks?: boolean;
  notes?: string;
  firstComment?: string;
  idempotencyKey?: string;
  twitterOptions?: Record<string, any>;
  instagramOptions?: Record<string, any>;
```


`social-media-api/src/index.ts:313`

```ts
  setProfileKey(profileKey: string): void {
    this.profileKey = profileKey;
  }

  // ─── Core Post Methods ───

  async post(options: CreatePostOptions): Promise<PostResponse> {
    return this.request('/post', { method: 'POST', body: options });
  }

  async delete(options: DeletePostOptions): Promise<PostResponse> {
    return this.request('/post', { method: 'DELETE', body: options });
  }

  async getPost(options: GetPostOptions): Promise<HistoryItem> {
    return this.request(`/post/${options.id}`);
  }

  async retryPost(options: RetryPostOptions): Promise<PostResponse> {
    return this.request('/post/retry', { method: 'PUT', body: options });
  }
```


```mermaid
flowchart TD
    N0_0["Instance key"] --> N0_1["Authorization header"]
    N1_0["Selected profile"] --> N1_1["Profile-Key header"]
```

## What to check

**Key insight** The optional profile key lives on the instance. Reusing a mutable client across profile changes affects later requests. Check both headers when a post appears under the wrong profile.

`social-media-api/src/index.ts:595`

```ts
  private async request(path: string, options: RequestOptions = {}): Promise<any> {
    const { method = 'GET', body, headers = {} } = options;

    const requestHeaders: Record<string, string> = {
      'Authorization': `Bearer ${this.apiKey}`,
      'Content-Type': 'application/json',
      ...headers,
    };

    if (this.profileKey) {
      requestHeaders['Profile-Key'] = this.profileKey;
    }

    const fetchOptions: RequestInit = {
      method,
      headers: requestHeaders,
    };

    if (body && method !== 'GET') {
      fetchOptions.body = JSON.stringify(body);
    }

    const response = await fetch(`${BASE_URL}${path}`, fetchOptions);
```


## Reading order

- [Recognize the compatibility interface](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`4bcefe0164a5381ce64c6830b1480fb7915a1a7a` · TypeScript · MIT License

The source contains 12 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/social-media-api`.
