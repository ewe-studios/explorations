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


## Reading order

- [Read the typed Rust send boundary](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`fc30db022f7a5af5be32aa75e1bd928ec30430c8` · Rust · MIT License

The source contains 10,243 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-rust`.
