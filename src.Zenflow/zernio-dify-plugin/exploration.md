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


## Reading order

- [Turn Dify inputs into an inbox request](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`190d04655a6cb58716c00c8dd6341366299f2e34` · Python · MIT License

The source contains 33 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-dify-plugin`.
