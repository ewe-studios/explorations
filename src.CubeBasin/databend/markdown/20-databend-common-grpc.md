# databend-common-grpc

Supports communication between services over remote procedure calls.

Source `databend/src/common/grpc/Cargo.toml:1`. This page covers `src/common/grpc` at `7b08e8480d1c`.

## Where the code lives

`src/common/grpc/src/lib.rs`, `src/common/grpc/src/client_conf.rs`, `src/common/grpc/src/dns_resolver.rs`.

Selected declarations and module names in source order include `client_conf`, `dns_resolver`, `is_in_process_grpc_address`, `RpcClientTlsConfig`, `DNSResolver`, `DNSService`, `DNSServiceFuture`, `DNSServiceAddrs`, `TcpKeepAliveConfig`, `ConnectionFactory`, `GrpcConnectionError`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/grpc"] --> N2["Cargo.toml"] --> N3["databend-common-grpc"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`.

Other manifests here that declare this name include `databend-meta-runtime`, `databend-common-config`, `databend-common-expression`, `databend-query-script-udf-support`, `databend-query`.

Declared dependencies include `databend-common-base`, `databend-common-exception`, `anyerror`, `hickory-resolver`, `hyper`, `hyper-util`, `log`, `thiserror`, `tokio`, `tonic`, `tower-service`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-runtime"] --> N1["databend-common-grpc"] --> N2["databend-common-base"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`

### Manifests that reference this package

- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/common/grpc`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/grpc`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/common/grpc`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/common/grpc`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/grpc`

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `src/common/grpc/src/dns_resolver.rs` · 33 matches
- `src/common/grpc/src/client_conf.rs` · 6 matches
- `src/common/grpc/src/lib.rs` · 2 matches
- `src/common/grpc/tests/it/main.rs` · 1 matches

## Read the implementation

Source `databend/src/common/grpc/src/lib.rs:17`

```rs
pub use client_conf::IN_PROCESS_GRPC_SCHEME;
pub use client_conf::RpcClientTlsConfig;
pub use client_conf::is_in_process_grpc_address;
pub use dns_resolver::ConnectionFactory;
```

Source `databend/src/common/grpc/src/client_conf.rs:15`

```rs
pub const IN_PROCESS_GRPC_SCHEME: &str = "in-process://";

pub fn is_in_process_grpc_address(addr: &str) -> bool {
    addr.starts_with(IN_PROCESS_GRPC_SCHEME)
```

Source `databend/src/common/grpc/src/dns_resolver.rs:15`

```rs
use std::future::Future;
use std::net::IpAddr;
use std::net::SocketAddr;
use std::pin::Pin;
```

## Verification

Start with `src/common/grpc/tests/it/dns_resolver.rs`, `src/common/grpc/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-meta-runtime` when changing `databend-common-grpc`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](21-databend-common-hashtable.md)
