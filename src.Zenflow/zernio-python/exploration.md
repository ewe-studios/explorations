---
location: /Volumes/MacSSD/GitSources/src.Zernio/zernio-python
repository: git@github.com:zernio-dev/zernio-python.git
explored_at: 2026-12-26T15:56:32+00:00
revision: fee01ac3947c3e72e999693df7fa820b488e607d
language: Python
---

# zernio-python · Find the implementation behind both Python imports

The public zernio package re-exports the late package. Zernio constructs resource objects for groups of operations. This checkout also contains the version 1 OpenAPI contract used in this guide.

```mermaid
flowchart TD
    N0_0["Import zernio"] --> N0_1["Re-export late"] --> N0_2["Zernio constructor"] --> N0_3["Resource objects"]
```

## Trace the boundary

An explicit api_key wins over ZERNIO_API_KEY and the older LATE_API_KEY. If all are absent the constructor raises an error. When debugging an unexpected account, inspect which source supplied the key without printing its value.

`zernio-python/src/zernio/__init__.py:8`

```py
# Re-export everything from the late package
from late import *  # noqa: F401, F403
from late import __all__ as _late_all  # noqa: F401
from late import __version__  # noqa: F401

__all__ = _late_all
```


`zernio-python/src/late/client/late_client.py:149`

```py
    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        timeout: float = 30.0,
        max_retries: int = 3,
        publish_timeout: float = 300.0,
        transport: httpx.BaseTransport | None = None,
        async_transport: httpx.AsyncBaseTransport | None = None,
        async_client: httpx.AsyncClient | None = None,
        user_agent: str | None = None,
        v2: V2Options | None = None,
    ) -> None:
        """
        Initialize the Zernio client.
```


```mermaid
flowchart TD
    N0_0["Client"] --> N0_1["Version 1 resources"]
    N1_0["Client"] --> N1_1["Version 2 accessor"]
    N2_0["Async context exit"] --> N2_1["Close resources"]
```

## What to check

**Key insight** The import spelling cannot identify the protocol generation. Inspect the resource or version accessor. The bundled contract describes the service. A listed operation alone does not establish a matching hand-written Python method.

`zernio-python/src/late/client/late_client.py:201`

```py
        resolved_key = api_key or os.environ.get("ZERNIO_API_KEY") or os.environ.get("LATE_API_KEY")
        if not resolved_key:
            raise ValueError(
                "API key is required. Pass api_key= or set the ZERNIO_API_KEY "
                "(or LATE_API_KEY) environment variable."
            )

        super().__init__(
            resolved_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
```


`zernio-python/src/late/client/late_client.py:231`

```py
        self.account_settings = AccountSettingsResource(self)
        self.accounts = AccountsResource(self)
        self.ad_accounts = AdAccountsResource(self)
        self.ad_audiences = AdAudiencesResource(self)
        self.ad_campaign_results = AdCampaignResultsResource(self)
        self.ad_campaigns = AdCampaignsResource(self)
        self.ad_changes = AdChangesResource(self)
        self.ad_creatives = AdCreativesResource(self)
        self.ad_insights = AdInsightsResource(self)
        self.ad_library = AdLibraryResource(self)
        self.ad_rules = AdRulesResource(self)
        self.ad_targeting = AdTargetingResource(self)
        self.ads = AdsResource(self)
```


`zernio-python/src/late/client/late_client.py:322`

```py
    def v2(self) -> V2Client:
        from ..v2.client import create_v2_client

        return create_v2_client(
            api_key=lambda: self.api_key,
            user_agent=self._user_agent,
            transport=self._transport,
            async_transport=self._async_transport,
            async_client=self._async_client_override,
            options=self._v2_options,
        )

    async def __aenter__(self) -> Zernio:
        """Async context manager entry."""
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:  # type: ignore[no-untyped-def]
        """Async context manager exit."""
        pass


# Backwards-compatible alias so ``from late import Late`` keeps working
```


## Follow the generated resource to the wire

The Python client takes conversation_id and account_id as distinct arguments. Optional inputs after the star are keyword-only. link_preview defaults to true. The method maps account_id to accountId and quick_replies to quickReplies. It sends idempotency_key as a header when supplied. The conversation identifier goes in the path.

The resource returns the client's result. The [tool wrapper](markdown/01-tools.md) formats that result separately. An error raised there reaches the tool caller through ToolError.


`zernio-python/src/late/resources/_generated/messages.py:286`

```py
    def send_inbox_message(
        self,
        conversation_id: str,
        account_id: str,
        *,
        idempotency_key: str | None = None,
        message: str | None = None,
        attachment_url: str | None = None,
        category: str | None = None,
        link_preview: bool | None = True,
        attachment_type: str | None = None,
        attachment_name: str | None = None,
        voice_note: bool | None = None,
        subject: str | None = None,
        cc: list[str] | None = None,
        effect: str | None = None,
        contact_card: bool | None = None,
        channel: str | None = None,
        shared_media_id: str | None = None,
        sticker: str | None = None,
        quick_replies: list[dict[str, Any]] | None = None,
        buttons: list[dict[str, Any]] | None = None,
        template: dict[str, Any] | None = None,
        interactive: dict[str, Any] | None = None,
        reply_markup: dict[str, Any] | None = None,
        messaging_type: str | None = None,
        message_tag: str | None = None,
        reply_to: str | None = None,
        location: dict[str, Any] | None = None,
        contacts: list[dict[str, Any]] | None = None,
        commerce: Any | None = None,
    ) -> dict[str, Any]:
```



`zernio-python/src/late/resources/_generated/messages.py:319`

```py
        payload = self._build_body(
            {
                "accountId": account_id,
                "message": message,
                "attachmentUrl": attachment_url,
                "category": category,
                "linkPreview": link_preview,
                "attachmentType": attachment_type,
                "attachmentName": attachment_name,
                "voiceNote": voice_note,
                "subject": subject,
                "cc": cc,
                "effect": effect,
                "contactCard": contact_card,
                "channel": channel,
                "sharedMediaId": shared_media_id,
                "sticker": sticker,
                "quickReplies": quick_replies,
                "buttons": buttons,
                "template": template,
                "interactive": interactive,
                "replyMarkup": reply_markup,
                "messagingType": messaging_type,
                "messageTag": message_tag,
                "replyTo": reply_to,
                "location": location,
                "contacts": contacts,
                "commerce": commerce,
            }
        )
        headers: dict[str, str] = {}
        if idempotency_key is not None:
            headers["Idempotency-Key"] = idempotency_key
        return self._client._post(
            f"/v1/inbox/conversations/{conversation_id}/messages",
            data=payload,
            headers=headers,
        )
```

## Reading order

- [Find the implementation behind both Python imports](markdown/00-overview.md)
- [Trace a tool call into the Python client](markdown/01-tools.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`fee01ac3947c3e72e999693df7fa820b488e607d` · Python · Apache License

The source contains 376 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-python`.
