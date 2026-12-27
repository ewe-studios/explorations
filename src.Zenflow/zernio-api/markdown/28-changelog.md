# Version 1 · Changelog

The Changelog group contains 1 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Changelog operation"]
```


```mermaid
flowchart TD
    N0_0["listChangelog"] --> N0_1["Success 200"]
    N1_0["Other responses for listChangelog"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listChangelog

```text
GET /v1/changelog
Security  no scheme declared
List API changelog entries
The API changelog, newest first. No API key needed; one address may make 120 requests a minute.
Source  zernio-python/openapi.yaml:146782
query type?  string enum=["new_feature", "breaking_change", "improvement", "deprecation", "minor"]
query impact?  string enum=["none", "additive", "action_required"]
query platform?  string
query before?  string format="date-time"
query cursor?  string format="date-time"
query limit?  integer default=20 minimum=1 maximum=100
200  application/json {entries: array of ApiChangelogEntry, nextCursor: ['string', 'null'] format="date-time"}  Changelog entries
400  BadRequest  Invalid request
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Calls](27-calls.md)

Next · [Version 1 · Comment Automations](29-comment-automations.md)
