---
location: /Volumes/MacSSD/GitSources/src.Zernio/zernio-php
repository: git@github.com:zernio-dev/zernio-php.git
explored_at: 2026-12-26T15:56:32+00:00
revision: a2e3f3a457e47d9c9d331288387c7087322bc26d
language: PHP
---

# zernio-php · Choose the PHP response surface

The generated PHP client separates building a request, executing it and returning a model. The simple method discards metadata that the detailed method exposes.

```mermaid
flowchart TD
    N0_0["MessagesApi"] --> N0_1["sendInboxMessage"] --> N0_2["sendInboxMessageWithHttpInfo"] --> N0_3["Transport"]
```

## Trace the boundary

Pass R8 as the conversation argument and supply A7 in SendInboxMessageRequest. The wrapper takes the first result from the detailed call. Use the detailed form when investigating a server response. Its transport and deserialization paths can fail at different times.

`zernio-php/lib/Api/MessagesApi.php:8069`

```php
    public function sendInboxMessage($conversation_id, $send_inbox_message_request, $idempotency_key = null, string $contentType = self::contentTypes['sendInboxMessage'][0])
    {
        list($response) = $this->sendInboxMessageWithHttpInfo($conversation_id, $send_inbox_message_request, $idempotency_key, $contentType);
        return $response;
    }
```


`zernio-php/lib/Api/MessagesApi.php:8089`

```php
    public function sendInboxMessageWithHttpInfo($conversation_id, $send_inbox_message_request, $idempotency_key = null, string $contentType = self::contentTypes['sendInboxMessage'][0])
    {
        $request = $this->sendInboxMessageRequest($conversation_id, $send_inbox_message_request, $idempotency_key, $contentType);

        try {
            $options = $this->createHttpClientOption();
            try {
                $response = $this->client->send($request, $options);
            } catch (RequestException $e) {
                throw new ApiException(
                    "[{$e->getCode()}] {$e->getMessage()}",
                    (int) $e->getCode(),
                    $e->getResponse() ? $e->getResponse()->getHeaders() : null,
                    $e->getResponse() ? (string) $e->getResponse()->getBody() : null
                );
            } catch (ConnectException $e) {
                throw new ApiException(
```


```mermaid
flowchart TD
    N0_0["Success"] --> N0_1["Response model and metadata"] --> N0_2["Optional model only"]
    N1_0["Transport exception"] --> N1_1["Inspect available response"]
```

## What to check

**Key insight** The caller decides whether to keep response metadata before the request. A model alone cannot recover discarded headers. Compare request construction with the Rust function when the same operation differs across clients.

`zernio-php/lib/Api/MessagesApi.php:8107`

```php
                    (int) $e->getCode(),
                    null,
                    null
                );
            }

            $statusCode = $response->getStatusCode();


            switch($statusCode) {
                case 200:
                    return $this->handleResponseWithDataType(
                        '\Zernio\Model\SendInboxMessage200Response',
                        $request,
                        $response,
                    );
                case 400:
                    return $this->handleResponseWithDataType(
```


`zernio-php/lib/Api/MessagesApi.php:8390`

```php
    public function sendInboxMessageRequest($conversation_id, $send_inbox_message_request, $idempotency_key = null, string $contentType = self::contentTypes['sendInboxMessage'][0])
    {

        // verify the required parameter 'conversation_id' is set
        if ($conversation_id === null || (is_array($conversation_id) && count($conversation_id) === 0)) {
            throw new \InvalidArgumentException(
                'Missing the required parameter $conversation_id when calling sendInboxMessage'
            );
        }

        // verify the required parameter 'send_inbox_message_request' is set
        if ($send_inbox_message_request === null || (is_array($send_inbox_message_request) && count($send_inbox_message_request) === 0)) {
            throw new \InvalidArgumentException(
                'Missing the required parameter $send_inbox_message_request when calling sendInboxMessage'
            );
        }

        if ($idempotency_key !== null && strlen($idempotency_key) > 255) {
            throw new \InvalidArgumentException('invalid length for "$idempotency_key" when calling MessagesApi.sendInboxMessage, must be smaller than or equal to 255.');
        }
```

The builder rejects a missing identifier or body. A key longer than 255 bytes also fails before the client makes a request.

`zernio-php/lib/Api/MessagesApi.php:8412`

```php
        $resourcePath = '/v1/inbox/conversations/{conversationId}/messages';
```


## Reading order

- [Choose the PHP response surface](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`a2e3f3a457e47d9c9d331288387c7087322bc26d` · PHP · MIT License

The source contains 20,132 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-php`.
