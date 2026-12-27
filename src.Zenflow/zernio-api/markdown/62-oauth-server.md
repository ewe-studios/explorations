# Version 1 · OAuth Server

The OAuth Server group contains 5 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["OAuth Server operation"]
```


```mermaid
flowchart TD
    N0_0["registerOAuthClient"] --> N0_1["Success 201"]
    N1_0["Other responses for registerOAuthClient"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## registerOAuthClient

```text
POST /oauth/register
Security  no scheme declared
Register an OAuth client
Open dynamic client registration (RFC 7591): no API key and no approval step. Register once per app (or per install for native and MCP clients) and keep the `client_id`.
Source  zernio-python/openapi.yaml:47616
body  application/json {client_name: string, redirect_uris: array of string format="uri" minItems=1 maxItems=10, token_endpoint_auth_method?: string enum=["none", "client_secret_post", "client_secret_basic"] default="none", grant_types?: array of string enum=["authorization_code", "refresh_token"], response_types?: array of string enum=["code"], scope?: string, logo_uri?: string format="uri"}
201  application/json OAuthClientRegistration  Registered. Store `client_secret` and `registration_access_token` (absent on a shared client) now; they are not shown again.
400    `invalid_client_metadata` (missing client_name, unknown scope or auth method, body not JSON) or `invalid_redirect_uri`.
429    More than 60 requests or 20 new clients a minute from this IP address. Wait for `Retry-After` seconds, or reuse the `client_id` you already have.
```

## exchangeOAuthToken

```text
POST /oauth/token
Security  no scheme declared
Exchange a code or refresh token
The token endpoint (RFC 6749). Send `application/x-www-form-urlencoded` (a JSON body is also read). Confidential clients authenticate with `client_secret` in the body (`client_secret_post`) or HTTP Basic (`client_secret_basic`); public clients send only `client_id`.
Source  zernio-python/openapi.yaml:47672
body  application/x-www-form-urlencoded {grant_type: string enum=["authorization_code", "refresh_token"], client_id: string, client_secret?: string, code?: string, redirect_uri?: string, code_verifier?: string, refresh_token?: string, scope?: string, resource?: string}
200  application/json OAuthTokenResponse  Tokens.
400    `invalid_request`, `invalid_grant` (code used, expired or not this client; redirect_uri mismatch; PKCE verification failed; refresh token revoked, expired or reused), `invalid_scope`, `invalid_target` or `unsupported_grant_type`.
401    `invalid_client`: wrong or missing client_secret for a confidential client. With HTTP Basic the response carries `WWW-Authenticate: Basic`.
```

## revokeOAuthToken

```text
POST /oauth/revoke
Security  no scheme declared
Revoke a token
Token revocation (RFC 7009). Send a current access token or any refresh token of the authorization, one already retired by a refresh included, as `token`, with the same client authentication as the token endpoint.
Source  zernio-python/openapi.yaml:47730
body  application/x-www-form-urlencoded {token: string, token_type_hint?: string enum=["access_token", "refresh_token"], client_id: string, client_secret?: string}
200    Revoked, or nothing to revoke.
400    `invalid_request`: `token` is missing.
401    `invalid_client`: unknown client_id or wrong client_secret.
```

## deleteOAuthClient

```text
DELETE /oauth/register/{clientId}
Security  no scheme declared
Delete an OAuth client
Client deletion (RFC 7592). Send the `registration_access_token` from the registration response as `Authorization: Bearer <token>` to the `registration_client_uri`.
Source  zernio-python/openapi.yaml:47768
path clientId  string
204    Deleted.
401    `invalid_request` without a Bearer token; `invalid_token` for a wrong token, an unknown or already deleted client, or one without a registration access token.
```

## getOAuthUserInfo

```text
GET /oauth/userinfo
Security  oauth2
Get the signed-in user
Who authorized the access token (OpenID Connect userinfo claims). Only an OAuth access token is accepted: an API key answers 401. `email` and `email_verified` need the `email` scope; a claim with no value is left out. Also answers POST.
Source  zernio-python/openapi.yaml:47796
200  application/json {sub: string, name?: string, picture?: string format="uri", email?: string format="email", email_verified?: boolean}  The user.
401    `invalid_token`: missing, expired or revoked token, or not an OAuth access token.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Metrics](61-metrics.md)

Next · [Version 1 · Phone Numbers](63-phone-numbers.md)
