---
location: /Volumes/MacSSD/GitSources/src.Zernio/zernio-dify-plugin
repository: git@github.com:zernio-dev/zernio-dify-plugin.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 190d04655a6cb58716c00c8dd6341366299f2e34
language: Python
---

# zernio-dify-plugin · Turn Dify inputs into an inbox request

The Dify plugin exposes individual tools for accounts, posts, analytics, comments and conversations. Each tool pairs a declaration with a Python implementation.

```mermaid
flowchart TD
    N0_0["Dify workflow"] --> N0_1["Tool parameters"] --> N0_2["Python validation"] --> N0_3["Shared client"]
```

## Trace the boundary

Give send_message conversation_id R8 and account_id A7. An empty message is valid when an attachment is present. A signed link ending in .mp4 before the query becomes a video. An unknown suffix becomes a file. The tool encodes R8 as one path segment and emits a structured result.

`zernio-dify-plugin/tools/send_message.py:10`

```py
EXTENSION_TYPES = {
    "image": (".jpg", ".jpeg", ".png", ".gif", ".webp"),
    "video": (".mp4", ".mov", ".webm"),
    "audio": (".mp3", ".ogg", ".m4a", ".wav", ".aac"),
}


def attachment_type(url: str) -> str:
    path = url.split("?", 1)[0].lower()
    for kind, extensions in EXTENSION_TYPES.items():
        if path.endswith(extensions):
            return kind
    return "file"
```


`zernio-dify-plugin/tools/send_message.py:25`

```py
class SendMessageTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        conversation_id = clean(tool_parameters.get("conversation_id"))
        account_id = clean(tool_parameters.get("account_id"))
        message = clean(tool_parameters.get("message"))
        attachment_url = clean(tool_parameters.get("attachment_url"))
        if not conversation_id or not account_id:
            raise ValueError("conversation_id and account_id are required.")
        if not message and not attachment_url:
            raise ValueError("Add a message, an attachment_url, or both.")
```


```mermaid
flowchart TD
    N0_0["Missing account"] --> N0_1["Local ValueError"]
    N1_0["Valid input"] --> N1_1["Build accountId and attachment fields"] --> N1_2["Version 1 send"]
```

## What to check

**Key insight** The tool uses the same version 1 route shape as the flow engine. It owns its own credential and validation. A successful tool invocation creates no ZernFlow session. Check the remote thread for the common result.

`zernio-dify-plugin/tools/send_message.py:36`

```py
        body: dict[str, Any] = {"accountId": account_id}
        if message:
            body["message"] = message
        if attachment_url:
            body["attachmentUrl"] = attachment_url
            body["attachmentType"] = attachment_type(attachment_url)

        client = client_from_credentials(self.runtime.credentials)
        result = client.post(f"/v1/inbox/conversations/{quote(conversation_id, safe='')}/messages", body)
        yield self.create_json_message(result)
```


`zernio-dify-plugin/zernio_client/__init__.py:10`

```py
BASE_URL = "https://zernio.com/api"
USER_AGENT = "zernio-dify-plugin/0.1.0"
DEFAULT_TIMEOUT = 60


class ZernioAPIError(Exception):
    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code
```


## Distinguish credential validation, posting and retry

The provider tests the key against users/me with a 20-second timeout. Status 401 or 403 becomes an invalid-key message. The tool client normally uses 60 seconds. Its post helper requests a fresh write key for each call. Repeating the workflow creates another key. An earlier timeout therefore needs a history check.

For publishing, the default mode is draft. Sending now requires account identifiers. Scheduling also requires scheduled_for. Queue mode uses the supplied profile or the first account's profile. The code looks up the accounts before constructing the platform list.

The conversation and comment tools form different pairs. List conversations before listing messages. List commented posts before listing comments. A public reply accepts a post and optional comment identifier. The analytics tool requests a summary with a default limit of 20 and a maximum of 100.


`zernio-dify-plugin/provider/zernio.py:9`

```py
class ZernioProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        """Check the API key against GET /v1/users/me."""
        try:
            ZernioClient(credentials.get("api_key", ""), timeout=20).get("/v1/users/me")
        except ZernioAPIError as exc:
            if exc.status_code in (401, 403):
                raise ToolProviderCredentialValidationError("Invalid Zernio API key.") from None
            raise ToolProviderCredentialValidationError(str(exc)) from None
```



`zernio-dify-plugin/zernio_client/__init__.py:65`

```py
        headers = {}
        if idempotent:
            headers["Idempotency-Key"] = str(uuid.uuid4())
        try:
            response = self._session.request(
                method,
                f"{BASE_URL}{path}",
                params=drop_none(params or {}),
                json=json,
                headers=headers,
                timeout=self._timeout,
            )
        except requests.RequestException as exc:
            raise ZernioAPIError(f"Could not reach the Zernio API: {exc.__class__.__name__}") from None
```



`zernio-dify-plugin/zernio_client/__init__.py:101`

```py
    def post(self, path: str, body: dict[str, Any], **params: Any) -> Any:
        return self.request("POST", path, params=params, json=body, idempotent=True)
```



`zernio-dify-plugin/tools/create_post.py:12`

```py
        client = client_from_credentials(self.runtime.credentials)
        mode = clean(tool_parameters.get("mode")) or "draft"
        content = clean(tool_parameters.get("content"))
        account_ids = split_list(tool_parameters.get("account_ids"))
        media_urls = split_list(tool_parameters.get("media_urls"))
        scheduled_for = clean(tool_parameters.get("scheduled_for"))
        profile_id = clean(tool_parameters.get("profile_id"))

        if not content and not media_urls:
            raise ValueError("Add content, media_urls, or both.")
        if mode != "draft" and not account_ids:
            raise ValueError("account_ids is required unless mode is draft. Use List Accounts to find them.")
        if mode == "schedule" and not scheduled_for:
            raise ValueError("scheduled_for is required when mode is schedule.")

        platforms = []
        first_profile = None
        if account_ids:
            accounts = {a.get("_id"): a for a in client.get("/v1/accounts").get("accounts", [])}
            for account_id in account_ids:
                account = accounts.get(account_id)
                if not account:
                    raise ZernioAPIError(f"Account {account_id} was not found. Use List Accounts to get valid IDs.", 404)
                platforms.append({"platform": account.get("platform"), "accountId": account_id})
                if first_profile is None:
                    profile = account.get("profileId")
```



`zernio-dify-plugin/tools/create_post.py:50`

```py
        if mode == "now":
            body["publishNow"] = True
        elif mode == "schedule":
            body["scheduledFor"] = scheduled_for
        elif mode == "queue":
            body["queuedFromProfile"] = profile_id or first_profile
        else:
            body["isDraft"] = True
            if profile_id and not platforms:
                body["profileId"] = profile_id

        body = {k: v for k, v in body.items() if v is not None}
        result = client.post("/v1/posts", body)
        yield self.create_json_message(result)
```



`zernio-dify-plugin/tools/list_accounts.py:43`

```py
        result = client.get("/v1/accounts", **params)
        accounts = [summarize_account(a) for a in result.get("accounts", [])]
        yield self.create_json_message({"accounts": accounts, "count": len(accounts)})
```



`zernio-dify-plugin/tools/list_posts.py:13`

```py
        result = client.get(
            "/v1/posts",
            status=clean(tool_parameters.get("status")),
            platform=clean(tool_parameters.get("platform")),
            accountId=clean(tool_parameters.get("account_id")),
            fromDate=clean(tool_parameters.get("from_date")),
            toDate=clean(tool_parameters.get("to_date")),
            search=clean(tool_parameters.get("search")),
            limit=to_limit(tool_parameters.get("limit"), 20, 100),
            view="summary",
        )
```



`zernio-dify-plugin/tools/list_conversations.py:13`

```py
        result = client.get(
            "/v1/inbox/conversations",
            platform=clean(tool_parameters.get("platform")),
            accountId=clean(tool_parameters.get("account_id")),
            unread="true" if tool_parameters.get("unread_only") else None,
            limit=to_limit(tool_parameters.get("limit"), 20, 100),
        )
        yield self.create_json_message(result)
```



`zernio-dify-plugin/tools/list_messages.py:17`

```py
        result = client.get(
            f"/v1/inbox/conversations/{quote(conversation_id, safe='')}/messages",
            accountId=clean(tool_parameters.get("account_id")),
            limit=to_limit(tool_parameters.get("limit"), 20, 100),
            sortOrder="desc",
        )
        yield self.create_json_message(result)
```



`zernio-dify-plugin/tools/list_commented_posts.py:14`

```py
        result = client.get(
            "/v1/inbox/comments",
            platform=clean(tool_parameters.get("platform")),
            accountId=clean(tool_parameters.get("account_id")),
            minComments=int(min_comments) if min_comments not in (None, "") else None,
            limit=to_limit(tool_parameters.get("limit"), 20, 100),
            view="summary",
        )
        yield self.create_json_message(result)
```



`zernio-dify-plugin/tools/list_comments.py:18`

```py
        result = client.get(
            f"/v1/inbox/comments/{quote(post_id, safe='')}",
            accountId=account_id,
            commentId=clean(tool_parameters.get("comment_id")),
            limit=to_limit(tool_parameters.get("limit"), 25, 100),
            view="summary",
        )
        yield self.create_json_message(result)
```



`zernio-dify-plugin/tools/reply_to_comment.py:23`

```py
        result = client.post(f"/v1/inbox/comments/{quote(post_id, safe='')}", body)
        yield self.create_json_message(result)
```



`zernio-dify-plugin/tools/get_analytics.py:13`

```py
        result = client.get(
            "/v1/analytics",
            postId=clean(tool_parameters.get("post_id")),
            platform=clean(tool_parameters.get("platform")),
            accountId=clean(tool_parameters.get("account_id")),
            fromDate=clean(tool_parameters.get("from_date")),
            toDate=clean(tool_parameters.get("to_date")),
            sortBy=clean(tool_parameters.get("sort_by")),
            limit=to_limit(tool_parameters.get("limit"), 20, 100),
            view="summary",
        )
```

## Reading order

- [Turn Dify inputs into an inbox request](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`190d04655a6cb58716c00c8dd6341366299f2e34` · Python · MIT License

The source contains 33 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-dify-plugin`.
