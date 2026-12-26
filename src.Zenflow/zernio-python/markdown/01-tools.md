# Trace a tool call into the Python client

The Model Context Protocol (MCP) server registers generated tools alongside its own helpers. A desktop client can start it over standard input and output.

```mermaid
flowchart TD
    N0_0["Tool call"] --> N0_1["Resolve client"] --> N0_2["Generated handler"] --> N0_3["Messages resource"]
```

## Trace the boundary

For messages_send_inbox_message supply conversation_id R8 and account_id A7. The handler forwards snake case arguments to the resource. A request token can supply the credential for a network connection. A local process can use the environment. Inspect the credential source when the same tool sees different accounts.

`zernio-python/src/late/mcp/server.py:2255`

```py
try:
    from .generated_tools import register_generated_tools
    register_generated_tools(mcp, _get_client)
except ImportError:
    # generated_tools.py not yet created - run scripts/generate_mcp_tools.py
    pass

if apps_enabled():
    register_apps(mcp)


# ============================================================================
# MAIN
# ============================================================================


def main() -> None:
    """Entry point for STDIO transport (Claude Desktop)."""
    mcp.run(transport="stdio")
```


`zernio-python/src/late/mcp/server.py:800`

```py
    # HTTP mode: the FastMCP auth layer validated the bearer and exposes it as
    # the current request's AccessToken. get_access_token() returns None off
    # HTTP (STDIO) or when unauthenticated.
    api_key = ""
    try:
        token = get_access_token()
    except Exception:
        token = None
    if token is not None:
        api_key = token.token or ""

    # Fall back to the per-request ContextVar (kept for tests) then env vars
    # (STDIO mode for Claude Desktop).
    if not api_key:
        api_key = _zernio_api_key.get() or ""
    if not api_key:
        api_key = os.getenv("ZERNIO_API_KEY") or os.getenv("LATE_API_KEY", "")
    # STDIO only: the key this process received from auth_wait_for_signup. The
    # hosted server never runs the sign-up flow, so this stays None there.
    if not api_key:
```


```mermaid
flowchart TD
    N0_0["Client response"] --> N0_1["Formatted result"]
    N1_0["Call exception"] --> N1_1["ToolError"]
```

## What to check

**Key insight** The handler supports an explicit idempotency key. Preserve it across retries of the same intended message. A tool exception alone cannot establish whether the customer received the first attempt.

`zernio-python/src/late/mcp/generated_tools.py:48968`

```py
    def messages_send_inbox_message(
        conversation_id: str,
        account_id: str,
        message: str | None = None,
        attachment_url: str | None = None,
        category: Literal["utility"] | None = None,
        link_preview: bool = True,
        attachment_type: Literal["image", "video", "audio", "file", "sticker"]
        | None = None,
        attachment_name: str | None = None,
        voice_note: bool | None = None,
        subject: str | None = None,
        cc: list[str] | None = None,
```


`zernio-python/src/late/mcp/generated_tools.py:49063`

```py
        client = _get_client()
        try:
            response = client.messages.send_inbox_message(
                conversation_id=conversation_id,
                account_id=account_id,
                message=message,
                attachment_url=attachment_url,
                category=category,
                link_preview=link_preview,
                attachment_type=attachment_type,
                attachment_name=attachment_name,
                voice_note=voice_note,
                subject=subject,
```


`zernio-python/src/late/mcp/generated_tools.py:49090`

```py
                location=location,
                contacts=contacts,
                commerce=commerce,
                idempotency_key=idempotency_key,
            )
            return _format_response(response)
        except Exception as e:
            raise ToolError(f"Error: {e}") from e
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Find the implementation behind both Python imports](00-overview.md)
