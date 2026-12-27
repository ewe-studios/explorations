---
location: /Volumes/MacSSD/GitSources/src.Zernio/zernio-rust
repository: git@github.com:zernio-dev/zernio-rust.git
explored_at: 2026-12-26T15:56:32+00:00
revision: fc30db022f7a5af5be32aa75e1bd928ec30430c8
language: Rust
---

# zernio-rust · Read the typed Rust send boundary

The Rust client models an inbox send as an asynchronous function. Its configuration supplies transport settings. A request model carries the message fields.

```mermaid
flowchart TD
    N0_0["Configuration and R8"] --> N0_1["Encode path"] --> N0_2["Serialize body"] --> N0_3["Send request"]
```

## Trace the boundary

The function borrows the conversation identifier and takes the request model by value. Supply A7 in that model. The optional idempotency key is a separate argument. A successful result carries SendInboxMessage200Response. Inspect the typed error before retrying.

`zernio-rust/src/apis/messages_api.rs:1643`

```rs
pub async fn send_inbox_message(
    configuration: &configuration::Configuration,
    conversation_id: &str,
    send_inbox_message_request: models::SendInboxMessageRequest,
    idempotency_key: Option<&str>,
) -> Result<models::SendInboxMessage200Response, Error<SendInboxMessageError>> {
    // add a prefix to parameters to efficiently prevent name collisions
    let p_path_conversation_id = conversation_id;
    let p_body_send_inbox_message_request = send_inbox_message_request;
    let p_header_idempotency_key = idempotency_key;

    let uri_str = format!(
```


`zernio-rust/src/apis/messages_api.rs:1655`

```rs
        "{}/v1/inbox/conversations/{conversationId}/messages",
        configuration.base_path,
        conversationId = crate::apis::urlencode(p_path_conversation_id)
    );
    let mut req_builder = configuration
        .client
        .request(reqwest::Method::POST, &uri_str);

    if let Some(ref user_agent) = configuration.user_agent {
        req_builder = req_builder.header(reqwest::header::USER_AGENT, user_agent.clone());
    }
    if let Some(param_value) = p_header_idempotency_key {
        req_builder = req_builder.header("Idempotency-Key", param_value.to_string());
    }
    if let Some(ref token) = configuration.bearer_access_token {
        req_builder = req_builder.bearer_auth(token.to_owned());
    };
    req_builder = req_builder.json(&p_body_send_inbox_message_request);

    let req = req_builder.build()?;
```


```mermaid
flowchart TD
    N0_0["Response"] --> N0_1["Deserialize success model"]
    N1_0["Error status"] --> N1_1["Preserve failure details"]
```

## What to check

**Key insight** The method signature separates path, body and header before serialization. A caller can still put the wrong string in a correctly typed field. Compare R8 with the stored remote conversation identifier first.

`zernio-rust/src/apis/messages_api.rs:1675`

```rs
    let resp = configuration.client.execute(req).await?;

    let status = resp.status();
    let content_type = resp
        .headers()
        .get("content-type")
        .and_then(|v| v.to_str().ok())
        .unwrap_or("application/octet-stream");
    let content_type = super::ContentType::from(content_type);

    if !status.is_client_error() && !status.is_server_error() {
        let content = resp.text().await?;
        match content_type {
            ContentType::Json => serde_json::from_str(&content).map_err(Error::from),
            ContentType::Text => return Err(Error::from(serde_json::Error::custom("Received `text/plain` content type response that cannot be converted to `models::SendInboxMessage200Response`"))),
            ContentType::Unsupported(unknown_type) => return Err(Error::from(serde_json::Error::custom(format!("Received `{unknown_type}` content type response that cannot be converted to `models::SendInboxMessage200Response`")))),
        }
    } else {
        let content = resp.text().await?;
        let entity: Option<SendInboxMessageError> = serde_json::from_str(&content).ok();
        Err(Error::ResponseError(ResponseContent {
            status,
            content,
            entity,
        }))
    }
```


`zernio-rust/src/apis/messages_api.rs:307`

```rs
/// struct for typed errors of method [`send_inbox_message`]
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(untagged)]
pub enum SendInboxMessageError {
    Status400(models::SendInboxMessage400Response),
    Status401(models::ErrorResponse),
    Status402(models::BalanceRequiredError),
    Status403(models::ErrorResponse),
    Status409(models::ErrorResponse),
    Status422(models::ErrorResponse),
    Status429(models::SendInboxMessage429Response),
    Status500(),
    Status502(models::CreateInboxConversation502Response),
    Status503(models::ErrorResponse),
    DefaultResponse(models::WhatsAppTemplateLookupError),
    UnknownValue(serde_json::Value),
}

/// struct for typed errors of method [`send_typing_indicator`]
#[derive(Debug, Clone, Serialize, Deserialize)]
```


## Separate generated callback methods from application routes

The generated on_message_received method constructs a request to /message.received. The source contract lists message.received under webhooks. It describes a delivery to your application. It does not declare a service path for sending a customer message under that name.

For a reply, select the messages operation shown above. For inbound traffic, implement a receiver like the ZernFlow route. Counting generated methods as hosted routes would include callback methods and repeated operations across groups.


`zernio-rust/src/apis/webhook_events_api.rs:5421`

```rs
pub async fn on_message_received(configuration: &configuration::Configuration, webhook_payload_message: models::WebhookPayloadMessage) -> Result<(), Error<OnMessageReceivedError>> {
    // add a prefix to parameters to efficiently prevent name collisions
    let p_body_webhook_payload_message = webhook_payload_message;

    let uri_str = format!("{}/message.received", configuration.base_path);
    let mut req_builder = configuration.client.request(reqwest::Method::POST, &uri_str);

    if let Some(ref user_agent) = configuration.user_agent {
        req_builder = req_builder.header(reqwest::header::USER_AGENT, user_agent.clone());
    }
    if let Some(ref token) = configuration.bearer_access_token {
        req_builder = req_builder.bearer_auth(token.to_owned());
    };
    req_builder = req_builder.json(&p_body_webhook_payload_message);
```



`zernio-python/openapi.yaml:33714`

```yaml
  message.received:
    post:
      operationId: onMessageReceived
      summary: Message received event
      description: |
        A new message arrived in the inbox; `message.text`, `message.attachments[]` and `message.sender` describe it.
```



`zernflow/app/api/webhooks/late/route.ts:125`

```ts
  const eventId = parsed.id || headerEventId;

  if (parsed.event === "comment.received") {
    return handleCommentWebhook(parsed as CommentWebhookPayload, body, signature, eventId);
  }

  // Everything else besides message.received is acknowledged and ignored
  if (parsed.event !== "message.received") {
    return NextResponse.json({ ok: true, skipped: true });
  }
```

## Compare the actual snapshots

The Rust manifest declares Unlicense. The root file names the MIT License. Record both when assessing reuse. The Rust generator cites 1.20261225.163104. The Python reference and PHP client cite 1.20261225.184448. Matching route names alone cannot establish identical request models.


`zernio-rust/Cargo.toml:1`

```toml
[package]
name = "zernio"
version = "0.0.1538"
authors = ["support@zernio.com"]
description = "Official Rust client for the Zernio API: posting, DMs and comments inbox, ads, analytics, SMS/WhatsApp/calls and conversions. Docs: https://docs.zernio.com"
# Override this license by providing a License Object in the OpenAPI.
license = "Unlicense"
edition = "2021"
```



`zernio-rust/LICENSE:1`

```zernio-rust/LICENSE
MIT License

Copyright (c) 2026 Late
```



`zernio-rust/src/apis/messages_api.rs:1`

```rs
/*
 * Zernio API
 *
 * Marketing infrastructure for products and agents: posting, DMs and comments inbox, ads, analytics, white-label creator campaigns, SMS/WhatsApp/calls and conversions, through one API and MCP.  API reference for Zernio. Authenticate with a Bearer API key, or with an OAuth 2.1 access token when your app acts on another Zernio user's workspace (see the OAuth Server operations and https://docs.zernio.com/oauth). Base URL: https://zernio.com/api  Versioning and deprecation: all endpoints are versioned in the URL path (current version: /v1). Breaking changes only ship in a new path version; existing versions keep working. Deprecated operations are marked 'deprecated: true' in this spec and announced in the changelog (https://zernio.com/changelog) before removal.  Errors: every 4xx/5xx response is application/json with a machine-readable 'code' and a human-readable 'error' message (see the ErrorResponse schema).  Gates that run before an operation: 402 'PAYMENT_REQUIRED' while the account is paused, 402 'workspace_billing_required' on a write by an API key or OAuth token in a workspace with no billing set up, and 403 'insufficient_permissions' when the key, OAuth grant or member may not do it.  A missing payment method answers 402 with 'code' spelled either 'PAYMENT_REQUIRED' or 'payment_required', depending on the check that refused it. Compare it case-insensitively.  Request ids: responses carry an X-Request-Id header with the id we log the request under. Quote it when reporting a problem. A valid x-request-id you send is reused as that id.
 *
 * The version of the OpenAPI document: 1.20261225.163104
 * Contact: support@zernio.com
 * Generated by: https://openapi-generator.tech
```



`zernio-php/lib/Api/MessagesApi.php:17`

```php
 * The version of the OpenAPI document: 1.20261225.184448
 * Contact: support@zernio.com
```

## Reading order

- [Read the typed Rust send boundary](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`fc30db022f7a5af5be32aa75e1bd928ec30430c8` · Rust · MIT License

The source contains 10,243 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-rust`.
