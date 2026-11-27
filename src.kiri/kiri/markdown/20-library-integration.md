---
title: Library Integration
---

# Library Integration

The `kiri`, `kiri-init` and `kiri-win` crates are programs and cannot be called as libraries. No Kiri crate is published on crates.io; the name `kiri` there is an unrelated crate. Four workspace crates are libraries and can be used from a Git or path dependency: `kiri-image`, `kiri-proto`, `kiri-share-proto` and `kiri-vmm` (virtual machine monitor). All four inherit `publish = false`. To control containers, start the `kiri` program and send Docker Engine Application Programming Interface (API) requests to its Unix socket, or to the `\\.\pipe\kiri` named pipe on Windows.

Kiri is a container runtime for macOS 14 or later, Windows 10 or 11 with Windows Subsystem for Linux (WSL) 2, and Linux. Its daemon owns a Linux virtual machine on macOS or the host kernel on Linux, serves the Docker Engine API, and drives a guest agent that starts containers. `publish = false` blocks crates.io only; Cargo resolves the Git and path dependencies below from their manifests.

## The direct answer

A caller has three relationships with Kiri. **Process control:** run `kiri daemon` and speak the Docker Engine API over `$HOME/.kiri/run/docker.sock`; this is the only supported path. **Library reuse:** depend on `kiri-image`, `kiri-proto`, `kiri-share-proto` or `kiri-vmm`; none is published. **Source vendoring:** copy the source and track an internal protocol with no stability promise.

Cargo makes a library target only when `src/lib.rs` exists. `crates/kiri/src/main.rs:1` exists; `crates/kiri/src/lib.rs` does not.

## The evidence, crate by crate

The workspace manifest holds the shared fields:

```toml
[workspace.package]
version = "0.0.0"
edition = "2024"
license = "Apache-2.0"
publish = false
```
(`Cargo.toml:5-11`)

Every crate writes `publish.workspace = true`. For example, `crates/kiri/Cargo.toml:4-7`:

```toml
version.workspace = true
edition.workspace = true
license.workspace = true
publish.workspace = true
```

The same four lines appear in all seven manifests (`crates/kiri-image/Cargo.toml:4-7` and the others).

| Crate | Library or program | `src/lib.rs` | `publish` | Public items | Verdict |
|-------|--------------------|--------------|-----------|--------------|---------|
| `kiri` | Program | Absent | `false` | None; all modules are private (`crates/kiri/src/main.rs:10-118`) | Not a library |
| `kiri-image` | Library | Present | `false` | 12 public modules, 19 re-exports (`crates/kiri-image/src/lib.rs:5-28`) | Real library |
| `kiri-proto` | Library | Present | `false` | Constants and protocol types | Real library, `no_std` plus allocator |
| `kiri-share-proto` | Library | Present | `false` | Constants and protocol types | Real library, `no_std` plus allocator |
| `kiri-vmm` | Library | Present | `false` | `ShareDir`, `Share`, platform items | Real library, platform gated |
| `kiri-init` | Program | Absent | `false` | None; only `fn main` (`crates/kiri-init/src/main.rs:17-20`) | Not a library |
| `kiri-win` | Program | Absent | `false` | None; only `fn main` and private modules | Not a library |

The `kiri` program consumes four libraries by path (`crates/kiri/Cargo.toml:10-12`, `:32`). The libraries never consume the program. `kiri-win` shows the cost: it reuses `kiri` source files with `#[path = "../../kiri/src/ui/assemble.rs"]`, not through a crate dependency (`crates/kiri-win/src/main.rs:31-51`), and depends on `kiri-share-proto` by path (`crates/kiri-win/Cargo.toml:16`). A path include is a compile-time copy, not an API.

```mermaid
flowchart TD
    Kiri[kiri program] --> KiriImage[kiri-image library]
    Kiri --> KiriProto[kiri-proto library]
    Kiri --> KiriShare[kiri-share-proto library]
    Kiri --> KiriVmm[kiri-vmm library]
    KiriInit[kiri-init program] --> KiriProto
    KiriWin[kiri-win program] --> KiriShare
    KiriImage --> Registries[Image registries]
    KiriVmm --> AppleVm[Apple Virtualization framework]
    Kiri --> EngineApi[Docker Engine API socket]
    Caller[Rust caller] --> EngineApi
```

## The crates.io check

I queried `https://crates.io/api/v1/crates/<name>` on 2026-11-27 with a browser-like User-Agent.

| Name | Hypertext Transfer Protocol (HTTP) status | Response |
|------|-------------|----------|
| `kiri` | 200 | Unrelated crate: "A key remapper." Repository `https://github.com/nanikamado/kiri`. Newest version 0.3.0, last updated 2023-06-02. 5,092 downloads, 3 versions. |
| `kiri-image` | 404 | `crate kiri-image does not exist` |
| `kiri-proto` | 404 | `crate kiri-proto does not exist` |
| `kiri-share-proto` | 404 | `crate kiri-share-proto does not exist` |
| `kiri-vmm` | 404 | `crate kiri-vmm does not exist` |
| `kiri-init` | 404 | `crate kiri-init does not exist` |
| `kiri-win` | 404 | `crate kiri-win does not exist` |

The name `kiri` is taken by an unrelated project. `cargo add kiri` fetches the key remapper, not Kiri. The other six names are free, but `publish = false` blocks publishing them.

## `kiri-image` as a library

`kiri-image` is the most complete library. It has no internal path dependency (`crates/kiri-image/Cargo.toml:9-38`), but it inherits `version.workspace`, `edition.workspace`, `license.workspace` and `publish.workspace` (`crates/kiri-image/Cargo.toml:4-7`). A vendored copy must include the workspace root manifest, or replace those four lines and the `[lints]` table with literal values. It forbids unsafe code (`crates/kiri-image/src/lib.rs:3`). The root file defines the surface:

```rust
pub mod archive;
pub mod b64;
pub mod cancel;
pub mod config;
mod connect;
pub mod jsonfile;
pub mod mirror;
pub mod reference;
pub mod registry;
pub mod roots;
pub mod storage;
pub mod store;
pub mod tags;

pub use cancel::Cancel;
pub use config::{Insecure, RegistryConfig};
pub use connect::tls_config;
pub use mirror::Mirror;
pub use reference::Reference;
pub use registry::{
    Client, ConfigSource, Credentials, LooseCredentials, Platform, Progress, PushProgress,
    set_config_source, set_proxy_source,
};
pub use store::{Image, Layer, RunConfig, Store};
```
(`crates/kiri-image/src/lib.rs:5-28`)

`connect` is private. Only `tls_config` leaves it.

### The public items

| Item | Shape or signature | Purpose |
|------|--------------------|---------|
| `Reference` | `pub struct Reference { pub registry: String, pub repository: String, pub reference: String }`; `parse`, `api_host`, `api_base`, `is_digest`, `via`, `short` (`reference.rs:10-130`) | One image name |
| `Reference::parse` | `pub fn parse(input: &str) -> Result<Reference, ParseError>` (`reference.rs:31`) | Parses one name |
| `Store` | `pub struct Store`; `default_root`, `os_default_root`, `open`, `images`, `find`, `find_pinned`, `put_image`, `pin`, `hold_image`, `remove_image`, `remove_if_unused`, `blob_writer`, `ingest` (`store.rs:139-597`) | Blob store and image index |
| `Store::default_root` | `pub fn default_root() -> io::Result<PathBuf>` (`store.rs:278`) | `KIRI_DATA_DIR`, saved choice, platform default |
| `Store::os_default_root` | `pub fn os_default_root() -> io::Result<PathBuf>` (`store.rs:288`) | Platform default only |
| `Store::open` | `pub fn open(root: impl Into<PathBuf>) -> io::Result<Store>` (`store.rs:299`) | Open or create |
| `Store::images` | `pub fn images(&self) -> io::Result<Vec<Image>>` (`store.rs:360`) | Read image index |
| `Image` | `pub struct Image { pub name: String, pub digest: String, pub index_digest: Option<String>, pub config_digest: String, pub layers: Vec<Layer>, pub size: u64, pub platform: String, pub created: String, pub pulled_at: u64, pub config: RunConfig, pub mirror: Option<String> }` (`store.rs:56-80`) | One image record |
| `Layer` | `pub struct Layer { pub digest: String, pub size: u64, pub media_type: String }` (`store.rs:34-38`) | One image layer |
| `RunConfig` | `pub struct RunConfig { pub env: Vec<String>, pub entrypoint: Vec<String>, pub cmd: Vec<String>, pub working_dir: String, pub user: String }` (`store.rs:42-54`) | Image start settings |
| `Client` | `pub struct Client`; `new`, `with_config`, `with_credentials`, `pull`, `pull_with`, `push`, `tags`, `search`, `hub_tags`, `distribution`, `login` (`registry.rs:373-1783`) | Registry client |
| `Client::new` | `pub fn new() -> Client` (`registry.rs:837`) | No credentials |
| `Client::pull` | `pub fn pull(&self, store: &Store, reference: &Reference, platform: &Platform, progress: &(dyn Fn(Progress) + Sync)) -> Result<Image, Error>` (`registry.rs:1058`) | Pulls an image into the store |
| `Client::pull_with` | `pub fn pull_with(&self, store: &Store, reference: &Reference, platform: &Platform, progress: &(dyn Fn(Progress) + Sync), cancel: &Cancel) -> Result<Image, Error>` (`registry.rs:1073`) | The same pull with a cancel switch |
| `ConfigSource` | `pub type ConfigSource = fn() -> Arc<RegistryConfig>` (`registry.rs:409`) | Supplies daemon settings |
| `Credentials` | `pub struct Credentials { pub username: String, pub password: String, pub auth: String, pub server_address: String, pub identity_token: String, pub registry_token: String }` (`registry.rs:166-176`) | Login data |
| `LooseCredentials` | `pub struct LooseCredentials(pub Credentials)` (`registry.rs:191`) | Tolerant reader |
| `Platform` | `pub struct Platform { pub os: String, pub architecture: String }`; `parse`, `host_linux` (`registry.rs:79-102`) | Pull target |
| `Platform::host_linux` | `pub fn host_linux() -> Platform` (`registry.rs:102`) | Linux on this architecture |
| `Progress` | `pub enum Progress { Resolved { layers: usize, bytes: u64, cached: usize }, Layer { digest: String, size: u64, cached: bool }, Downloading { digest: String, got: u64, size: u64 }, LayerDone { digest: String, bytes: u64, cached: bool }, MirrorFallback { mirror: String, reason: String }, FromMirror { mirror: String } }` (`registry.rs:147-163`) | Pull progress |
| `PushProgress` | `pub enum PushProgress { Exists { digest: String }, Uploading { digest: String, size: u64 }, Pushed { digest: String } }` (`registry.rs:119-124`) | Push progress |
| `RegistryConfig` | `pub struct RegistryConfig { pub insecure: Vec<Insecure>, pub mirrors: Vec<Mirror> }` (`config.rs:197-200`) | Registry settings |
| `Insecure` | `pub enum Insecure { Host(String), Net(IpAddr, u8) }`; `parse`, `as_string` (`config.rs:28-68`) | One `insecure-registries` entry |
| `Mirror` | `pub struct Mirror { pub host: String, pub prefix: Option<String>, pub http: bool }`; `parse`, `as_url`, `buildkit`, `is_local` (`mirror.rs:14-87`) | One Docker Hub mirror |
| `Cancel` | `pub struct Cancel`; `new`, `cancel`, `is_cancelled` (`cancel.rs:36-65`) | Pull cancel switch |
| `tls_config` | `pub fn tls_config(roots: &[rustls_pki_types::CertificateDer<'static>]) -> ureq::tls::TlsConfig` (`connect.rs:56`) | A ureq Transport Layer Security (TLS) configuration |
| `set_config_source` | `pub fn set_config_source(f: ConfigSource)` (`registry.rs:413`) | Installs settings once |
| `ProxySource` | `pub type ProxySource = fn() -> Option<Option<(String, Vec<String>)>>` (`registry.rs:397`) | Proxy and bypass list |
| `set_proxy_source` | `pub fn set_proxy_source(f: ProxySource)` (`registry.rs:401`) | Installs the proxy once |

`Pin`, `BlobWriter` and `Ingest` live in the public `store` module but are not root re-exports; write `kiri_image::store::Pin`, `kiri_image::store::BlobWriter` or `kiri_image::store::Ingest` (`store.rs:164-750`). `registry::Error` implements `std::error::Error` (`registry.rs:63`). `CertificateDer` is the rustls certificate type, and `ureq` is the HTTP client. `Client::new()` takes no credentials and enables Docker Hub mirrors. It uses the installed `ConfigSource`, or `RegistryConfig::default()` when none is installed: no insecure hosts and no mirrors. Its agent follows the installed `ProxySource`, or the `ureq` default (`registry.rs:837-840`). To call `tls_config`, add `ureq = "3"` (`crates/kiri-image/Cargo.toml:14`) and `rustls-pki-types = "1"` (`:23`) to the caller's manifest; these are its requirements. Use the same major versions so the certificate and agent types match.

### The public modules

| Module | Key items | Purpose |
|--------|-----------|---------|
| `archive` | `load`, `load_with_platform`, `load_platforms`, `hold`, `save`, `from_config` (`archive.rs:27-458`) | Docker and Open Container Initiative (OCI) archives |
| `b64` | `encode`, `decode` (`b64.rs:7`, `:23`) | Base64 with Docker spelling rules |
| `cancel` | `Cancel` (`cancel.rs:36`) | The pull cancel switch |
| `config` | `Insecure`, `RegistryConfig`, `Reach`, `canonical`, `is_hub` (`config.rs:28-261`) | Registry settings |
| `jsonfile` | `replace`, `sync`, `Durable`, `move_aside`, `keep_copy`, `kept_copies`, `remove_stale_temps`, `salvage` (`jsonfile.rs:41-202`) | Atomic file replacement |
| `mirror` | `Mirror` (`mirror.rs:14`) | Docker Hub mirrors |
| `reference` | `Reference`, `is_local` (`reference.rs:10-145`) | Image name parsing |
| `registry` | `Client`, `Error`, `Platform`, `Progress`, `PushProgress`, `Credentials`, `LooseCredentials`, `ConfigSource`, `set_config_source`, `set_proxy_source` | Pull, push and login |
| `roots` | `Mode`, `merge`, `bundled`, `Host`, `set_host`, `trusted`, `host_export` (`roots.rs:42-327`) | Merged TLS roots |
| `storage` | `FILE`, `MARKER`, `Choice`, `Unavailable`, `resolve`, `read`, `write`, `clear` (`storage.rs:19-112`) | The chosen data folder |
| `store` | `Store`, `Image`, `Layer`, `RunConfig`, `Pin`, `BlobWriter`, `Ingest`, `hash_stream`, `sha256_digest` (`store.rs:26-772`) | The blob store and image index |
| `tags` | `next_link`, `version_order` (`tags.rs:7`, `:13`) | Tag paging and ordering |

### A complete example program

This program pulls and lists; it follows `crates/kiri/src/images.rs:9-11`, `:27-51` and `:74-90`:

```rust
use kiri_image::{Client, Platform, Progress, Reference, Store};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let root = Store::default_root()?;
    let store = Store::open(root)?;

    let reference = Reference::parse("alpine:latest")?;
    let platform = Platform::host_linux();

    let image = Client::new().pull(&store, &reference, &platform, &|p| {
        if let Progress::Resolved { layers, bytes, cached } = p {
            eprintln!("{layers} layers, {bytes} bytes, {cached} cached");
        }
    })?;
    println!("pulled {} {}", image.name, image.digest);

    let mut images = store.images()?;
    images.sort_by(|a, b| a.name.cmp(&b.name));
    for i in images {
        println!("{} {} {} layers", i.name, i.digest, i.layers.len());
    }
    Ok(())
}
```

The error types compose with `?`. `registry::Error` implements `std::error::Error` (`registry.rs:63`), and `reference::ParseError` does the same (`reference.rs:28`). The matched `Progress::Resolved` fields are `layers: usize`, `bytes: u64` and `cached: usize` (`registry.rs:148`).

The tests show the TLS half: `crates/kiri-image/tests/host_roots.rs:22` calls `tls_config(&trusted())`, and `crates/kiri-image/tests/localhost_tls.rs:21-27` builds ureq agents over root sets; `webpki_mode.rs` covers `set_host` and `bundled`. No test pulls, because tests must not use the network; the test suite, not this example, is the proof. `Client::new()` verifies against `roots::trusted()`; override it with `KIRI_TLS_ROOTS`, `SSL_CERT_FILE`, or `roots::set_host`.

## `kiri-proto` as a library

`kiri-proto` is the host-to-guest wire protocol. The transport is vsock, a virtual socket between a virtual machine and its host. The crate has no dependencies (`crates/kiri-proto/Cargo.toml:9-10`) and compiles without the Rust standard library:

```rust
#![forbid(unsafe_code)]
#![cfg_attr(not(test), no_std)]

extern crate alloc;

use alloc::vec::Vec;
```
(`crates/kiri-proto/src/lib.rs:11-16`)

| Constant | Value | Meaning |
|----------|-------|---------|
| `HOST_PORT` | `1024` (`lib.rs:19`) | The vsock port the host listens on |
| `MAX_FRAME` | `1 << 20` (`lib.rs:23`) | The largest frame either side accepts |
| `HEADER` | `6` (`lib.rs:26`) | Length (`u32`) plus kind (`u16`) |
| `MAX_BODY` | `MAX_FRAME - HEADER` (`lib.rs:33`) | The largest body a sender may emit |
| `MAX_OUTPUT_CHUNK` | `64 * 1024` (`lib.rs:36`) | The largest output chunk |
| `INPUT_WINDOW` | `4 << 20` (`lib.rs:40`) | Unconsumed stdin the guest buffers |
| `PROTOCOL` | `11` (`lib.rs:61`) | The wire version |

The other ports are the copy service, the Domain Name System (DNS) relay, the Transmission Control Protocol (TCP) outbound relay and the Universal Serial Bus (USB) passthrough: `COPY_PORT` 1028, `DNS_RELAY_PORT` 1037, `EGRESS_TCP_PORT` 1038 and `USB_PORT` 1040 (`lib.rs:268-282`).

The central type is `Msg<'a>`. It derives `Debug, Clone, Copy, PartialEq, Eq` (`lib.rs:68-71`), so `assert_eq!` and `.expect()` compile; its variants are at `lib.rs:69-265`. `DecodeError` derives `Debug, Clone, Copy, PartialEq, Eq` (`lib.rs:906-907`). `Hello` derives the same (`lib.rs:456-457`) and has five fields: `protocol: u16`, `init_start_ns: u64`, `ready_ns: u64`, `mem_total_kib: u64`, `mem_available_kib: u64` (`lib.rs:457-466`). It has no token, device, target, client, machine or host field; the Share section's `Hello<'a>` is a different type.

`StrList<'a>` is a borrowed string list with `len`, `is_empty`, `iter`, `put` and `put_capped` (`lib.rs:777-833`). `Stream` selects output: `Stdout = 1`, `Stderr = 2` (`lib.rs:735-738`).

The entry points are exact:

- `pub fn encode(&self, out: &mut Vec<u8>)` on `Msg` appends one frame (`lib.rs:1103`).
- `pub fn frame_len(header: &[u8; 4]) -> Result<usize, DecodeError>` returns the total size (`lib.rs:1438`).
- `pub fn decode(frame: &[u8]) -> Result<Msg<'_>, DecodeError>` reads one complete frame (`lib.rs:1447`).
- `DecodeError` is `TooLarge(usize)`, `UnknownKind(u16)`, `Truncated` or `BadUtf8` (`lib.rs:907-912`).

The direct encoders are free functions, not methods: `encode_run` (`lib.rs:1053`), `encode_exec` (`lib.rs:933`), `encode_copy` (`lib.rs:344`), `encode_fs_list` (`lib.rs:380`) and others. `fs_entries` iterates directory entries without allocating (`lib.rs:402`). `takes_no_reply` marks the frames whose decode failure must not produce a reply (`lib.rs:975`).

A complete example frames and decodes one message:

```rust
use kiri_proto::{decode, frame_len, Msg};

fn main() {
    let mut buf = Vec::new();
    Msg::Ping(42).encode(&mut buf);

    let header: [u8; 4] = buf[..4].try_into().expect("four header bytes");
    assert_eq!(frame_len(&header).expect("frame length"), buf.len());
    assert_eq!(decode(&buf).expect("one frame"), Msg::Ping(42));
}
```

The caller must supply two things that the crate omits:

1. **A transport.** The crate performs no input or output. It has no vsock, socket or file call. The caller moves the bytes.
2. **A protocol version check.** The crate defines `PROTOCOL = 11` and a `Hello.protocol` field, but it does not compare them (`lib.rs:42-61`, `:457-466`). The caller must compare `hello.protocol` with `kiri_proto::PROTOCOL` and refuse a mismatch.

The risk is real. A body is a fixed field sequence that `decode` reads in order, so an inserted field shifts every later field. `frame_len` reads only the 4-byte length prefix; `HEADER` is the full 6-byte prefix that `decode` expects. `PROTOCOL` is `11`, and the comment records eleven incompatible steps (`lib.rs:42-61`). The version is `0.0.0` from a checkout (`Cargo.toml:6-8`). There is no semantic-version promise. Protocol 9 added `Limits::swap_max` to the `Limits` struct (`lib.rs:618-630`), and an older agent then reads the limits one field short (`lib.rs:55-57`). A caller pinned to a commit can break when `PROTOCOL` changes.

```mermaid
flowchart TD
    App[Your application] --> Proto[kiri-proto]
    App --> ShareProto[kiri-share-proto]
    Proto --> Transport[Transport you supply]
    ShareProto --> Tls[TLS transport you supply]
    App --> Image[kiri-image]
    Image --> Fs[File system and network]
    App --> Vmm[kiri-vmm]
    Vmm --> Os[macOS or Linux only]
```

## `kiri-share-proto` as a library

`kiri-share-proto` frames the Share tunnel to the edge, the hosted relay. It is also `no_std` plus an allocator (`crates/kiri-share-proto/src/lib.rs:33-38`) and depends only on `hmac` and `sha2` (Hash-based Message Authentication Code and Secure Hash Algorithm 256), both without default features (`crates/kiri-share-proto/Cargo.toml:9-12`).

| Item | Value or shape | Meaning |
|------|----------------|---------|
| `PROTOCOL` | `1` (`lib.rs:42`) | The Share wire version |
| `FEATURE_ATTEST` | `1` (`lib.rs:46`) | The client can answer a challenge |
| `FEATURE_LANES` | `2` (`lib.rs:49`) | The client can open extra connections |
| `FEATURE_WINDOW` | `4` (`lib.rs:54`) | The client uses the edge window without lanes |
| `ALPN` | `b"kiri-share/1"` (`lib.rs:58`) | Application-Layer Protocol Negotiation identifier |
| `HEADER` | `6` (`lib.rs:61`) | Length plus kind |
| `MAX_CHUNK` | `32 * 1024` (`lib.rs:64`) | Largest data payload |
| `MAX_FRAME` | `64 * 1024` (`lib.rs:67`) | Largest frame accepted |
| `INITIAL_WINDOW` | `256 * 1024` (`lib.rs:71`) | Initial flow-control credit |
| `Msg<'a>` | 17 variants (`lib.rs:73-111`) | Session, stream, lane and attestation messages |
| `Hello<'a>` | 9 fields (`lib.rs:113-136`) | Protocol, token, device, name, target, client, features, machine, host |
| `Welcome<'a>` | 8 fields (`lib.rs:138-159`) | Web address, rate, remaining, warning, domains, lanes, lane_key, window |
| `Msg::encode` | `pub fn encode(&self, out: &mut Vec<u8>)` (`lib.rs:227`) | Appends one frame |
| `decode` | `pub fn decode(frame: &[u8]) -> Result<Msg<'_>, DecodeError>` (`lib.rs:381`) | Decodes one frame |
| `frame_len` | `pub fn frame_len(header: &[u8; 4]) -> Result<usize, DecodeError>` (`lib.rs:372`) | Total frame size |
| `data_header`, `chunk_header` | Header builders (`lib.rs:303`, `:291`) | Zero-copy reads and chunks |
| `attest::proof` | `pub fn proof(key: &[u8; KEY_LEN], nonce: &[u8; NONCE_LEN], token: &str, device: &str) -> [u8; MAC_LEN]` (`attest.rs:42`) | The client answer to a challenge |
| `attest::verify` | `pub fn verify(key: &[u8; KEY_LEN], nonce: &[u8; NONCE_LEN], token: &str, device: &str, answer: &[u8; MAC_LEN]) -> bool` (`attest.rs:47`) | A constant-time check |
| `attest::parse_key` | `pub fn parse_key(s: &str) -> Option<(&str, [u8; KEY_LEN])>` (`attest.rs:53`) | Reads an `id:hex` build key |

`attest::KEY_LEN`, `NONCE_LEN` and `MAC_LEN` (the message authentication code) are all `32` (`attest.rs:19-23`). A visitor is one connection from the public internet. A lane is an extra connection that carries chunks of the same streams. A client that sets `FEATURE_ATTEST` may receive `Challenge`; it answers with `proof`, and the edge checks the answer with `verify`. `Msg::encode` is a method; `decode`, `frame_len`, `data_header` and `chunk_header` are free functions. A complete example:

```rust
use kiri_share_proto::{decode, Hello, Msg, PROTOCOL};

fn main() {
    let hello = Hello {
        protocol: PROTOCOL, token: "account-token", device: "device-id",
        name: "web", target: "localhost:3000", client: "example 1.0",
        features: 0, machine: "", host: "",
    };
    let mut buf = Vec::new();
    Msg::Hello(hello).encode(&mut buf);
    assert_eq!(decode(&buf).expect("one frame"), Msg::Hello(hello));
}
```

`Hello` and `Msg` both derive `Copy` and `PartialEq` (`lib.rs:73`, `:113`), so the two uses of `hello` are copies and the comparison compiles.

The caller supplies the transport. That transport must be TLS on port 443 with the `ALPN` value, because the edge separates tunnel clients from visitors on the same port (`lib.rs:3-6`). The crate provides no TLS code.

## `kiri-vmm` as a library

`kiri-vmm` is the virtual machine monitor (VMM) library. It exports two plain types on every target:

```rust
#[derive(Debug, Clone)]
pub struct ShareDir {
    pub name: String,
    pub dir: PathBuf,
}

#[derive(Debug, Clone)]
pub struct Share {
    pub tag: String,
    pub dirs: Vec<ShareDir>,
}
```
(`crates/kiri-vmm/src/lib.rs:12-28`)

The rest depends on the target operating system:

```rust
#[cfg(target_os = "macos")]
mod apple;
#[cfg(target_os = "macos")]
pub use apple::*;

#[cfg(any(target_os = "linux", all(test, unix)))]
mod process;
#[cfg(target_os = "linux")]
pub use process::*;
```
(`crates/kiri-vmm/src/lib.rs:30-39`)

On macOS, `apple` exports `Config`, `Event`, `Vm`, `VsockStream`, `Handler`, `Connector` and `rosetta_installed` (`apple.rs:29-437`). `Config` fields: `cpus: usize`, `memory_mib: u64`, `kernel: PathBuf`, `initrd: PathBuf` (the initial process image), `cmdline: String`, `console: Option<OwnedFd>`, `agent_port: u32`, `disk: Option<PathBuf>`, `share: Option<Share>`, `rosetta_tag: Option<String>` (Apple's x86-64 translation layer) and `nat_mac: Option<String>` (`apple.rs:29-49`). `Event` is `GuestConnected(OwnedFd)` or `Stopped(Option<String>)`; `VsockStream` exposes `pub fd: OwnedFd`; `Handler` is `Box<dyn Fn(VsockStream) + Send + Sync>`; `Connector` is opaque and has `connect(&self, port: u32) -> io::Result<VsockStream>`. `Vm` has `start`, `next_event`, `listen`, `connect` and `connector`, plus `is_supported`, `force_stop`, `retire`, `is_running` and `set_memory_target` (`apple.rs:143-368`). The minimum boot sequence is `Vm::start(cfg: Config) -> io::Result<Vm>`, `next_event(&self, timeout: Duration) -> Option<Event>`, then `connect(&self, port: u32) -> io::Result<VsockStream>`. `kiri-vmm` is a building block, not a supported product entry point.

On Linux, `process` exports the same names with a different implementation (`process.rs:20-248`). `Vm::start` runs `initrd` as a root process. `Config` keeps the same names so one literal compiles on both targets. On Linux it uses `initrd`, `disk`, `console` and `agent_port`; the kernel, processor, share, memory and network fields are not used (`process.rs:116-146`). `Vm` has `agent_dir` and `on_stop`, which macOS lacks (`process.rs:153`, `:165`). `rosetta_installed()` returns `false` (`process.rs:80-82`).

A caller is locked to macOS or Linux. On Windows, neither module compiles, so only `ShareDir` and `Share` exist.

## What is not a library

### `kiri`

A caller cannot link `kiri`. The substitute is the Docker Engine API over the daemon socket. The socket is `$HOME/.kiri/run/docker.sock`, or the path in `KIRI_SOCKET` (`crates/kiri/src/daemon/mod.rs:63-92`). On Linux as root the default is `/run/kiri/docker.sock` (`crates/kiri/src/daemon/mod.rs:70-72`), so set `KIRI_SOCKET` to that path in the example below. The API version is `1.47` (`crates/kiri/src/daemon/http.rs:11`), and the minimum is `1.24` (`crates/kiri/src/daemon/http.rs:16`).

A minimal Rust client uses only the standard library. It creates a container, starts it, then lists images:

```rust
use std::io::{Read, Write};
use std::os::unix::net::UnixStream;

fn request(path: &str, req: &str) -> std::io::Result<String> {
    let mut sock = UnixStream::connect(path)?;
    sock.write_all(req.as_bytes())?;
    let mut reply = String::new();
    sock.read_to_string(&mut reply)?;
    Ok(reply)
}

fn main() -> std::io::Result<()> {
    let path = std::env::var("KIRI_SOCKET").unwrap_or_else(|_| {
        format!("{}/.kiri/run/docker.sock", std::env::var("HOME").unwrap())
    });
    let body = r#"{"Image":"alpine","Cmd":["echo","hello"]}"#;
    let create = format!(
        "POST /v1.47/containers/create?name=demo HTTP/1.1\r\nHost: kiri\r\n\
Content-Type: application/json\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}",
        body.len()
    );
    let reply = request(&path, &create)?;
    let id = reply.split("\"Id\":\"").nth(1).unwrap().split('"').next().unwrap();
    let start = format!(
        "POST /v1.47/containers/{id}/start HTTP/1.1\r\nHost: kiri\r\n\
Content-Length: 0\r\nConnection: close\r\n\r\n"
    );
    request(&path, &start)?;

    let list = "GET /v1.47/images/json HTTP/1.1\r\nHost: kiri\r\nConnection: close\r\n\r\n";
    println!("{}", request(&path, list)?);
    Ok(())
}
```

This client uses `std::os::unix::net::UnixStream`, so it is Unix-only. The Rust standard library has no Windows named-pipe client. On Windows, use the `docker` CLI with the `\\.\pipe\kiri` named pipe.

The body is JavaScript Object Notation (JSON). The create call answers 201 and the start call answers 204; `GET /images/json` answers the list. This reads whole replies into one string. Streaming routes need chunked transfer decoding. Document 04 gives the routes.

The same result with the `docker` command line tool:

```sh
./target/release/kiri daemon &
SOCKET=${KIRI_SOCKET:-$HOME/.kiri/run/docker.sock}
# On Linux as root, set SOCKET=/run/kiri/docker.sock.
docker context create kiri --docker host=unix://$SOCKET
docker --context kiri run --rm alpine echo hello
docker --context kiri images
```
(`docs/development.md:50-57`)

`cargo build --release` makes `./target/release/kiri`. The `docker run` line sends `POST /containers/create` and `POST /containers/{id}/start`; `GET /containers/{id}/json` inspects the container.

### `kiri-init`

`kiri-init` is Process Identifier (PID) 1 of the Linux guest. It has only `fn main` (`crates/kiri-init/src/main.rs:17-20`), so a caller cannot call it as a library. Use `kiri-proto` or start the agent process, which mounts kernel filesystems, dials the host over vsock, and exits when the host goes away (`crates/kiri-init/src/main.rs:1-7`).

### `kiri-win`

`kiri-win` is the Windows program. It has only `fn main` and private modules (`crates/kiri-win/src/main.rs:15-60`), so a caller must copy source files by path. The supported Windows path is the Docker API on the `\\.\pipe\kiri` named pipe (`crates/kiri-win/src/main.rs:1-13`).

## How to depend on the libraries today

The source repository is `https://github.com/libracoder/kiri`. There are three options.

**Git dependency on a tag:**

```toml
[dependencies]
kiri-image = { git = "https://github.com/libracoder/kiri", tag = "v0.2.2" }
```

`git tag --list` shows 8 tags, `v0.1.14` through `v0.2.2`, read on 2026-11-27; `git describe` reports `v0.2.2-247-g7df2881`. The signatures here were read at commit `7df2881e47f19d263e2b5442904fc19e8f1672d8`. Tag `v0.2.2` is 247 commits older, so a method added after the tag, such as `pull_with`, `set_proxy_source` or `hold_image`, may not exist at the tag. Prefer the commit for the documented API, or check the tag's source.

**Git dependency on a commit:**

```toml
[dependencies]
kiri-image = { git = "https://github.com/libracoder/kiri", rev = "7df2881e47f19d263e2b5442904fc19e8f1672d8" }
```

Get the full commit with `git rev-parse HEAD`; this document uses `7df2881e47f19d263e2b5442904fc19e8f1672d8`. A commit cannot move. The cost is that the line is unreadable.

**Path dependency:**

```toml
[dependencies]
kiri-image = { path = "../kiri/crates/kiri-image" }
```

This is fastest for local work. The cost is a dependency on a directory outside the package.

The tag resolves, and it gives the source manifest, which says `0.0.0` (`Cargo.toml:6-8`). The private release build rewrites that line to the tag value only for the binaries it builds (`RELEASES.md:17-20`). A consumer that fetches the tag still sees `0.0.0`. A caller must pin a tag or a commit, not a semantic version. A requirement such as `version = "0.2.2"` will not match.

The licence is Apache-2.0 (`Cargo.toml:10`, `LICENSE:1-3`). Section 6 of that licence does not grant trademark rights (`LICENSE:139-141`). The README says the name "Kiri" and the Kiri logo are not covered by the licence, and forks must use a different name and logo (`README.md:371-373`).

## What would have to change for crates.io publication

The workspace manifest says `publish = false` (`Cargo.toml:11`). Publication needs: `publish = true`; a real version in place of `0.0.0` (`Cargo.toml:6-8`); the absent `repository` and `readme` fields; each crate has no crate-local README, though the repository root has one (`license` and `description` already exist); the `kiri` package cannot be published under that name because crates.io already has an unrelated `kiri` crate; internal `path` dependencies replaced by versions, or publication in this order: `kiri-proto`, `kiri-share-proto`, `kiri-image`, `kiri-vmm`, `kiri`, `kiri-init`, `kiri-win` (`crates/kiri/Cargo.toml:10-12`, `:32`, `crates/kiri-init/Cargo.toml:10`, `crates/kiri-win/Cargo.toml:16`); and a stability promise for `PROTOCOL = 11` (`crates/kiri-proto/src/lib.rs:42-61`) and Share's `PROTOCOL = 1` (`crates/kiri-share-proto/src/lib.rs:42`). `Cargo.toml:11` says publication is not planned.

## A decision table

| Goal | Best option | Why |
|------|-------------|-----|
| Run containers from Rust | Start `kiri daemon`, use the Engine API socket | No `kiri` library target |
| Pull and store images | `kiri-image` by Git tag or path | Complete pull and store API |
| Speak the host-to-guest protocol | `kiri-proto` | `no_std`, no transport |
| Build a Share tunnel client | `kiri-share-proto` plus TLS | Frames and attestation |
| Boot the Kiri VM | `kiri-vmm` on macOS or Linux | Platform-gated library |
| Embed the whole runtime | Not possible; vendor the source | No library target |

## Aha

**Aha:** The crate split is what makes library use possible. A single crate would force a caller to take the daemon, the VM and the desktop application. `kiri-proto` declares `#![cfg_attr(not(test), no_std)]` (`crates/kiri-proto/src/lib.rs:12`), `kiri-share-proto` the same (`crates/kiri-share-proto/src/lib.rs:34`), and `kiri-proto` has no dependencies (`crates/kiri-proto/Cargo.toml:9-10`), so a caller can reuse the frame encoder without a transport or an operating system. The cost: these are building blocks, not a supported product surface, with no published version, no semantic-version promise, and encodings that change with `PROTOCOL`.

## Source map

| Path | Lines | What it proves |
|------|-------|----------------|
| `Cargo.toml` | 6-8 | `version = "0.0.0"` |
| `Cargo.toml` | 10-11 | `license = "Apache-2.0"`, `publish = false` |
| `crates/kiri/src/main.rs` | 10-118 | Private module declarations; no library target |
| `crates/kiri-image/src/registry.rs` | 29-1783 | `Client`, `Error`, `Platform`, `Progress`, pull and push |
| `crates/kiri-proto/src/lib.rs` | 11-61 | `no_std`, `extern crate alloc`, frame constants, `PROTOCOL = 11` |
| `crates/kiri-proto/src/lib.rs` | 69-1447 | `Msg`, `Stream`, `StrList`, `frame_len`, `decode` |
| `crates/kiri-share-proto/src/lib.rs` | 33-381 | `no_std`, Share constants, `Msg`, `Hello`, `Welcome`, `decode` |
| `crates/kiri-vmm/src/lib.rs` | 12-39 | `ShareDir`, `Share` and the platform gate |
| `crates/kiri-vmm/src/process.rs` | 20-248 | Linux `Config`, `Event`, `Vm`, `Connector` |
| `crates/kiri/src/daemon/mod.rs` | 63-92 | `KIRI_SOCKET`, `/run/kiri/docker.sock`, else `~/.kiri/run/docker.sock` |

## What to read next

- [Overview](00-overview.md) gives the whole system and the platform paths.
- [Docker Engine API](04-docker-engine-api.md) gives the routes for process control.
- [Guest Wire Protocol](06-guest-wire-protocol.md) explains every `kiri-proto` frame.
- [Images and Registries](11-images-and-registries.md) explains the `kiri-image` behaviour.
- [Share](15-share.md) explains the tunnel that `kiri-share-proto` frames.
- [Build, Test and Release](19-build-test-release.md) explains the tag and version process.
