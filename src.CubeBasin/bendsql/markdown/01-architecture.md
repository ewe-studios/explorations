# bendsql source map

BendSQL supplies client code and language bindings for Databend. It can isolate an engine problem from a semantic model problem.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/bendsql`

Remote `git@github.com:databendlabs/bendsql.git`

Revision `e01f9b1a7e289abb64527cd48beac53ef34f45a8` · use revision for version · Rust, TypeScript, JavaScript, Python

Repository owner `databendlabs` · License record `LICENSE`

## Package boundaries

- [bendsql](02-bendsql.md) — `Cargo.toml`
- [bendsql](03-bendsql.md) — `cli/Cargo.toml`
- [databend-client](04-databend-client.md) — `core/Cargo.toml`
- [databend-driver](05-databend-driver.md) — `driver/Cargo.toml`
- [frontend](06-frontend.md) — `frontend/package.json`
- [databend-driver-macros](07-databend-driver-macros.md) — `macros/Cargo.toml`
- [databend-driver-core](08-databend-driver-core.md) — `sql/Cargo.toml`
- [databend-nodejs](09-databend-nodejs.md) — `bindings/nodejs/Cargo.toml`
- [databend-driver](10-databend-driver.md) — `bindings/nodejs/package.json`
- [databend-python](11-databend-python.md) — `bindings/python/Cargo.toml`
- [databend-driver](12-databend-driver.md) — `bindings/python/pyproject.toml`
- [@databend-driver/lib-darwin-arm64](13-databend-driver-lib-darwin-arm64.md) — `bindings/nodejs/npm/darwin-arm64/package.json`
- [@databend-driver/lib-darwin-x64](14-databend-driver-lib-darwin-x64.md) — `bindings/nodejs/npm/darwin-x64/package.json`
- [@databend-driver/lib-linux-arm64-gnu](15-databend-driver-lib-linux-arm64-gnu.md) — `bindings/nodejs/npm/linux-arm64-gnu/package.json`
- [@databend-driver/lib-linux-arm64-musl](16-databend-driver-lib-linux-arm64-musl.md) — `bindings/nodejs/npm/linux-arm64-musl/package.json`
- [@databend-driver/lib-linux-x64-gnu](17-databend-driver-lib-linux-x64-gnu.md) — `bindings/nodejs/npm/linux-x64-gnu/package.json`
- [@databend-driver/lib-linux-x64-musl](18-databend-driver-lib-linux-x64-musl.md) — `bindings/nodejs/npm/linux-x64-musl/package.json`
- [@databend-driver/lib-win32-arm64-msvc](19-databend-driver-lib-win32-arm64-msvc.md) — `bindings/nodejs/npm/win32-arm64-msvc/package.json`
- [@databend-driver/lib-win32-x64-msvc](20-databend-driver-lib-win32-x64-msvc.md) — `bindings/nodejs/npm/win32-x64-msvc/package.json`

The inventory uses tracked files at the recorded revision. It counts 354 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["bendsql"] --> N1["Cargo.toml"] --> N2["bendsql"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `cli/` | 106 |
| `bindings/` | 64 |
| `frontend/` | 51 |
| `core/` | 36 |
| `.github/` | 24 |
| `driver/` | 22 |
| `sql/` | 19 |
| `tests/` | 6 |
| `agents/` | 4 |
| `macros/` | 3 |
| `docs/` | 1 |
| `licenses/` | 1 |
| `releases/` | 1 |
| `scripts/` | 1 |

## Verification targets

Test paths include `.github/scripts/retry_runner_loss.test.js`, `bindings/nodejs/tests/binding.feature`, `bindings/nodejs/tests/binding.js`, `bindings/nodejs/tests/cloud/dsn.js`, `bindings/nodejs/tests/data`, `bindings/nodejs/tests/types/basic.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["driver/src/client.rs:71"]
    N0 --> N2["driver/src/client.rs:84"]
    N0 --> N3["driver/src/client.rs:96"]
```

## Entry points

Source `bendsql/driver/src/client.rs:71`

```rs
    pub fn new(dsn: impl Into<String>) -> Self {
        let name = format!("databend-driver-rust/{}", VERSION.as_str());
        Self {
```

Source `bendsql/driver/src/client.rs:84`

```rs
    pub async fn get_conn(&self) -> Result<Connection> {
        let u =
            Url::parse(&self.dsn).map_err(|e| Error::bad_argument(format!("invalid DSN: {e}")))?;
```

Source `bendsql/driver/src/client.rs:96`

```rs
        match u.scheme() {
            "databend" | "databend+http" | "databend+https" => {
                let conn = RestAPIConnection::try_create(&self.dsn, self.name.clone()).await?;
```

## Continue

[First package](02-bendsql.md) · [All repositories](../../README.md) · [databend](../../databend/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
