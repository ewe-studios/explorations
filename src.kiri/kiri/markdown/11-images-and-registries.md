---
title: Images and Registries
---

# Images and Registries

Kiri is a container runtime. It serves the Docker Engine Application Programming Interface (API), so Docker clients and the `docker` Command Line Interface (CLI) can use it. A daemon runs in the background and does the work.

Kiri runs Linux containers inside a Linux virtual machine. The machine that runs Kiri is the host. The virtual machine is the guest. The host may be macOS, Windows or Linux.

A blob is one file in a store, named by the Secure Hash Algorithm 256 (SHA-256) of its bytes. A layer is one compressed file system change, and an image is a stack of layers. A registry is a server that serves images. A repository is a named collection of images in a registry. A tag or a digest names one image in a repository. A digest is the SHA-256 hash of a manifest, written as `sha256:` and the hex digits. A manifest lists one image's config and layers. An index lists one manifest for each platform.

`kiri-image` is the only crate in Kiri that talks to registries. It turns a written image reference into verified blobs in one Content Addressable Storage (CAS) on the host, and it records each image in an index beside those blobs. The crate never unpacks the compressed blobs. The guest unpacks them later, at container start. This division is the thesis of the crate, and it decides almost every design choice in this document.

The crate's re-exports expose the reference parser, the registry client, the blob store, the archive reader and writer, the mirror and insecure-registry settings, the root-certificate loader and the cancellation token. `Layer` describes one layer, `RunConfig` holds what a container needs to start, and `Insecure` is one `insecure-registries` entry. `set_proxy_source` installs a proxy lookup that every client follows. The daemon and the CLI both open the same store folder. The store is safe for both because its index is replaced whole, under a lock.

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

The error type is a one-field tuple struct. Its `Display` writes `invalid image reference: {text}`. The parser returns `Result<Reference, ParseError>` and never panics on bad input.

### The parse rules

The parser works in four steps. Each step has one job.

1. Reject an empty input and any input with whitespace (`reference.rs:33-35`).
2. If the input has `@`, split there. The part after `@` must be a valid `sha256:` digest. The part before `@` may still carry a trailing `:tag`. A colon after the last slash marks that tag, and the parser validates it and removes it. The digest becomes the reference (`reference.rs:41-56`).
3. If the input has no `@`, split the tag. A colon after the last slash is a tag. A colon before the last slash is a port (`reference.rs:58-66`).
4. Decide if the first path segment is a registry host. It is a host when it contains a dot, contains a colon, or equals `localhost` (`reference.rs:72-83`).

```rust
// `name:tag@digest` names the digest; the tag is only a label, as
// in Docker, but it must still be a valid one.
let name = match name.rfind(':') {
    Some(i) if !name[i..].contains('/') => {
        if !valid_tag(&name[i + 1..]) {
            return Err(bad());
        }
        &name[..i]
    }
    _ => name,
};
```
Source: `crates/kiri-image/src/reference.rs:45-55`.

The tag-or-port rule is the key ambiguity, because `localhost:5000/app` and `alpine:3.20` look alike.

```rust
// A colon after the last slash is a tag; one before it is a port.
let (name, tag) = match input.rfind(':') {
    Some(i) if !input[i..].contains('/') => (&input[..i], &input[i + 1..]),
    _ => (input, "latest"),
};
```
Source: `crates/kiri-image/src/reference.rs:58-62`.

The registry rule then reads the first segment.

```rust
let (registry, repository) = match name.split_once('/') {
    Some((first, rest)) if first.contains('.') || first.contains(':') || first == "localhost" => {
        (first.to_owned(), rest.to_owned())
    }
    _ => (DOCKER_HUB.to_owned(), name.to_owned()),
};
```
Source: `crates/kiri-image/src/reference.rs:73-78`.

Docker Hub shorthand fills in `docker.io` and, for a name with no slash, the `library/` prefix (`reference.rs:79-83`). A digest wins over a tag. `name:tag@digest` keeps the digest and drops the tag after checking the tag is valid (`reference.rs:45-56`).

The following table uses the test cases as evidence.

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

The parser also enforces a security rule. The comment at `reference.rs:84-88` says a reference is written into `buildkitd.toml`, log lines and other programs' arguments. The parser therefore accepts only a real `host[:port]`, clean repository segments and a valid tag. A quote or a backslash could close a string where the reference is written. The test list at `reference.rs:207-242` rejects `evil".com/x:1`, `evil\\com/x:1`, `docker.io/a/../b:1`, `-bad/app:1` and `host:99999/app:1`.

`Reference::api_host` returns `registry-1.docker.io` for Docker Hub and the written registry otherwise (`reference.rs:102-104`). `Reference::via` builds the same image on another host, for a mirror. It keeps the tag or digest (`reference.rs:120-126`). `Reference::short` gives the short form `docker images` shows (`reference.rs:130-138`).

## The registry client

`Client` is cheap to make. The connection pool, the tokens and the authentication challenges are shared by the whole process, so the next pull skips the handshakes this one made (`registry.rs:369-386`).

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

`Client::new` asks the source for the current snapshot. If no source is installed, as in the CLI's own pulls and in tests, it uses the default: every registry over verified Hypertext Transfer Protocol Secure (HTTPS), and Docker Hub direct (`registry.rs:836-840`). `Client::with_config` replaces the snapshot for one client (`registry.rs:842-846`). A `ProxySource` follows the same pattern: a function pointer that returns the proxy choice (`registry.rs:394-403`).

### Credentials from `docker login`

Credentials arrive as an `X-Registry-Auth` header or a `POST /auth` body. Both carry a base64url JavaScript Object Notation (JSON) object. `Credentials` reads that object the way Docker reads an `AuthConfig`.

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

The reader is deliberately loose in the ways Docker is loose. Keys match in any case. A JSON null leaves a field as it was, because `docker-java` sends every field and sets the unused ones to null (`registry.rs:178-185`, test at `registry.rs:2050-2099`). Unknown fields are skipped at any depth.

`LooseCredentials(pub Credentials)` is the reader for one entry of `X-Registry-Config` (`registry.rs:190-197`). It is looser still. An entry that is not an object reads as empty. A field of the wrong type is skipped, and the rest of the entry stays. The test at `registry.rs:2137-2146` proves this.

`Credentials::from_header` decodes the header, then fills a missing username from the `auth` field if that field holds `base64(user:password)` (`registry.rs:351-362`). It returns `None` when no usable sign-in is present, so an empty header means an anonymous pull. `basic()` writes the `Basic` header value (`registry.rs:364-366`).

### Tokens

`Client::authed` makes a request and answers a 401 challenge once. On the first attempt it sends a cached token, or the `registry_token` as a bearer header, if either exists. On a 401 that came from the registry's own origin, it reads `WWW-Authenticate`, drains the response, gets an answer and retries (`registry.rs:1551-1589`).

The token request uses the `realm` and `service` from the challenge. The `service` names the token audience, which is the registry the token is for. The scope is the challenge's scope, or `repository:<repo>:<actions>` as a default (`registry.rs:1593-1606`). With an identity token, the client sends a form `POST` with `grant_type=refresh_token` and `client_id=kiri`. Without one, it sends a GET with `scope`, `service` and `account`, plus the Basic header when credentials exist (`registry.rs:1610-1657`).

```rust
let ttl = Duration::from_secs(t.expires_in.filter(|&s| s > 0).unwrap_or(60));
Ok((t.token.or(t.access_token).ok_or_else(|| Error::Http("token response had no token".into()))?, ttl))
```
Source: `crates/kiri-image/src/registry.rs:1655-1656`.

A token is used for a little less than its stated life, and never more than one hour. `token_lifetime` returns `ttl - ttl / 10`, capped by `MAX_TOKEN_TTL` at 3600 seconds (`registry.rs:672-682`). This avoids sending a token just as it expires. The default `expires_in` is 60 seconds, as the Open Container Initiative (OCI) Distribution Specification says. Docker Hub gives 300 seconds.

`Platform` names the target system. It parses `linux/amd64`, `linux/arm64/v8` and the bare `amd64`. It maps `x86_64` and `x86-64` to `amd64`, and `aarch64` to `arm64` (`registry.rs:77-99`). `Platform::host_linux` gives Linux on this machine's processor architecture (`registry.rs:101-109`).

`Progress` reports a pull. Its variants are `Resolved`, `Layer`, `Downloading`, `LayerDone`, `MirrorFallback` and `FromMirror` (`registry.rs:146-161`). `PushProgress` reports a push. Its variants are `Exists`, `Uploading` and `Pushed` (`registry.rs:118-123`). The daemon turns these into Docker Engine API progress lines.

## The pull flow

A pull has two halves. `resolve` reads the manifest and picks one platform. `download_layers` fetches the config and the layers, verifies them and records the image (`registry.rs:1136-1358`).

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Store
    participant R as Registry
    participant T as Token service
    C->>R: GET manifest for the reference
    R-->>C: 401 and WWW-Authenticate
    C->>T: GET realm with scope and service
    T-->>C: token and expires_in
    C->>R: GET manifest with Bearer token
    R-->>C: index with one manifest per platform
    C->>C: choose the wanted platform
    C->>R: GET the platform manifest
    R-->>C: manifest with config and layers
    C->>R: GET config blob
    C->>R: GET layer blobs four at a time
    R-->>C: compressed blob bytes
    C->>S: write tmp file and verify digest
    C->>S: rename into blobs sha256
    C->>S: put_image updates images.json
```

`put_image` is the store call that writes one image record into `images.json`. The diagram shows the index path. When the manifest is a single manifest with `config` and `layers`, the client skips the platform choice and uses it directly (`registry.rs:1172-1177`). Every manifest the client accepts is checked against its digest before use (`registry.rs:1144-1146`).

The resolve step fetches the manifest with the `ACCEPT` header. That header offers the OCI index, the Docker manifest list, the OCI manifest and the Docker manifest (`registry.rs:19-22`). When the body has `manifests`, it is a list. The client finds the entry whose `os` and `architecture` match the wanted `Platform` (`registry.rs:1150-1165`). If no entry matches, it returns `Error::NoPlatform` with the platforms that are available (`registry.rs:1156-1164`). When the body has `config` and `layers`, it is a single manifest, and the client uses it directly (`registry.rs:1172-1177`).

A pull by digest must get exactly that content. The client checks the SHA-256 hash of the bytes against the reference, for the index and for the platform manifest (`registry.rs:1144-1146`, `1167-1169`). Without this check, a registry could answer a pinned digest with any index.

The download half fetches the config and the layers from the registry that resolved the image. It uses a fixed number of workers on a shared queue. The queue is sorted by size, and each worker takes from the end with `pop`, so the largest layer starts first. The pull takes as long as its slowest stream, and the big layer must not start last (`registry.rs:1204-1210`, `1271`).

```rust
/// Layers downloaded at once. Registries and CDNs serve a few streams well;
/// more mostly adds contention.
const PARALLEL_LAYERS: usize = 4;
```
Source: `crates/kiri-image/src/registry.rs:24-26`.

```rust
let mut queue = layers.iter().collect::<Vec<_>>();
queue.sort_by_key(|l| l.size);
let queue = Mutex::new(queue);
...
for _ in 0..PARALLEL_LAYERS.min(layers.len()) {
    s.spawn(|| {
        let _on = cancel.enter();
        loop {
            let Some(layer) = queue.lock().unwrap_or_else(|e| e.into_inner()).pop() else { return };
            ...
        }
    });
}
```
Source: `crates/kiri-image/src/registry.rs:1208-1300`.

A layer already in the store is skipped and held by a `Pin`. A `Pin` is a count that stops a blob from being deleted. The pin holds the blob until `put_image` records the image, so a concurrent tag replacement or removal of another image that shares the blob cannot delete it mid-pull (`registry.rs:1212-1215`, `1242-1249`). The store section explains the pin and the blob lock.

`download_with` writes into a `BlobWriter`. The writer hashes every byte with SHA-256 as it goes. On `finish_pinned` it compares the hash with the expected digest. On a match it syncs the file, takes the blob lock, pins the destination and renames the temporary file into `blobs/sha256/<hex>`. If the destination is already there with the same size, it keeps it and drops the temporary file (`store.rs:661-679`). On a mismatch it deletes the temporary file and returns an error (`store.rs:661-679`). A dropped writer also removes its temporary file (`store.rs:682-688`).

A dropped connection is resumed with a `Range` request, from the byte already received. A server that ignores the range sends the whole blob again, and the writer starts over (`registry.rs:1411-1415`). The client gives up after `BLOB_TRIES` tries with no progress. `BLOB_TRIES` is 5, and the back-off doubles from 500 milliseconds (`registry.rs:699`, `1441-1447`).

The client also keeps the registry's exact manifest and index bytes in the blob store. This lets Kiri's build mirror, the local registry that serves BuildKit, answer a digest-pinned `FROM` line with matching digests (`registry.rs:1333-1350`).

## Push, tag, save, load, search and history

Each operation changes the local store in a different way, and each has its own request sequence when it uses a registry.

**Push.** `Client::push` holds every blob of the image first, so a removal cannot take one mid-push (`registry.rs:1786-1788`). For each layer and the config, it sends a HEAD with `pull,push` access. A 200 means the registry has the blob, and the client reports `PushProgress::Exists`. Otherwise it starts an upload with `POST /v2/<repo>/blobs/uploads/`, reads the `Location`, and sends the blob with one PUT that appends `digest=<digest>` (`registry.rs:1792-1839`). Last, it builds an OCI manifest and PUTs it to `/v2/<repo>/manifests/<tag>` (`registry.rs:1840-1856`). The registry credentials go to the upload address only when it is the registry's own origin (`registry.rs:1820-1836`). On success the daemon calls `Store::set_pushed`, which records the manifest digest as the image's `RepoDigests` value for every tag of the image in that repository (`store.rs:524-537`).

**Tag.** A tag is local only. `Image::tagged` returns a copy under the new name (`store.rs:106-113`). If the new name is in another repository, the copy loses its registry digests, because those belong to the old repository. `Store::put_image` replaces any image with the same name and deletes the blobs only the replaced image used (`store.rs:513-522`).

**Save.** `archive::save` holds every blob, then writes a tar with a classic Docker layout. Each blob goes to `blobs/sha256/<hex>`. One `manifest.json` names, for each image, its `Config`, its `RepoTags` and its `Layers` (`archive.rs:391-438`). Images that share a config become one entry with several tags.

```rust
manifest.push(json!({
    "Config": blob(&image.config_digest),
    "RepoTags": tags.iter().map(|t| tagged(t)).collect::<Vec<_>>(),
    "Layers": image.layers.iter().map(|l| blob(&l.digest)).collect::<Vec<_>>(),
}));
```
Source: `crates/kiri-image/src/archive.rs:424-428`.

**Load.** `archive::load` streams each file straight into the store (`archive.rs:27-123`). A Docker archive has `manifest.json`. An OCI layout has `index.json` plus `oci-layout`. A hybrid with both uses `manifest.json`, so existing loads stay intact (`archive.rs:104-112`). A content-addressed entry that is already on disk is hashed in memory and kept, with no rewrite of the disk file (`archive.rs:69-89`). The archive path to digest map then drives the image records. Files that no loaded image uses are removed after the images are recorded (`archive.rs:114-122`).

**Search.** `Client::search` calls Docker Hub's search endpoint `https://index.docker.io/v1/search` with `q` and `n`, and returns the `results` array (`registry.rs:1659-1668`). It forces HTTPS and allows at most 5 redirects.

**History.** `docker history` makes no registry request. The daemon reads the image config blob, which `kiri-image` already stored, and walks its `history` array newest first. The daemon walks the layers in order. An entry with `empty_layer: true` takes size 0 and does not advance the layer index. Every other entry takes the next layer's size (`crates/kiri/src/daemon/ops.rs:651-679`). Separately, the client has `hub_tags` and `tags` for tag lists. `hub_tags` uses Docker Hub's API with `last_updated` ordering. `tags` reads `/v2/<repo>/tags/list`, follows `Link` pages and sorts names by `version_order`, which compares runs of digits by value, so `1.10` comes after `1.9` (`registry.rs:1673-1709`, `tags.rs:13-48`).

## Authentication in detail

A registry answers an anonymous request with 401 and a `WWW-Authenticate` header. The header is either `Basic ...` or `Bearer realm="...",service="...",scope="..."`. The parser splits it into key and value pairs and handles quoted values (`registry.rs:1895-1921`).

For `Basic`, the client uses the stored username and password, or fails with a message that names `docker login` (`registry.rs:1593-1601`). For `Bearer`, it gets a token as described above and builds `Bearer <token>` (`registry.rs:1602-1606`).

Three safety rules limit where credentials go.

1. A 401 from another origin is not answered. Only a challenge from the registry's own origin, or the same host moved up from Hypertext Transfer Protocol (HTTP) to HTTPS, gets the registry's credentials (`registry.rs:531-537`, `1566-1571`).
2. A token realm written as plain HTTP is asked only when the challenge itself arrived over plain HTTP, and only on the registry's own host and port (`registry.rs:899-927`). An HTTPS request never gets a plain HTTP realm.
3. Redirects are followed by hand, and the `Authorization` header is dropped once a hop leaves the origin (`registry.rs:1503-1546`).

The bearer tokens are cached by registry, repository, actions and a fingerprint of the credentials. The fingerprint is a SHA-256 of the username, password and tokens, so one user's token is never sent for another user or for an anonymous pull (`registry.rs:929-944`).

Docker Hub's challenge is known in advance. The client caches it in `DOCKER_HUB_CHALLENGE`, and `warm_up` fetches the token while two connections to the registry open (`registry.rs:631-634`, `966-1001`). This saves one round trip on the first pull.

## Mirrors and insecure registries

`mirror.rs` parses pull-through mirrors of Docker Hub. A pull-through mirror answers for Docker Hub, so a pull can come from it instead of from Docker Hub. `config.rs` parses `insecure-registries`. The two files share one rule: a registry keeps verified HTTPS unless a person wrote a setting that says otherwise.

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

The order is fixed.

1. For a Docker Hub image, the client tries each usable mirror in the order they are configured. Only HTTPS mirrors are usable by default. An HTTP mirror is usable only when its host may go without a verified certificate, which means the host is on this machine or in `insecure-registries`. So an `http://` mirror must also be listed there (`config.rs:256-263`).
2. A mirror is asked with no credentials, over the scheme it was written with (`registry.rs:1016-1031`).
3. A mirror that fails at any point hands the pull to the next mirror. The failure is reported as `Progress::MirrorFallback`, and the reason is made printable (`registry.rs:1106-1127`).
4. Docker Hub itself is last, with credentials (`registry.rs:1041-1054`).

A signed-in pull asks the mirrors only for official images under `library/`. Any other repository may be private, and its name must not reach a third party (`registry.rs:1041-1051`).

### The scheme rules

An insecure host is reached in one order. The client asks HTTPS first with the certificate unchecked. If HTTPS does not answer, it asks plain HTTP. The answer is remembered for `SCHEME_TTL`, 300 seconds. A host that answers neither is remembered for `SCHEME_FAILED_TTL`, 30 seconds (`registry.rs:739-834`). Docker Hub is always over verified HTTPS. The function `is_hub` covers `docker.io`, `index.docker.io`, `registry-1.docker.io`, `registry.hub.docker.com` and `auth.docker.io`, in any case and with a trailing dot (`config.rs:152-157`). No setting and no address changes that.

An `insecure-registries` entry is either a host or a network. A host matches as written, so `registry.lan:5000` does not cover `registry.lan:5001` (`config.rs:27-34`, `210-223`). A network covers a registry named by an address inside it, but a name is never looked up for a network, because the address can change between the check and the connection (`config.rs:203-209`). A network must be narrow. A private range at any width is allowed. A small range anywhere is allowed: a /16 or longer for IPv4, a /48 or longer for IPv6 (`config.rs:90-118`). A network wide enough to take in the Internet is refused (`config.rs:43-65`).

The following table lists the decisions.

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

A mirror failure falls through. The next figure shows the whole decision.

```mermaid
flowchart TD
    A[Reference parsed] --> B{Registry is Docker Hub}
    B -->|yes| C{Mirror left to try}
    C -->|yes| D[Ask mirror with no credentials]
    D --> E{Mirror resolved and downloaded}
    E -->|yes| F[Record image with mirror name]
    E -->|no| G[Report mirror fallback]
    G --> C
    C -->|no| H[Docker Hub itself with credentials]
    B -->|no| I{Host is loopback or listed insecure}
    I -->|yes| J[HTTPS without certificate check]
    J --> K{Answered}
    K -->|yes| L[Done]
    K -->|no| M[Plain HTTP]
    M --> L
    I -->|no| N[Verified HTTPS]
```

One more rule applies when a registry sends a request to another host. The registry that caused the request is the owner. Between two hosts, unchecked Transport Layer Security (TLS) or plain HTTP is allowed only when the owner is insecure and the target is the same host, a listed host, or also on this machine (`registry.rs:877-897`). A network entry alone does not make a target safe.

## Root certificates

`roots.rs` builds the set of roots every verified connection trusts. The set has two parts. The first is the system store: the macOS keychain trust settings, the Windows store, or `/etc/ssl` on Linux. The second is the Mozilla set that Kiri bundles (`roots.rs:1-31`, `74-77`). A company root that the system trusts then works for pulls and logins. A Linux host without a `ca-certificates` package still reaches Docker Hub.

`merge` combines the two under a mode (`roots.rs:61-72`). `Mode::Merged` is the default. `Mode::BundledOnly` is selected by `KIRI_TLS_ROOTS=webpki`, and it reads nothing from the system (`roots.rs:41-57`).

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

The system roots are read once, on first use, because reading the macOS keychain asks Security.framework about each certificate (`roots.rs:255-267`). `SSL_CERT_FILE` and `SSL_CERT_DIR` replace the platform store on every platform, as curl and OpenSSL do (`roots.rs:434-451`).

### The "Never Trust" case

A root that an administrator distrusted must stay out, even though the bundled set contains it. macOS reports this as "Never Trust" in the user or admin trust settings. Windows reports it in the Disallowed store, or as a root whose Server Authentication Extended Key Usage (EKU) is disabled. `without` removes such roots from the merged list (`roots.rs:151-161`).

The match is careful. A root can sign its own certificate, and that certificate is self-issued or self-signed. A cross-certificate has the same name and key as a root, but another certificate signs it. A distrusted self-issued root is matched by subject and public key, so a re-issued copy with new dates or a different encoding is also removed. A distrusted cross-certificate is matched as itself only, so the self-signed root it shares a key with stays (`roots.rs:138-149`, test at `roots.rs:562-574`). Linux has no distrusted list to read, so a Mozilla root removed from `/etc/ssl` is still trusted through the bundled set (`roots.rs:15-18`).

On Windows the engine runs in the Windows Subsystem for Linux (WSL), away from the Windows store. A small helper, `kiri-win`, exports the Windows roots the bundled set lacks and the distrusted list. The daemon adds them with `set_host` (`roots.rs:23-30`, `166-335`). The export has caps: 1024 certificates, 16 kibibytes (KiB) per certificate, and 1536 kibibytes of Distinguished Encoding Rules (DER) bytes per list (`roots.rs:172-196`).

`tls_config` turns a root list into a ureq TLS configuration with the ring crypto provider.

```rust
pub fn tls_config(roots: &[rustls_pki_types::CertificateDer<'static>]) -> ureq::tls::TlsConfig {
    ureq::tls::TlsConfig::builder()
        .root_certs(ureq::tls::RootCerts::Specific(Arc::new(
            roots.iter().map(|c| ureq::tls::Certificate::from_der(c.as_ref()).to_owned()).collect::<Vec<_>>(),
        )))
        .unversioned_rustls_crypto_provider(Arc::new(rustls::crypto::ring::default_provider()))
        .build()
}
```
Source: `crates/kiri-image/src/connect.rs:56-66`.

A separate `unverified_tls_config` disables the certificate check, and it is built only for an insecure host (`connect.rs:68-76`). `connect.rs` also races the resolved addresses with Happy Eyeballs, as browsers do. A new attempt starts every 250 milliseconds, or as soon as one fails, and the first to connect wins (`connect.rs:24-160`). This stops an IPv6 address with no working route from stalling a pull.

## The store

The store keeps the blobs and the image index in one folder. The layout is documented in the module comment.

```text
blobs/sha256/<hex>     compressed layers and configs, exactly as the registry served them
images.json            the image index
images.lock            held while the index is read, changed and rewritten
tmp/                   in-flight downloads, renamed into blobs/ once verified
```
Source: `crates/kiri-image/src/store.rs:5-10`.

`Store::open` makes `blobs/sha256` and `tmp` when they are missing (`store.rs:299-310`). `digest_hex` accepts only a `sha256:` digest followed by 64 hexadecimal characters, so a digest can never name a path outside the store (`store.rs:263-270`). `blob_path` joins that hex under `blobs/sha256` (`store.rs:329-331`).

The index is replaced whole, never edited in place. `write_index` serializes the list and calls `jsonfile::replace`, which writes a temporary file and renames it over `images.json` (`store.rs:617-622`, `jsonfile.rs:53-74`). A reader sees the old index or the new one, never a mix.

```rust
fn write_index(&self, images: &[Image]) -> io::Result<()> {
    let bytes = serde_json::to_vec_pretty(images).map_err(io::Error::other)?;
    crate::jsonfile::replace(&self.root.join("images.json"), &bytes, crate::jsonfile::Durable::Now)
}
```
Source: `crates/kiri-image/src/store.rs:617-622`.

Two locks protect the index. A process-wide `Mutex` serializes the threads of one process. A file lock on `images.lock` serializes processes, because the CLI opens the same store (`store.rs:143-154`, `400-419`). A third lock, `BLOB_LOCK`, does not protect the index. It serializes a blob's rename into place with a removal's check and delete (`store.rs:149-154`). A filesystem without file locks still has the process-wide lock (`store.rs:409-414`).

A damaged index does not break every caller. `read_index` returns `Index::Corrupt` when the bytes do not parse (`store.rs:389-398`). `recover` moves the file aside as `images.json.corrupt-<seconds>-<n>`, writes back the complete leading records that `salvage` can read, and logs at error level (`store.rs:429-465`, `jsonfile.rs:202-219`). Blobs are untouched, so a recovered image can be pulled again from cached layers. `index_damage` reports the copies and the image names that are no longer listed (`store.rs:472-488`). The daemon keeps the layers of those images while a copy exists.

A config is read whole for parsing, so it has a limit. `MAX_CONFIG` is 16 mebibytes (MiB).

```rust
/// The most an image config may be: real ones are a few KB.
pub const MAX_CONFIG: u64 = 16 << 20;
```
Source: `crates/kiri-image/src/store.rs:25-26`.

```rust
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
Source: `crates/kiri-image/src/store.rs:319-327`.

The store also holds blobs for readers that are still using them. `Pin` increments a per-path count when it is made, and decrements it when it is dropped (`store.rs:162-184`). `remove_image` deletes a blob only when no remaining image names it and no pin holds it (`store.rs:572-615`). This is the reclaim path: removing an image frees every blob that no other image shares.

```mermaid
flowchart TD
    A[Blob download] --> B[Write to tmp file]
    B --> C{Hash equals digest}
    C -->|no| D[Delete tmp and fail]
    C -->|yes| E[Sync file]
    E --> F[Take blob lock]
    F --> G[Pin destination]
    G --> H{Destination already complete}
    H -->|yes| I[Drop tmp]
    H -->|no| J[Rename tmp into blobs sha256]
```

## Archive, storage, cancel and small helpers

`archive.rs` handles both archive families. The Docker family has `manifest.json` with `Config`, `RepoTags` and `Layers`. The OCI family has `index.json` and `oci-layout`, and its blobs live under `blobs/sha256/`. A load walks a nested OCI index down to image manifests, with a depth limit of 8 and a step limit of 1024 (`archive.rs:20-24`, `286-319`). Provenance attestation records, which name an `unknown` platform or an artifact type, are skipped (`archive.rs:203-209`). `media_type_of` reads the first bytes of a layer to tell gzip, zstd and uncompressed tar apart (`archive.rs:446-455`).

`storage.rs` keeps the chosen data folder in `~/.kiri/storage.json`. The folder counts only while it holds the `.kiri-storage` marker that a finished move writes. Without the marker, as when an external drive is unplugged, `resolve` returns `Unavailable` instead of making an empty store in its place (`storage.rs:1-10`, `112-118`). The choice is written with the same atomic replace as the image index (`storage.rs:77-83`). Disk usage for `docker system df`, and reclaim of the guest's unpacked layers, live in the daemon and not in this crate (`crates/kiri/src/daemon/ops.rs:29`).

`cancel.rs` is a cancellation token. `Cancel` holds an atomic flag and a list of weak references to the registry connections a pull is reading (`cancel.rs:34-43`). `cancel` sets the flag and shuts every connection down, so a read that is waiting ends at once (`cancel.rs:57-63`). Each pull thread enters the token, and the connection code checks it before every read and write (`cancel.rs:71-126`). A cancelled pull ends with `Error::Cancelled` before it records anything, and the blobs it finished stay for the next pull (`cancel.rs:1-7`).

`b64.rs` is base64 as Docker uses it. It writes the standard alphabet with padding. It reads the standard or Uniform Resource Locator (URL) safe alphabet, padded or not, because the CLI sends `X-Registry-Auth` URL-safe (`b64.rs:1-51`). `jsonfile.rs` is the crash-safe list-file writer. It writes a temporary file, syncs it when asked, renames it over the target, and syncs the folder. It also keeps damaged files as `<name>.corrupt-*` copies and salvages their complete leading records (`jsonfile.rs:1-11`, `53-160`).

## Multi-platform images

An image index lists one manifest per platform. `resolve` reads the index, matches `os` and `architecture`, and fetches exactly that manifest. The image record keeps both digests: `digest` for the platform manifest and `index_digest` for the index it came from (`registry.rs:1149-1179`, `store.rs:55-81`). `Image::matches` accepts a pull by either digest, so a later `kindest/node@<index digest>` finds the image (`store.rs:117-123`).

`--platform` sets the `Platform` the client wants. Without it, the daemon uses `Platform::host_linux()`, which is Linux on the host's architecture. On Apple silicon that is `linux/arm64`. If the repository has no arm64 image, the daemon checks whether an amd64 image exists and whether this machine can run amd64 programs. On a Mac, that means Rosetta is installed. The daemon then pulls `linux/amd64` and tells the client it is using Rosetta (`crates/kiri/src/daemon/api.rs:1506-1513`, `2667-2677`). Rosetta is shared into the guest and registered with `binfmt_misc`, so the Linux kernel hands amd64 binaries to it (`crates/kiri-init/src/linux/mod.rs:727-748`). The share itself is described in [VM boot](07-vm-boot.md).

A mirror stands in for Docker Hub, so a mirror image for another platform is not Hub's answer. The client fetches the config and checks its `os` and `architecture` before any layer download. A mismatch hands the pull to the next target (`registry.rs:1227-1238`).

**Aha:** The store keeps every layer exactly as the registry served it, still compressed, and the host never unpacks it. That is the reason `blobs/sha256/<hex>` holds "compressed layers and configs, exactly as the registry served them" (`store.rs:6`). The host may be macOS, and macOS cannot unpack a Linux root file system with its file owners, device nodes and whiteout deletion markers. The guest is Linux, and it unpacks each layer once, at container start. So the host does no work it cannot do, and the work is done once in the only place that can do it. The cost is a contract with the guest: the guest must decode both gzip and zstd. `kiri-init` meets it with `flate2::read::MultiGzDecoder` and `ruzstd`, and it caps expansion at 256 times the compressed size, clamped between 1 gibibyte (GiB) and 64 gibibytes, so a small digest-valid blob cannot fill the disk (`crates/kiri-init/src/linux/layers.rs:183-220`). A layer that the host cannot decode is therefore not a failure at pull time. It is a failure at start time, in the guest, with the limit that the guest enforces.

## Source map

| Area | Source |
| --- | --- |
| Crate surface and re-exports | `crates/kiri-image/src/lib.rs` |
| Reference parsing, Docker Hub shorthand, `via`, `short` | `crates/kiri-image/src/reference.rs` |
| Client, credentials, tokens, pull, push, search, tags | `crates/kiri-image/src/registry.rs` |
| Blob store, image index, locks, recovery, `MAX_CONFIG` | `crates/kiri-image/src/store.rs` |
| Tag list paging and version order | `crates/kiri-image/src/tags.rs` |
| Mirrors | `crates/kiri-image/src/mirror.rs` |
| Insecure hosts and networks, `Reach`, `usable_mirrors` | `crates/kiri-image/src/config.rs` |
| System and bundled roots, distrust, `tls_config` | `crates/kiri-image/src/roots.rs`, `crates/kiri-image/src/connect.rs` |
| Archive save and load | `crates/kiri-image/src/archive.rs` |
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
