---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/bendsql
repository: git@github.com:databendlabs/bendsql.git
explored_at: 2026-12-26T16:02:59+00:00
language: Python, JavaScript, Rust, TypeScript
---
# bendsql — Databend client and bindings

BendSQL supplies client code and language bindings for Databend. It can isolate an engine problem from a semantic model problem.

[All repositories](../README.md) · [databend](../databend/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

Client stores the connection string. get_conn parses the address and checks for cloud settings that require an organization. Supported Databend schemes construct a web connection. An unknown scheme fails before query execution.

```mermaid
flowchart TD
    N0["Connection string"] --> N1["Client"] --> N2["Connection"]
```

## What to check in a product

**Key insight.** Run the same grouped sum directly against Databend and through the adapter. If the client rejects the connection string, investigate host and organization first. A Basin warehouse name alone is not a Databend connection string.

```mermaid
flowchart TD
    N0["Scheme check"] --> N1["Web driver"] --> N2["Query"]
```

## Source evidence

Source `bendsql/driver/src/client.rs:71`

```rs
    pub fn new(dsn: impl Into<String>) -> Self {
        let name = format!("databend-driver-rust/{}", VERSION.as_str());
        Self {
            dsn: dsn.into(),
            name,
        }
```

Source `bendsql/driver/src/client.rs:84`

```rs
    pub async fn get_conn(&self) -> Result<Connection> {
        let u =
            Url::parse(&self.dsn).map_err(|e| Error::bad_argument(format!("invalid DSN: {e}")))?;
        let has_org = u.query_pairs().any(|(key, _)| key == "org");
        if !has_org
            && (u.query_pairs().any(|(key, _)| key == "cloud_api_token")
```

Source `bendsql/driver/src/client.rs:96`

```rs
        match u.scheme() {
            "databend" | "databend+http" | "databend+https" => {
                let conn = RestAPIConnection::try_create(&self.dsn, self.name.clone()).await?;
                Ok(Connection { inner: conn })
            }
            _ => Err(Error::bad_argument(format!(
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/bendsql`

Remote `git@github.com:databendlabs/bendsql.git`

Revision `e01f9b1a7e289abb64527cd48beac53ef34f45a8` · use revision for version · Rust, TypeScript, JavaScript, Python

Repository owner `databendlabs` · License record `LICENSE`
