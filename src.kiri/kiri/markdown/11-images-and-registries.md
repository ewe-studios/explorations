---
title: Images and Registries
---

# Images and Registries

Kiri is a container runtime. It serves the Docker Engine Application Programming Interface (API), so Docker clients and the `docker` Command Line Interface (CLI) can use it. A daemon runs in the background and does the work.

Kiri runs Linux containers inside a Linux virtual machine. The machine that runs Kiri is the host. The virtual machine is the guest. The host may be macOS, Windows or Linux.

A blob is one file in a store, named by the Secure Hash Algorithm 256 (SHA-256) of its bytes. A digest is the SHA-256 hash of a manifest, a config or a blob, written as `sha256:` and 64 hexadecimal digits. A layer is one file system change, usually shipped as a compressed tar archive. An image is a stack of layers plus a config. A registry is a server that serves images. A repository is a named collection of images in a registry. A tag names one image in a repository. A manifest lists one image's config and layers. An index lists one manifest for each platform.

`kiri-image` is the only crate in Kiri that talks to registries. It turns a written image reference into verified blobs in one Content Addressable Storage (CAS) on the host, and it records each image in an index beside those blobs. The crate never unpacks the compressed blobs. The guest unpacks them later, at container start. This division is the thesis of the crate, and it decides almost every design choice in this document.

The crate exposes the reference parser, the registry client, the blob store, the archive module, the mirror and insecure-registry settings, the root-certificate loader and the cancellation token. `Layer` describes one layer, `RunConfig` holds what a container needs to start, and `Insecure` is one `insecure-registries` entry. `set_proxy_source` installs a proxy lookup that every client follows. The daemon and the CLI both open the same store folder. The store uses a lock and an atomic replace to keep the index whole.

```rust
pub use cancel::Cancel;
pub use config::{Insecure, RegistryConfig};
pub use connect::tls_config;
pub use mirror::Mirror;
pub use reference::Reference;
pub use registry::{
    Client, ConfigSource, Credentials, LooseCredentials, Platform, Progress, PushProgress, set_config_source,
    set_proxy_source,
};
pub use store::{Image, Layer, RunConfig, Store};
```
Source: `crates/kiri-image/src/lib.rs:19-28`.

## References: one written name, three parts

A `Reference` holds a registry, a repository and a tag or digest. The parser accepts the forms people type and the forms `docker` accepts. It rejects anything that could escape its meaning when written into a file or another program's arguments.

```rust
pub struct Reference {
    /// Registry as written in the reference (`docker.io`, `ghcr.io`, `localhost:5000`).
    pub registry: String,
    /// Repository path (`library/alpine`, `owner/app`).
    pub repository: String,
    /// Tag or digest (`latest`, `sha256:…`).
    pub reference: String,
}

pub struct ParseError(pub String);
```
Source: `crates/kiri-image/src/reference.rs:9-20`.

The error is a one-field tuple struct; its `Display` writes `invalid image reference: {text}`. It never panics on bad input.

### The grammar

Each part has a fixed grammar. The parser applies these checks in order (`reference.rs:31-98`).

| Step | Check | Rule, and examples that fail |
| --- | --- | --- |
| 1 | Whole input | non-empty, no whitespace: `a b` |
| 2 | Digest, when `@` is present | `sha256:` and 64 hexadecimal digits, either case. A trailing `:tag` before `@` must be valid and is removed. Digest failures: `sha256:short`, `sha256:gg…`. Tag-removal failure: `alpine:@sha256:<64 hex>`, an empty tag |
| 3 | Tag or port, when no `@` is present | the last colon is a tag when no `/` follows it; otherwise it is part of the registry's port. With no tag, the default is `latest`. Tag is 1 to 128 bytes, first byte a letter of any case, digit or `_`, all bytes a letter, digit, `_`, `.` or `-`: `alpine:`, `alpine:.x`, `alpine:-x`, `alpine:..` |
| 4 | Name, the part before any `@` | non-empty, no uppercase: `Alpine` |
| 5 | Registry choice | first segment with a dot or a colon, or `localhost`, is the registry; else `docker.io`, with `library/` when there is no slash |
| 6 | Canonical registry | labels of 1 to 63 letters, digits, `-` or `_`, host at most 253; port 1 to 65535, no leading zero; a bracketed IPv6 address, with an optional port after `]`: `host:99999/app:1`, `[not-ipv6]:5000/app:1`, `evil".com/x:1` |
| 7 | Repository | non-empty; each `/` segment non-empty, first and last byte a lowercase letter or digit, all bytes a lowercase letter, digit, `.`, `_` or `-`. An earlier colon stays in the name and fails this rule: `/x`, `-bad/app:1`, `bad-/app:1`, `bad_/app:1`, `docker.io/.bad:1`, `docker.io/bad.:1`, `docker.io/a/../b:1`, `alpine:1:2`, `ghcr.io/o/r:1:2` |

No separate whole-reference limit applies. The limits are the host at 253 characters, each label at 63, the tag at 128 and the digest at 64 hexadecimal digits (`reference.rs:6-7`, `36-40`, `89-94`; `config.rs:22-24`, `126-150`).

The first snippet removes a tag that sits before a digest. It is adapted from the parser into a function for this page.

```rust
fn strip_tag_before_digest(name: &str) -> Result<&str, ()> {
    let valid_tag = |t: &str| {
        t.as_bytes().first().is_some_and(|b| b.is_ascii_alphanumeric() || *b == b'_')
            && t.len() <= 128
            && t.bytes().all(|b| b.is_ascii_alphanumeric() || b"_.-".contains(&b))
    };
    // `name:tag@digest` names the digest; the tag is only a label, as
    // in Docker, but it must still be a valid one.
    match name.rfind(':') {
        Some(i) if !name[i..].contains('/') => {
            if !valid_tag(&name[i + 1..]) {
                return Err(());
            }
            Ok(&name[..i])
        }
        _ => Ok(name),
    }
}
```
Adapted from `crates/kiri-image/src/reference.rs:36-55`.

The tag-or-port rule is the key ambiguity, because `localhost:5000/app` and `alpine:3.20` look alike.

```rust
fn split_tag(input: &str) -> (&str, &str) {
    // A colon after the last slash is a tag; one before it is a port.
    match input.rfind(':') {
        Some(i) if !input[i..].contains('/') => (&input[..i], &input[i + 1..]),
        _ => (input, "latest"),
    }
}
```
Adapted from `crates/kiri-image/src/reference.rs:58-62`.

The registry rule then reads the first segment.

```rust
const DOCKER_HUB: &str = "docker.io";

fn split_registry(name: &str) -> (String, String) {
    let (registry, repository) = match name.split_once('/') {
        Some((first, rest)) if first.contains('.') || first.contains(':') || first == "localhost" => {
            (first.to_owned(), rest.to_owned())
        }
        _ => (DOCKER_HUB.to_owned(), name.to_owned()),
    };
    let repository = if registry == DOCKER_HUB && !repository.contains('/') {
        format!("library/{repository}")
    } else {
        repository
    };
    (registry, repository)
}
```
Adapted from `crates/kiri-image/src/reference.rs:73-83`.

Common inputs:

| Input | Registry | Repository | Reference |
| --- | --- | --- | --- |
| `alpine` | `docker.io` | `library/alpine` | `latest` |
| `nginx:1.27-alpine` | `docker.io` | `library/nginx` | `1.27-alpine` |
| `bitnami/redis:7` | `docker.io` | `bitnami/redis` | `7` |
| `ghcr.io/o/r:v1` | `ghcr.io` | `o/r` | `v1` |
| `localhost:5000/app` | `localhost:5000` | `app` | `latest` |
| `[::1]:5000/app:1` | `[::1]:5000` | `app` | `1` |
| `alpine@sha256:<64 hex>` | `docker.io` | `library/alpine` | `sha256:<64 hex>` |
| `kindest/node:v1.37.0@sha256:<64 hex>` | `docker.io` | `kindest/node` | `sha256:<64 hex>` |

Source: `crates/kiri-image/src/reference.rs:165-197`.

Each rejection follows from a table rule. The test list at `reference.rs:207-242` covers these cases, and the comment at `reference.rs:84-95` states why the checks exist: a reference is written into `buildkitd.toml`, log lines and other programs' arguments, so a quote or a backslash in a loaded name could close a string.

`Reference::api_host` returns `registry-1.docker.io` for Docker Hub and the written registry otherwise (`reference.rs:102-104`). `Reference::via` builds the same image on a mirror host and keeps the tag or digest (`reference.rs:120-126`).

## The registry client

`Client` holds the connection agent, the credentials, a snapshot of the registry settings and two mirror flags. The caches are not fields. They are process-wide statics, so the next pull skips this one's handshakes.

```rust
pub struct Client {
    agent: ureq::Agent,
    credentials: Option<Credentials>,
    /// daemon.json's registry settings, as they were when the client was made.
    config: Arc<RegistryConfig>,
    use_mirrors: bool,
    mirror_scheme: Option<(String, &'static str)>,
}
```
Source: `crates/kiri-image/src/registry.rs:372-386`.

### Where the caches live

Four shared caches are process-wide statics (`registry.rs:624-641`, `745-756`).

| Static | Key | Value and lifetime | Eviction |
| --- | --- | --- | --- |
| `TOKENS` | `registry/repository actions who` | `Authorization` header and a deadline; 90 percent of the stated life, at most 3600 seconds | an expired entry is removed on read; each insert prunes expired entries |
| `CHALLENGES` | registry host | last challenge without scope | a new challenge overwrites it |
| `MANIFESTS` | `registry/repository@digest who` | digest-addressed manifest bytes; at most 4 mebibytes (MiB) in total | the whole cache clears when a new entry would pass the budget |
| `SCHEMES` | canonical host | the scheme it answered on; 300 seconds, or 30 for a host that answered neither | expired entries drop at the 256-host cap, then all entries |

`who` is `-` for an anonymous client, or a SHA-256 of the username, password, identity token and registry token (`registry.rs:929-944`). The key hashes the login credentials, not the short-lived bearer tokens it stores, so a refresh does not change the key.

### Configuration

The daemon reads its settings file, `daemon.json`, and installs one `ConfigSource`. A `ConfigSource` is a function pointer. It returns a shared snapshot of the registry settings.

```rust
pub type ConfigSource = fn() -> Arc<RegistryConfig>;
static CONFIG_SOURCE: std::sync::OnceLock<ConfigSource> = std::sync::OnceLock::new();

pub fn set_config_source(f: ConfigSource) {
    let _ = CONFIG_SOURCE.set(f);
}
```
Source: `crates/kiri-image/src/registry.rs:409-415`.

`Client::new` asks the source for the current snapshot. If no source is installed, as in the CLI's own pulls and in tests, it uses the default: every registry over verified Hypertext Transfer Protocol Secure (HTTPS), and Docker Hub direct (`registry.rs:836-840`). `Client::with_config` replaces the snapshot for one client (`registry.rs:842-846`).

### Credentials from `docker login`

Credentials arrive as an `X-Registry-Auth` header or a `POST /auth` body. Both carry a base64url JavaScript Object Notation (JSON) object. `Credentials` reads that object the way Docker reads an `AuthConfig`. The `identity_token` is an Open Authorization (OAuth) refresh token from an earlier login.

```rust
pub struct Credentials {
    pub username: String,
    pub password: String,
    /// `base64(user:password)`, which some clients send instead.
    pub auth: String,
    pub server_address: String,
    /// An OAuth refresh token from an earlier login.
    pub identity_token: String,
    /// A bearer token to use as is.
    pub registry_token: String,
}
```
Source: `crates/kiri-image/src/registry.rs:165-176`.

The reader matches keys in any case, and a JSON null leaves a field as it was (`registry.rs:178-185`). Unknown fields are skipped. `LooseCredentials` reads one `X-Registry-Config` entry more loosely: a non-object is empty, and a wrong-typed field is skipped while the rest stays (`registry.rs:190-197`).

`Credentials::from_header` decodes the header, fills a missing username from an `auth` field holding `base64(user:password)`, and returns `None` when no usable sign-in is present (`registry.rs:351-362`). `basic()` builds the `Basic` header value, which is `base64(username:password)`.

```rust
(!self.username.is_empty()).then(|| format!("Basic {}", crate::b64::encode(format!("{}:{}", self.username, self.password).as_bytes())))
```
Source: `crates/kiri-image/src/registry.rs:364-366`.

Bearer authentication sends a token in the `Authorization` header.

### Tokens

`Client::authed` makes a request and answers a 401 challenge once. A 401 means the request is not authorized. On the first attempt it sends a cached token, or the `registry_token` as a bearer header, if either exists. On a 401 that came from the registry's own origin, it reads `WWW-Authenticate`, drains the response, gets an answer and retries (`registry.rs:1551-1589`).

The token request uses three challenge parameters. The `realm` is the token server address. The `service` names the token audience, which is the registry the token is for. The `scope` is the access asked for (`registry.rs:1593-1606`).

```rust
fn refresh_form<'a>(c: &'a Credentials, service: &'a str, scope: Option<&'a str>) -> Vec<(&'static str, &'a str)> {
    let mut form = vec![("grant_type", "refresh_token"), ("refresh_token", c.identity_token.as_str()), ("service", service), ("client_id", "kiri")];
    if let Some(s) = scope {
        form.push(("scope", s));
    }
    form
}
```
Adapted from `crates/kiri-image/src/registry.rs:1620-1626`. Without an identity token, the client sends a GET with `scope`, `service` and `account` as query parameters, plus Basic auth when credentials exist (`registry.rs:1628-1645`).

The refresh-token field is `refresh_token`. A 401 (not authorized) or 403 (access denied) from the token service returns `Error::Status` with the body `unauthorized: incorrect username or password`. Any status other than 200 (OK) returns an empty-body `Error::Status` (`registry.rs:1646-1652`).

```rust
struct Token {
    token: Option<String>,
    access_token: Option<String>,
    expires_in: Option<u64>,
}

// Tail of Client::token, with `t` parsed from the response body.
let ttl = Duration::from_secs(t.expires_in.filter(|&s| s > 0).unwrap_or(60));
Ok((t.token.or(t.access_token).ok_or_else(|| Error::Http("token response had no token".into()))?, ttl))
```
Source: `crates/kiri-image/src/registry.rs:1653-1656`; the struct is at `1923-1928`. The text is an excerpt from the method.

The code defaults `expires_in` to 60 seconds when the registry does not give a positive value. A source comment records that Docker Hub gives 300 seconds (`registry.rs:621-624`).

`Platform` parses `linux/amd64`, `linux/arm64/v8` and bare `amd64`; a third component is ignored. It maps `x86_64` to `amd64` and `aarch64` to `arm64` (`registry.rs:77-99`). `host_linux` is Linux on this machine's processor architecture (`registry.rs:101-109`).

`Progress` reports a pull (`Resolved`, `Layer`, `Downloading`, `LayerDone`, `MirrorFallback`, `FromMirror`); `PushProgress` reports a push (`Exists`, `Uploading`, `Pushed`). The daemon turns them into API progress lines (`registry.rs:118-161`).

## The pull flow

A pull has two halves. `resolve` reads the manifest and picks one platform. `download_layers` fetches the config and the layers, verifies them and records the image (`registry.rs:1136-1358`).

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Store
    participant R as Registry
    participant T as Token service
    C->>R: GET manifest with cached token or none
    alt no cached token
        R-->>C: 401 and WWW-Authenticate
        C->>T: GET realm with scope and service
        T-->>C: token and expires_in
    end
    C->>R: GET manifest with Bearer token
    R-->>C: index with one manifest per platform
    C->>C: choose the wanted platform
    C->>R: GET the platform manifest
    R-->>C: manifest with config and layers
    C->>R: GET config JSON blob
    C->>R: GET layer blobs four at a time
    R-->>C: config JSON or layer bytes
    C->>S: write tmp file and verify digest
    C->>S: rename into blobs sha256
    C->>S: put_image updates images.json
```

`put_image` is the store call that writes one image record into `images.json`. The diagram shows the index path. When the manifest is a single manifest with `config` and `layers`, the client skips the platform choice and uses it directly (`registry.rs:1172-1177`).

### Which digest is checked

A pull by digest must get exactly that content. The computed SHA-256 of the manifest bytes must equal the reference, for the index and the platform manifest (`registry.rs:1144-1146`, `1167-1169`).

A pull by tag is different. The client computes the hash and uses it as the digest; it does not read `Docker-Content-Digest`. When the body is an index, each entry's `digest` must equal the computed hash of the child it names. So the index entry is the authority for a child, and the computed hash is the authority for a tag (`registry.rs:1149-1178`).

The resolve step fetches the manifest with the `ACCEPT` header. It offers the Open Container Initiative (OCI) index, the Docker manifest list, the OCI manifest and the Docker manifest (`registry.rs:19-22`). When the body has `manifests`, the client takes the first entry whose `os` and `architecture` match the wanted `Platform` (`registry.rs:1150-1165`). A variant such as `v8` is not compared, so two entries with the same pair are not told apart. If none matches, `Error::NoPlatform` lists the available platforms (`registry.rs:1156-1164`).

### Layers and resume

The download half fetches the config and the layers from the registry that resolved the image. It uses a fixed number of workers on a shared queue. The queue is sorted by size, and each worker takes from the end with `pop`, so the largest layer starts first. The pull takes as long as its slowest stream, and the big layer must not start last (`registry.rs:1204-1210`, `1271`).

```rust
/// Layers downloaded at once. Registries and content delivery networks serve a few
/// streams well; more mostly adds contention.
const PARALLEL_LAYERS: usize = 4;
```
Source: `crates/kiri-image/src/registry.rs:24-26`.

```rust
use std::sync::Mutex;
use kiri_image::Layer;

fn size_queue<'a>(layers: &'a [Layer]) -> Mutex<Vec<&'a Layer>> {
    let mut queue = layers.iter().collect::<Vec<_>>();
    queue.sort_by_key(|l| l.size);
    Mutex::new(queue)
}
```
Adapted from `crates/kiri-image/src/registry.rs:1208-1210` into a function for this page.

A layer already in the store is skipped and held by a `Pin`. A `Pin` is a count that stops a blob from being deleted. The pin holds the blob until `put_image` records the image, so a concurrent tag replacement or removal of another image that shares the blob cannot delete it mid-pull (`registry.rs:1212-1215`, `1242-1249`).

`download_with` writes into a `BlobWriter`. The writer hashes every byte with SHA-256 as it goes. It keeps `got`, the number of bytes already written and hashed. To resume, it sends `Range: bytes=<got>-` (`registry.rs:1453-1460`). If the response is not 206 (partial content), it discards the partial file and starts again from zero. The client does not read `Content-Range`. A server that answers 206 with the wrong bytes is caught later, when `finish_pinned` compares the computed hash with the expected digest. The body read is limited to `max - got`, where `max` is the declared size plus one; the extra byte tells a longer body from the end. If the declared size is present, a final count that differs from it is an error (`registry.rs:1396-1451`).

A network error, a 5xx (server error), a 408 (request timeout) or a 429 (too many requests) is retried. The client gives up after `BLOB_TRIES` tries in a row with no progress. `BLOB_TRIES` is 5, and the back-off doubles from 500 milliseconds (`registry.rs:699`, `1441-1447`).

On a match, `finish_pinned` syncs the file, takes the blob lock, pins the destination and renames the temporary file into `blobs/sha256/<hex>`. If the destination is already there with the same size, it keeps it and drops the temporary file (`store.rs:661-679`). On a mismatch it deletes the temporary file and returns an error. A dropped writer also removes its temporary file (`store.rs:682-688`).

The client also keeps the registry's exact manifest and index bytes in the blob store. This lets Kiri's build mirror, the local registry that serves BuildKit, the builder behind `docker build`, answer a digest-pinned `FROM` line with matching digests (`registry.rs:1333-1350`).

## Push, tag, save, load, search and history

Each operation changes the store differently, and each has its own registry sequence.

**Push.** `Client::push` holds every blob of the image first, so a removal cannot take one mid-push (`registry.rs:1786-1788`). For each layer and the config, it sends a HEAD with `pull,push` access. A 200 (OK) means the registry has the blob, and the client reports `PushProgress::Exists`. Any other status starts an upload. The client sends `POST /v2/<repo>/blobs/uploads/`, reads the `Location` header, trims it and rejects an empty value. `joined` makes it absolute against the start address. The PUT request goes to that address plus `?digest=<digest>`, or `&digest=<digest>` when the address already has a query (`registry.rs:1805-1839`). `ok` accepts any 2xx (success) status. `authed` retries once after a 401 challenge; push has no other retry. Last, the client builds an OCI manifest and PUTs it to `/v2/<repo>/manifests/<tag>` (`registry.rs:1840-1856`). The registry credentials go to the upload address only when it is the registry's own origin.

`push` returns before the local record is updated. The daemon then calls `Store::set_pushed`, which records the manifest digest as the image's `RepoDigests` value for every tag of the image in that repository; `RepoDigests` is Docker's list of `repository@digest` names (`store.rs:524-537`). If `set_pushed` fails, the daemon logs a warning and still reports the registry's digest. The registry has the image, and the local `RepoDigests` does not (`crates/kiri/src/daemon/api.rs:1420-1427`).

| Operation | Registry requests | Local store change |
| --- | --- | --- |
| Tag | none | `Image::tagged` copies under the new name; another repository drops the registry digests. `put_image` replaces the same name and frees the blobs only the old image used (`store.rs:106-113`, `513-522`). |
| Save | none | holds every blob, then writes a tar; no store change (`archive.rs:391-438`). |
| Load | none | streams each file into the store, records the images, then removes blobs no image uses (`archive.rs:27-123`). |
| Search | `GET https://index.docker.io/v1/search` with `q` and `n` | none; returns the `results` array (`registry.rs:1659-1668`). |

The save entry builds one `manifest.json` object per image.

```rust
use serde_json::json;

manifest.push(json!({
    "Config": blob(&image.config_digest),
    "RepoTags": tags.iter().map(|t| tagged(t)).collect::<Vec<_>>(),
    "Layers": image.layers.iter().map(|l| blob(&l.digest)).collect::<Vec<_>>(),
}));
```
Source: `crates/kiri-image/src/archive.rs:424-428`, with its import added.

A load accepts a Docker archive with `manifest.json`, or an OCI layout with `index.json` plus `oci-layout`. A hybrid with both uses `manifest.json`, so existing loads stay intact. A content-addressed entry already on disk is hashed in memory and kept, with no rewrite of the disk file (`archive.rs:69-112`). Search forces HTTPS and allows at most 5 redirects.

**History.** `docker history` makes no registry request. The daemon reads the image config blob, which `kiri-image` already stored. A Docker config stores its `history` array oldest first. The daemon walks the array in that stored order and keeps a cursor over the image's `layers` array, which is the manifest's layer order, also oldest first. An entry with `empty_layer: true` contributes size 0 and does not advance the cursor. Every other entry takes the size of the layer at the cursor and advances it. If a non-empty entry has no layer left, its size is 0; a layer with no entry is not shown. The daemon then reverses the collected rows, so the answer is newest first (`crates/kiri/src/daemon/ops.rs:651-679`).

Separately, the client has `hub_tags` and `tags` for tag lists. `hub_tags` uses Docker Hub's API with `last_updated` ordering. `tags` reads `/v2/<repo>/tags/list`, follows `Link` pages and sorts names by `version_order`, which compares runs of digits by value, so `1.10` comes after `1.9` (`registry.rs:1673-1709`, `tags.rs:13-48`).

## Authentication in detail

A registry answers an anonymous request with 401 and a `WWW-Authenticate` header. The header is either `Basic ...` or `Bearer realm="...",service="...",scope="..."`. The parser splits it into key and value pairs and handles quoted values (`registry.rs:1895-1921`).

For `Basic`, the client uses the stored username and password, or fails with a message that names `docker login`. A 403 (access denied) and a 404 (not found) get Docker's wording from `not_found` (`registry.rs:2023-2036`). For `Bearer`, it gets a token as described above and builds `Bearer <token>` (`registry.rs:1602-1606`).

Three safety rules limit where credentials go.

| Rule | Condition |
| --- | --- |
| 1 | Only a challenge from the registry's own origin gets credentials. `is_own_origin` is true only for the same scheme, host and port, or a move from plain Hypertext Transfer Protocol (HTTP) to HTTPS on the same host with the same port or 80 to 443. It is never true for another host or port, or a move down to HTTP (`registry.rs:521-529`, `1566-1571`). |
| 2 | A token realm written as plain HTTP is asked only when the challenge itself arrived over plain HTTP, and only on the registry's own host and port. An HTTPS request never gets a plain HTTP realm (`registry.rs:899-927`). |
| 3 | Redirects are followed by hand, and the `Authorization` header is dropped once a hop leaves the origin (`registry.rs:1503-1546`). |

Docker Hub's challenge is known in advance. The client caches it in `DOCKER_HUB_CHALLENGE`, and `warm_up` fetches the token while two connections to the registry open (`registry.rs:631-634`, `966-1001`).

## Mirrors and insecure registries

`mirror.rs` parses pull-through mirrors of Docker Hub. `config.rs` parses `insecure-registries`. The two files share one rule: a registry keeps verified HTTPS unless a person wrote a setting that says otherwise.

A `Mirror` has a host, an optional path prefix and a flag for a plain HTTP address.

```rust
pub struct Mirror {
    pub host: String,
    pub prefix: Option<String>,
    /// Written `http://`: asked over plain HTTP, as Docker asks such a mirror.
    pub http: bool,
}
```
Source: `crates/kiri-image/src/mirror.rs:13-20`.

A `prefix` goes before the repository, for a mirror that keeps the upstream registry in its path, such as `mirror.example.com/docker.io` (`mirror.rs:13-20`, `reference.rs:116-126`).

`Mirror::parse` accepts `mirror.example.com`, `https://mirror.example.com`, `https://mirror.example.com/docker.io` and `http://mirror.lan:5000` (`mirror.rs:32-66`). A bare address becomes HTTPS. An explicit `http://` stays plain HTTP and is never probed or raised to HTTPS. Docker Hub is refused as a mirror of itself. A user name, a query, a fragment and a path segment such as `.` or `..` are refused (`mirror.rs:41-64`).

`RegistryConfig` holds the insecure list and the mirror list. The default is empty, so every registry uses verified HTTPS and Docker Hub is direct (`config.rs:196-200`).

```rust
pub enum Reach {
    /// Verified HTTPS: every registry nothing below covers.
    Https,
    /// A registry on this machine or listed in `insecure-registries`.
    Insecure,
}
```
Source: `crates/kiri-image/src/config.rs:183-192`.

`Reach::Https` covers every registry that no insecure entry covers, Docker Hub included. `Reach::Insecure` covers a registry on this machine and every listed host or network (`config.rs:239-248`).

### The order of attempts

1. For a Docker Hub image this pull may mirror, the client tries each usable mirror in order. A signed-in pull may mirror only an official `library/` image; any other repository may be private, and its name must not reach a third party. An anonymous pull may mirror any Hub image.
2. A usable mirror is HTTPS, or HTTP when its host may go unverified, which means loopback or listed. So an `http://` mirror must be on this machine or in `insecure-registries` (`config.rs:256-263`).
3. A mirror is asked with no credentials, over the scheme it was written with (`registry.rs:1016-1031`).
4. A mirror that fails at any point hands the pull to the next mirror. The failure is reported as `Progress::MirrorFallback`, and the reason is made printable (`registry.rs:1106-1127`).
5. Docker Hub itself is last, with credentials.

A mirror pull records the name the user asked for and sets `Image.mirror`. The config and layers come from the mirror that resolved the manifest. Blob addresses use the mirror's base. A redirect may send a layer to a content delivery network (CDN), and `Authorization` is dropped off-origin (`registry.rs:1185-1238`, `1503-1546`).

### The scheme rules

An insecure host is probed in one order. The client asks `https://host/v2/` with the certificate unchecked. An answer is any HTTP status; a connect error, timeout, name-resolution failure or Transport Layer Security (TLS) handshake failure is not. The HTTPS probe uses the unverified agent, so any status proves TLS answered. The plain-HTTP probe is stricter: 502, 503 and 504 (gateway errors) are a proxy's report, not an answer. HTTPS wins if it answers; else HTTP; if neither, the scheme stays HTTPS, so the error shows the HTTPS attempt. A found scheme lasts 300 seconds; the failed case 30. Each probe has a 10-second limit; a cancelled pull stops between them and learns nothing (`registry.rs:774-834`).

Docker Hub is always over verified HTTPS. The function `is_hub` covers `docker.io`, `index.docker.io`, `registry-1.docker.io`, `registry.hub.docker.com` and `auth.docker.io`, in any case and with a trailing dot (`config.rs:152-157`).

An `insecure-registries` entry is a host or a network. A host matches as written, so `registry.lan:5000` does not cover `:5001` (`config.rs:27-34`, `210-223`). A network matches only when the registry is written as an address. `is_insecure` calls `host_ip`, which parses a literal IPv4 or bracketed IPv6 address and never resolves a name (`config.rs:266-272`). So a name is never checked against a network, even if it resolves into one: it may have several addresses, and could be checked at one and reached at another. A literal has exactly one address.

A network must be narrow: a private range at any width is allowed. A small range anywhere is allowed: a /16 or longer for IPv4, a /48 or longer for IPv6 (`config.rs:90-118`). A network wide enough to take in the Internet is refused (`config.rs:43-65`).

| Registry host | Setting | Scheme tried first | Certificate check |
| --- | --- | --- | --- |
| Docker Hub name | none | HTTPS | verified |
| `ghcr.io` | none | HTTPS | verified |
| `localhost:5000` | none | HTTPS, then HTTP | unchecked on the HTTPS try |
| `registry.lan:5000` | listed host | HTTPS, then HTTP | unchecked on the HTTPS try |
| `10.1.2.3:5000` | listed network `10.0.0.0/8` | HTTPS, then HTTP | unchecked on the HTTPS try |
| `mirror.lan:5000` | mirror written `http://`, and listed | HTTP only | none |
| `mirror.example.com` | mirror written `https://` | HTTPS only | verified |

Source: `crates/kiri-image/src/config.rs:239-263`, `crates/kiri-image/src/registry.rs:852-865`.

A mirror failure falls through.

```mermaid
flowchart TD
    A[Reference parsed] --> B{Registry is Docker Hub}
    B -->|no| I{Host is loopback or listed insecure}
    B -->|yes| C{This pull may mirror}
    C -->|no| H[Docker Hub itself with credentials]
    C -->|yes| C2{Usable mirror left}
    C2 -->|no| H
    C2 -->|yes| D[Ask mirror with its written scheme]
    D --> E{Mirror resolved and downloaded}
    E -->|yes| F[Record image with mirror name]
    E -->|no| G[Report mirror fallback]
    G --> C2
    I -->|yes| J[HTTPS without certificate check]
    J --> K{Answered}
    K -->|yes| L[Done]
    K -->|no| M[Plain HTTP]
    M --> O{Answered}
    O -->|yes| L
    O -->|no| P[HTTPS without certificate check after no answer]
    I -->|no| N[Verified HTTPS]
```

### The owner rule

A redirect or upload `Location` starts a chain with an owner: the host that began it, the registry or mirror, fixed for every hop (`registry.rs:1503-1546`, `1792-1836`). A hop may use unchecked TLS or plain HTTP only when the owner is unverified and the target is the owner's canonical host, a listed host, or loopback with a loopback owner (`registry.rs:877-897`). A network entry does not qualify a target.

## Root certificates

`roots.rs` builds the roots every verified connection trusts: the platform store and the Mozilla set that Kiri bundles (`roots.rs:1-31`, `74-77`). A company root that the platform trusts then works for pulls and logins. A Linux host without a `ca-certificates` package still reaches Docker Hub.

On Linux the platform store is `/etc/ssl`. On macOS it is the keychain trust settings. On Windows the daemon runs inside the Windows Subsystem for Linux (WSL), so `rustls_native_certs` reads the Linux store under `/etc/ssl`, not the Windows store. A small helper, `kiri-win`, exports the Windows store's extra roots and its distrusted list. The daemon receives them through `set_host` (`roots.rs:23-30`, `166-335`). The Windows store reaches the engine only by that export.

`base()` builds the merged list once. It calls `merge`, which puts the platform roots first, then appends the bundled roots, with no deduplication (`roots.rs:61-72`). `Mode::Merged` calls the platform loader; `Mode::BundledOnly` does not, so the list is exactly the bundled set. `BundledOnly` is selected by `KIRI_TLS_ROOTS=webpki` (`roots.rs:41-57`). `trusted()` returns `base()`, or the host-adjusted list when a host's roots are set.

```rust
pub fn trusted() -> Arc<[CertificateDer<'static>]> {
    let base = base();
    if mode_now() == Mode::BundledOnly {
        return base.clone();
    }
    match HOST.lock().unwrap_or_else(|e| e.into_inner()).as_ref() {
        Some((_, roots)) => roots.clone(),
        None => base.clone(),
    }
}
```
Source: `crates/kiri-image/src/roots.rs:313-322`.

The system roots are read once, on first use, because reading the macOS keychain asks Security.framework about each certificate (`roots.rs:255-267`). `SSL_CERT_FILE` and `SSL_CERT_DIR` replace the platform store, as curl and OpenSSL do (`roots.rs:434-451`). They change `system()`, and `system()` is called only in `Merged` mode. In `BundledOnly` mode they have no effect.

### The "Never Trust" case

A distrusted root stays out even when the bundled set has it. macOS reports "Never Trust" in the user or admin trust settings; Windows reports it in the Disallowed store, or as a root whose Server Authentication Extended Key Usage (EKU) is disabled. `without` removes them (`roots.rs:151-161`).

A root that signs its own certificate is self-issued or self-signed. A cross-certificate has a root's name and key but another certificate signs it. A distrusted self-issued root is matched by subject and public key, so a re-issued copy also goes. A distrusted cross-certificate is matched as itself only, so the self-signed root sharing its key stays (`roots.rs:138-149`, test at `roots.rs:562-574`). Linux has no list, so a Mozilla root removed from `/etc/ssl` is still trusted through the bundle (`roots.rs:15-18`).

The Windows export has caps: 1024 certificates, 16 kibibytes (KiB) per certificate, and 1536 kibibytes of Distinguished Encoding Rules (DER) bytes per list (`roots.rs:172-196`).

`tls_config` turns a root list into a ureq TLS configuration with the ring crypto provider.

```rust
use std::sync::Arc;
use rustls_pki_types::CertificateDer;
use ureq::tls::{Certificate, RootCerts, TlsConfig};

pub fn tls_config(roots: &[CertificateDer<'static>]) -> TlsConfig {
    TlsConfig::builder()
        .root_certs(RootCerts::Specific(Arc::new(
            roots.iter().map(|c| Certificate::from_der(c.as_ref()).to_owned()).collect::<Vec<_>>(),
        )))
        .unversioned_rustls_crypto_provider(Arc::new(rustls::crypto::ring::default_provider()))
        .build()
}
```
Adapted from `crates/kiri-image/src/connect.rs:56-66`, with its imports added. In ureq 3.5.0, `Certificate::from_der` returns `Certificate`, not a `Result`.

A separate `unverified_tls_config` disables the certificate check, only for an insecure host (`connect.rs:68-76`). `connect.rs` races the resolved addresses with Happy Eyeballs, so an IPv6 address with no route cannot stall a pull (`connect.rs:24-160`).

## The store

The store keeps the blobs and the index in one folder.

```text
blobs/sha256/<hex>     compressed layers and configs, exactly as the registry served them
images.json            the image index
images.lock            held while the index is read, changed and rewritten
tmp/                   in-flight downloads, renamed into blobs/ once verified
```
Source: `crates/kiri-image/src/store.rs:5-10`.

All blob kinds share `blobs/sha256/<hex>`: layers, configs, raw manifests and raw indexes. No type tag is on disk; only the `Image` record tells them apart. A reader uses `config_digest`, `digest`, `index_digest` and `layers[].digest` for config, manifest, index and layers. A blob no record names cannot be classified. The comment's "compressed" describes layers; a config is JSON, stored as served. Raw manifests and indexes are kept for the build mirror (`registry.rs:1333-1352`, `store.rs:125-135`).

`Store::open` makes `blobs/sha256` and `tmp` when they are missing (`store.rs:299-310`). `digest_hex` accepts only a `sha256:` digest followed by 64 hexadecimal characters, so a digest can never name a path outside the store (`store.rs:263-270`). `blob_path` joins that hex under `blobs/sha256` (`store.rs:329-331`).

### The image record

`images.json` is a pretty-printed JSON array of `Image` objects. The structs below give `Image` and `Layer`; `RunConfig` holds five defaulted fields, listed in the table.

```rust
pub struct Image {
    pub name: String,
    pub digest: String,
    #[serde(default)]
    pub index_digest: Option<String>,
    pub config_digest: String,
    pub layers: Vec<Layer>,
    pub size: u64,
    pub platform: String,
    #[serde(default)]
    pub created: String,
    pub pulled_at: u64,
    pub config: RunConfig,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub mirror: Option<String>,
}

pub struct Layer {
    pub digest: String,
    pub size: u64,
    pub media_type: String,
}
```
Source: `crates/kiri-image/src/store.rs:33-81`.

| Field | Type | JSON rule |
| --- | --- | --- |
| `name` | `String` | required; the short reference the image is recorded as |
| `digest` | `String` | required; digest of the platform manifest |
| `index_digest` | `Option<String>` | written as `null` when absent; the index it came from |
| `config_digest` | `String` | required; the config blob |
| `layers` | `Vec<Layer>` | required; each has `digest`, `size`, `media_type` |
| `size` | `u64` | required; sum of compressed layer sizes |
| `platform` | `String` | required; for example `linux/arm64` |
| `created` | `String` | empty string when absent; the config's build time |
| `pulled_at` | `u64` | required; Unix seconds |
| `config` | `RunConfig` | required; `env`, `entrypoint`, `cmd`, `working_dir`, `user`, each defaulted |
| `mirror` | `Option<String>` | omitted from the JSON when absent |

The index is replaced whole, never edited in place. `write_index` serializes the list and calls `jsonfile::replace`, which writes a temporary file and renames it over `images.json` (`store.rs:617-622`, `jsonfile.rs:53-74`). A reader sees the old index or the new one, never a mix.

```rust
fn write_index(&self, images: &[Image]) -> io::Result<()> {
    let bytes = serde_json::to_vec_pretty(images).map_err(io::Error::other)?;
    crate::jsonfile::replace(&self.root.join("images.json"), &bytes, crate::jsonfile::Durable::Now)
}
```
Source: `crates/kiri-image/src/store.rs:617-622`.

Two locks protect the index. A process-wide `Mutex` serializes the threads of one process. A file lock on `images.lock` serializes processes, because the CLI opens the same store (`store.rs:143-154`, `400-419`). A third lock, `BLOB_LOCK`, does not protect the index. It serializes a blob's rename into place with a removal's check and delete (`store.rs:149-154`).

A filesystem that reports `Unsupported` for file locks keeps only the process-wide lock (`store.rs:409-414`). The atomic rename still means no reader sees a half-written `images.json`. But two processes can read, change and rewrite the index without mutual exclusion, so one update can be lost. The process lock protects the threads of one process only.

### Damage recovery

A damaged index does not break callers. `read_index` returns `Index::Corrupt` when the bytes do not parse (`store.rs:389-398`). `recover` moves the file aside as `images.json.corrupt-<seconds>-<n>`, writes back the complete leading records that `salvage` can read, and logs at error level (`store.rs:429-465`, `jsonfile.rs:202-219`). Blobs are untouched, so a recovered image can be pulled again from cached layers.

A config is read whole for parsing, so it has a limit. `MAX_CONFIG` is 16 MiB.

```rust
/// The most an image config may be: real ones are a few KB.
pub const MAX_CONFIG: u64 = 16 << 20;

pub fn read_config(&self, digest: &str) -> std::io::Result<Vec<u8>> {
    let _pin = self.pin(digest);
    let path = self.blob_path(digest)?;
    let len = std::fs::metadata(&path)?.len();
    if len > MAX_CONFIG {
        return Err(std::io::Error::new(std::io::ErrorKind::InvalidData, format!("image config {digest} is {len} bytes; the limit is {MAX_CONFIG}")));
    }
    std::fs::read(path)
}
```
Source: `crates/kiri-image/src/store.rs:25-26`, `319-327`.

### Pins

The store holds blobs for active readers. `PINNED` is a process-global `Mutex<BTreeMap<PathBuf, usize>>`, and every `Store` in the process shares it (`store.rs:156-184`). `Pin` increments a path's count when it is made, and decrements it when it is dropped. The counts are memory only and do not survive a restart. `BLOB_LOCK` is the process mutex that makes a pin and a delete atomic within the process. No pin crosses a process boundary, so a second process can delete a blob this process holds. The shared file lock protects only the index.

`remove_image` deletes a blob only when no remaining image names it and no pin holds it (`store.rs:572-615`). Removing an image frees every blob no other image shares.

```mermaid
flowchart TD
    A[Blob download] --> B[Write to tmp file]
    B --> C{Hash equals digest}
    C -->|no| D[Delete tmp and fail]
    C -->|yes| E[Sync file]
    E --> F[Take blob lock]
    F --> G[Pin destination]
    G --> H{Destination complete with same size}
    H -->|yes| I[Drop tmp]
    H -->|no| J[Rename tmp into blobs sha256]
```

## Archive, storage, cancel and small helpers

`archive.rs` handles both archive families. The Docker family has `manifest.json` with `Config`, `RepoTags` and `Layers`. The OCI family has `index.json` and `oci-layout`, and its blobs live under `blobs/sha256/`.

A load walks a nested OCI index down to image manifests. Each call to `oci_candidates` is one step and walks one descriptor. `steps` starts at 0. A step count of 1024 or more stops with `OCI index has too many entries`. Each descent from an index to a nested index adds one to `depth`. A depth over 8 stops with `OCI index is nested too deeply`. A cycle re-enters with a larger depth and stops at that bound, and the step cap also bounds a wide graph (`archive.rs:20-24`, `286-319`).

Provenance attestation records, which name an `unknown` platform or an artifact type, are skipped (`archive.rs:203-209`). `media_type_of` reads up to four bytes in order: gzip, then zstd, then uncompressed tar (`archive.rs:446-455`).

```rust
use std::io::{self, Read};

fn media_type_of(path: &std::path::Path) -> io::Result<&'static str> {
    let mut magic = [0u8; 4];
    let n = std::fs::File::open(path)?.read(&mut magic)?;
    Ok(match &magic[..n] {
        [0x1f, 0x8b, ..] => "application/vnd.oci.image.layer.v1.tar+gzip",
        [0x28, 0xb5, 0x2f, 0xfd] => "application/vnd.oci.image.layer.v1.tar+zstd",
        _ => "application/vnd.oci.image.layer.v1.tar",
    })
}
```
Adapted from `crates/kiri-image/src/archive.rs:446-455`, with its import added.

| Module | Role |
| --- | --- |
| `storage.rs` | Keeps the chosen data folder in `~/.kiri/storage.json`. The folder counts only while it holds the `.kiri-storage` marker. Without the marker, as when a drive is unplugged, `resolve` returns `Unavailable` instead of making an empty store (`storage.rs:1-10`, `112-118`). The write uses the same atomic replace as the index (`storage.rs:77-83`). |
| `cancel.rs` | Holds an atomic flag and weak references to the pull's connections. `cancel` sets the flag and shuts them down, so a waiting read ends at once (`cancel.rs:34-63`). A cancelled pull ends with `Error::Cancelled` before it records anything; finished blobs stay (`cancel.rs:1-7`). |
| `b64.rs` | Writes the standard base64 alphabet with padding. Reads the standard or Uniform Resource Locator (URL) safe alphabet, padded or not, because the CLI sends `X-Registry-Auth` URL-safe (`b64.rs:1-51`). |
| `jsonfile.rs` | Crash-safe list files: a temporary file, an optional sync, a rename, then a folder sync. Keeps damaged files as `<name>.corrupt-*` and salvages their complete leading records (`jsonfile.rs:1-11`, `53-160`). |

Disk usage for `docker system df`, and reclaim of the guest's unpacked layers, live in the daemon and not in this crate (`crates/kiri/src/daemon/ops.rs:29`).

## Multi-platform images

`resolve` reads the index, matches `os` and `architecture`, and fetches that manifest. The image record keeps both digests: `digest` for the platform manifest and `index_digest` for the index it came from (`registry.rs:1149-1179`, `store.rs:55-81`). `Image::matches` accepts a pull by either digest, so a later `kindest/node@<index digest>` finds the image (`store.rs:117-123`).

`--platform` sets the `Platform` the client wants. Without it, the daemon uses `Platform::host_linux()`, which is Linux on the host's architecture. On Apple silicon that is `linux/arm64`. If the repository has no arm64 image, the daemon checks whether an amd64 image exists and whether this machine can run amd64 programs. On macOS it calls `kiri_vmm::rosetta_installed()`. On a Linux host, including the Windows engine in WSL, it reads `/proc/sys/fs/binfmt_misc` for an enabled rule whose magic is an x86-64 Executable and Linkable Format (ELF) header (`crates/kiri/src/daemon/api.rs:1506-1513`, `2667-2683`).

Rosetta is Apple's translator for amd64 code on Apple silicon. The guest registers it with `binfmt_misc`, a Linux kernel feature that passes a file to a registered interpreter by its magic bytes. `kiri-init` mounts the Mac's `rosetta` share read-only at `/run/rosetta`, mounts `binfmt_misc` at `/proc/sys/fs/binfmt_misc`, and writes one rule for x86-64 ELF files that runs `/run/rosetta/rosetta` (`crates/kiri-init/src/linux/mod.rs:727-748`). The share itself is described in [VM boot](07-vm-boot.md).

A third architecture has no fallback: without an arm64 or a runnable amd64 image, the pull ends with `NoPlatform`. The daemon tries amd64 only when it is available and `amd64_runs` is true.

A mirror stands in for Docker Hub, so a mirror image for another platform is not Hub's answer. The client fetches the config and checks its `os` and `architecture` before any layer download. A mismatch hands the pull to the next target (`registry.rs:1227-1238`).

**Aha:** The store keeps every layer exactly as the registry served it, still compressed, and the host never unpacks it. That is the reason `blobs/sha256/<hex>` holds "compressed layers and configs, exactly as the registry served them" (`store.rs:6`). The host may be macOS, and macOS cannot unpack a Linux root file system with its file owners, device nodes and whiteout deletion markers. The guest is Linux, and it unpacks each layer once, at container start. So the host does no unpacking, and the guest does it once. The cost is a contract with the guest: the guest must decode both gzip and zstd. `kiri-init` meets it with `flate2::read::MultiGzDecoder` and `ruzstd`, and it caps expansion at 256 times the compressed size, clamped between 1 gibibyte (GiB) and 64 gibibytes, so a small digest-valid blob cannot fill the disk (`crates/kiri-init/src/linux/layers.rs:183-220`). A layer the host cannot decode is a start failure in the guest, not a pull failure.

## Source map

| Area | Source |
| --- | --- |
| Crate surface and re-exports | `crates/kiri-image/src/lib.rs` |
| Reference grammar, parsing, `via`, `short` | `crates/kiri-image/src/reference.rs` |
| Client, caches, credentials, tokens, pull, push, search, tags | `crates/kiri-image/src/registry.rs` |
| Blob store, image index and schema, locks, recovery, pins | `crates/kiri-image/src/store.rs` |
| Tag list paging and version order | `crates/kiri-image/src/tags.rs` |
| Mirrors | `crates/kiri-image/src/mirror.rs` |
| Insecure hosts and networks, `Reach`, `usable_mirrors` | `crates/kiri-image/src/config.rs` |
| System and bundled roots, distrust, `tls_config` | `crates/kiri-image/src/roots.rs`, `crates/kiri-image/src/connect.rs` |
| Archive save and load, media types, index limits | `crates/kiri-image/src/archive.rs` |
| Data folder choice and marker | `crates/kiri-image/src/storage.rs` |
| Cancellation | `crates/kiri-image/src/cancel.rs` |
| Base64 and crash-safe JSON files | `crates/kiri-image/src/b64.rs`, `crates/kiri-image/src/jsonfile.rs` |
| Root and TLS tests | `crates/kiri-image/tests/host_roots.rs`, `localhost_tls.rs`, `ssl_cert_file.rs`, `webpki_mode.rs` |

## What to read next

- [Architecture](01-architecture.md) places `kiri-image` among the crates.
- [VM boot](07-vm-boot.md) explains the Rosetta share and how the guest starts.
- [Guest PID 1](08-guest-pid1.md) covers the guest that unpacks the layers.
- [Container start](09-container-start.md) shows how a recorded image becomes a running container.
- [Docker Engine API](04-docker-engine-api.md) maps pull, push, save, load, search and history to endpoints.
- [Builds and BuildKit](13-builds-and-buildkit.md) uses the raw manifest blobs and the mirrors.
- [Storage and binds](12-storage-and-binds.md) covers the data folder and reclaim in more detail.
- [Security model](18-security-model.md) covers credentials, redirects and insecure hosts.
- [Overview](00-overview.md) and [README](README.md) give the whole set.
