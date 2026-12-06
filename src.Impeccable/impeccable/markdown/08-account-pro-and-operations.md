---
title: Account, Pro, and Operations
---

# Account, Pro, and operations: sign-in, a trust chain, and bounded uploads

The account crate owns sign-in, licensing, telemetry, and the small uploads the product makes. Sign-in uses Open Authorization (OAuth) 2.1 for a native app, with Proof Key for Code Exchange (PKCE). Credentials live in the operating system keychain or a private file. The Pro tier is a signed manifest plus a lease that binds the artifact to the sign-in. Telemetry, health, and setup uploads are all bounded and honor opt-outs. This page covers the OAuth flow, the credential store, the Pro trust chain, and each upload.

## OAuth with PKCE

The sign-in is the native-app profile of OAuth 2.1, specified in RFC 8252. The header names the pieces:

```rust
//! OAuth 2.1 for a native app (RFC 8252): authorization code with PKCE S256,
//! a loopback redirect on `127.0.0.1`, `state`, the RFC 9207 `iss` check,
//! and RFC 8707 resource indicators.
```

Source: `crates/account/src/oauth.rs:1-4`

The flow: the CLI opens the authorization endpoint in the browser, the browser redirects to a loopback listener on `127.0.0.1`, and the CLI exchanges the code for tokens. The loopback redirect prevents a remote site from stealing the callback. The `state` parameter binds the callback to the request that started it. The `iss` check (RFC 9207) confirms the authorization response came from the expected issuer.

An RFC 8707 resource indicator is the `resource` parameter on the authorization request. It names the protected resource the tokens are for, so an authorization server that serves more than one resource mints tokens bound to the right one. The CLI sends it on the authorization request and on the token exchange:

```rust
        .append_pair("resource", &account.resource())
```

Source: `crates/account/src/oauth.rs:163`

The account endpoint, client id, and scopes are constants:

```rust
pub const DEFAULT_ACCOUNT_URL: &str = "https://api.impeccable.style";
pub const CLIENT_ID: &str = "impeccable-cli";
pub const SCOPES: &str = "account:read rules:read";
```

Source: `crates/account/src/config.rs:8-11`

The requested scopes are `account:read` and `rules:read`. The metadata document may add health, setup, design, and critique scopes when the service lists them. Asking for a scope the service does not list would fail the sign-in with `invalid_scope`, so the metadata gates each one.

The origin rules accept HTTPS or loopback HTTP only. Plain HTTP is accepted only for a loopback host, and only when the service itself is a loopback rehearsal:

```rust
    let secure = u.scheme() == "https" || (u.scheme() == "http" && loopback_url(&u));
```

Source: `crates/account/src/config.rs:98`

A loopback rehearsal is a local mock of the account service used by tests and rehearsals. It serves plain HTTP on `127.0.0.1`, which the origin rules allow only because the service itself is loopback. A real remote service never gets a plain-HTTP allowance.

The metadata document is validated before use. The issuer must match, and S256 must be offered:

```rust
    if s("issuer").as_deref() != Some(account.issuer.as_str()) {
        return Err("the account service named a different issuer".into());
    }
```

Source: `crates/account/src/oauth.rs:36-38`

The callback listener has bounded work: one connection may take at most 5 seconds to send its request head, and at most 16 connections may be read at once. A slow or idle local connection cannot hold up the browser.

## The credential store

The credential lifecycle is on disk, but the secret is not in a plain config file. The store header states the rules:

```rust
//! - `state.json` (private, not secret) says whether this machine is signed
//!   in, under which **generation**, with which secret **backend**, and the
//!   service's token endpoints.
//! - The secret (refresh and access token) lives in the backend pinned at
//!   sign-in: the OS keychain where there is one (macOS Keychain, Windows
//!   Credential Manager), otherwise a private file (`credentials.json`, 0600
//!   in a 0700 directory, owner and symlink checked). There is no silent
//!   switch between backends.
```

Source: `crates/account/src/store.rs:3-10`

The backend is an enum with two variants:

```rust
pub enum Backend {
    Keychain,
    File,
}
```

Source: `crates/account/src/store.rs:28-33`

The fallback file uses mode 0600 (read and write for the owner only) inside a mode 0700 directory, with owner and symlink checks. A same-user process can read a private file.

Concurrency is a generation counter. One operating system lock covers login, logout, refresh, and lease renewal. Every writer takes the lock, re-reads, and bumps the generation, so a writer holding an older read never overwrites a newer one.

The refresh flow handles token rotation. The service rotates refresh tokens and treats reuse as theft, so a refresh happens only under the lock, after re-reading the store:

```rust
//! A signed-in session: the stored tokens, refreshed under the lifecycle lock.
//!
//! The service rotates refresh tokens and treats reuse as theft (it revokes
//! the grant). So a refresh happens only under the lock, after re-reading
//! the store; when another process already rotated (the generation moved),
//! its tokens are adopted instead of spending the old refresh token again.
```

Source: `crates/account/src/session.rs:1-6`

When another process already rotated the token, this process adopts the newer token instead of spending the old refresh token again. Adoption checks the generation:

```rust
        // Never adopt the secret-first crash window of a replacement login.
        if secret.generation != state.generation {
```

Source: `crates/account/src/session.rs:104`

The secret-first crash window is the moment between two writes. A replacement login writes the new secret first, then bumps the generation in the state. If the process crashes between those two writes, the disk holds a new secret with an old generation. A reader that blindly adopted the secret would mix the new login's token with the old login's lineage. The generation check refuses that window: a secret whose generation does not match the state's generation is never adopted.

Uploads with a short deadline skip refresh rather than risk losing a rotated token. Logout writes the signed-out tombstone first, then deletes the secret, so a refresh racing it sees the tombstone and stops.

## The plan catalog

`whoami` reads the public plan catalog to describe what the signed-in plan includes. The catalog is customer copy the service can change at any time, so it is optional:

```rust
//! What the signed-in plan includes, for `whoami`: the public plan catalog
//! at `GET {account}/v1/plans`, read without a token. The catalog is
//! customer copy the service can change at any time, so it is optional:
//! any failure (unreachable, 404 while the catalog is off, a malformed
//! answer) gives `None` and `whoami` prints its plain Pro line instead.
//! Every string is cleaned before it reaches a terminal.
```

Source: `crates/account/src/plans.rs:1-8`

Every string is bounded and cleaned before it reaches the terminal: names at most 40 characters, text at most 160, at most 30 items, and only the ids `free`, `pro`, `team`, and `enterprise`. A failure prints the plain Pro line, never a broken catalog.

## The Pro trust chain

The Pro tier has two layers of verification, both offline. The header names them:

```rust
//! Offline checks: the release manifest against the pinned release keys, and
//! a lease (a compact EdDSA JWS) against the service's published lease keys.
```

Source: `crates/account/src/pro/verify.rs:1-2`

The release manifest is signed by the release job. The signature is a detached Ed25519 over the exact manifest bytes:

```rust
pub struct Manifest {
    pub schema: u32,
    pub key_id: String,
    pub engine: String,
    pub target: String,
    pub artifact_revision: u64,
    pub artifact_sha256: String,
    pub size: u64,
    #[serde(default)]
    pub pack_version: Option<String>,
}
```

Source: `crates/account/src/pro/verify.rs:70-80`

The manifest names the artifact, its SHA-256, its size, and its revision. The `artifact_revision` is a floor: the CLI refuses to roll back to an older revision. The keys are compiled into the binary (`scripts/cli-pro-release-keys.json`), never read from a download.

The lease is a compact EdDSA JSON Web Signature (JWS) that binds the artifact to the sign-in, verified against the service's published lease keys. The lease is a three-part token: a header, a payload, and a signature. The header names the algorithm and the key id, and the signature must verify over the header and payload joined by a period:

```rust
    let header: Header = b64(h)
        .and_then(|b| serde_json::from_slice(&b).ok())
        .ok_or(LeaseError::Invalid)?;
    if header.alg != "EdDSA" {
        return Err(LeaseError::Invalid);
    }
    let jwk = jwks
        .keys
        .iter()
        .find(|k| k.kid == header.kid)
        .ok_or(LeaseError::UnknownKid)?;
```

Source: `crates/account/src/pro/verify.rs:197-206`

The payload is the claim set. Five fields bind the lease to the artifact and to time:

```rust
pub struct LeaseClaims {
    pub sub: String,
    pub gid: String,
    pub artifact_sha256: String,
    pub iat: u64,
    pub exp: u64,
}
```

Source: `crates/account/src/pro/verify.rs:152-158`

`sub` is the subject, the signed-in user. `gid` is the grant id, the specific entitlement grant. `artifact_sha256` is the hash of the artifact this lease unlocks. `iat` is the issue time and `exp` the expiry time, both in seconds.

The binding check is exact. The lease's artifact hash must equal the manifest's artifact hash, or the lease is refused:

```rust
    if claims.artifact_sha256 != sha {
        return Err(LeaseError::WrongArtifact);
    }
```

Source: `crates/account/src/pro/verify.rs:222`

The time bounds are strict. The service issues at most a seven-day lease, so a lease claiming more, issued in the future, or already expired is refused:

```rust
    if claims.iat > now + CLOCK_SKEW_SECS
        || claims.exp <= claims.iat
        || claims.exp - claims.iat > MAX_LEASE_SECS
        || claims.exp > now + MAX_LEASE_SECS + CLOCK_SKEW_SECS
    {
        return Err(LeaseError::Invalid);
    }
    if claims.exp <= now {
        return Err(LeaseError::Expired);
    }
```

Source: `crates/account/src/pro/verify.rs:227-235`

The maximum lease is seven days, and the clock may run up to 300 seconds behind the service:

```rust
/// The longest lease the service issues.
pub const MAX_LEASE_SECS: u64 = 7 * 86400;
/// How far this machine's clock may run behind the service's.
const CLOCK_SKEW_SECS: u64 = 300;
```

Source: `crates/account/src/pro/verify.rs:241-243`

The two layers answer two questions. The manifest answers: is this artifact the one the release job signed, at a revision this binary accepts? The lease answers: is this sign-in entitled to run exactly this artifact? A valid manifest plus a missing lease is an unsigned-in user with a copy of the artifact, and the Pro behavior stays off. A valid lease plus a tampered manifest fails the hash binding, because the lease names the original hash and the manifest names the tampered one. Both layers are offline, so a network outage cannot break a Pro session that already holds both.

What Pro unlocks is narrow in this repository. The one behavior implemented here is the Pro engine: a separate signed build of the CLI with the Pro rule pack linked in, which a signed-in, entitled machine runs for scans. The module header states it:

```rust
//! Pro dispatch: a signed-in, entitled machine runs scans on the Pro engine,
//! a separate signed build of this CLI with the Pro rule pack linked in.
```

Source: `crates/account/src/pro/mod.rs:1-2`

The open repository does not enumerate the paid feature set. The account service serves a public plan catalog at `GET /v1/plans`, and `whoami` prints the plan name and its `adds` items, each a short text plus a `soon` flag:

```rust
pub struct Item {
    pub text: String,
    pub soon: bool,
}
```

Source: `crates/account/src/plans.rs:21-24`

The `rules:read` scope is honest about its state: the CLI requests it (`crates/account/src/config.rs:11`), but the open repository calls no rules endpoint, so the scope is reserved for the account service's rules resource and nothing in this tree exercises it. This page does not invent a feature list beyond the Pro engine.

## Setup report and the detached worker

The setup report is a private projection of the local installation shape. It runs detached, once daily, and the triggering command or hook does no network work:

```rust
//! Setup status: a private projection of the local inventory. Network work is
//! done only by the detached CLI worker, never by a triggering command or hook.
```

Source: `crates/account/src/setup.rs:1-2`

The report carries installation shape, never paths. It is gated by a grant the user sets at login:

```rust
pub fn grant(account: &Account, login: u64, allowed: bool) {
    let _ = write_private(
        &account.dir().join("setup-grant.json"),
        json!({"login":login,"allowed":allowed})
            .to_string()
            .as_bytes(),
    );
}
```

Source: `crates/account/src/setup.rs:14-20`

The router schedules the detached worker from a small allowlist of cheap verbs, so the schedule check itself is the only inline work. The allowlist deliberately excludes every hook and internal verb, because a hook firing on every edit must not pay a daily-gate check.

## Telemetry

Telemetry is opt-out and separable. The opt-out reasons are `DO_NOT_TRACK=1`, `IMPECCABLE_NO_TELEMETRY`, or `"telemetry": false` in the project config. When a new design starts, the skill fetches visual directions from the concept catalog. The concept catalog is the set of design worlds and compositions `concept-seed` rolls from; it is not the plan catalog `whoami` reads for pricing copy, and it is not a file catalog of the user's project. A design world is one catalog concept with a form, a lineage, tags, avoidance rules, a system grammar of five rules, a spark, and a web-leverage statement. `concept-seed` deals a deterministic hand of worlds and compositions as cards, and the user picks one. Turning telemetry off does not stop that request; it stops the anonymous record of which directions were shown and which one was picked. The project name, files, code, and `PRODUCT.md` are never sent.

## Critique and design uploads

Critique uploads carry saved metadata only. The payload is built from the report's metadata, and a missing heuristic detail stays null, never inferred from prose:

```rust
//! Uploads of newly saved critique reports. No retries or hook integration.
pub const CRITIQUE_SYNC_DEFAULT_ON: bool = true;
```

Source: `crates/account/src/critiques.rs:1-8`

```rust
/// Uses only saved metadata. Missing heuristic detail stays null, never inferred from prose.
fn payload(snapshot: &SavedReport) -> Option<Value> {
```

Source: `crates/account/src/critiques.rs:22-24`

Design sync uploads the DESIGN.md contents when enabled, gated on the design lock. A fresh-sign-in notice is shared by all uploads on the same issuer and login:

```rust
const NOTICE: &str = "Saving to your Impeccable account needs a fresh sign-in. Run impeccable login to turn it on.\n";
```

Source: `crates/account/src/stale_grant.rs:9`

The notice has a 2-second deadline and never extends the caller's own wait.

## Health upload

After a full `detect` of a git work tree, a signed-in CLI uploads the scan's counts to the account service. The header states the contract:

```rust
//! Design health over time (REN-1559): after a full `detect` of a git work
//! tree, a signed-in CLI uploads the scan's counts to
//! `POST /cli/v1/health/scans`, so the account can show a per-repo trend.
//! The body carries counts and opaque hashes only: no remote, path, snippet
//! or code.
```

Source: `crates/account/src/health.rs:1-7`

The upload carries counts and truncated hashes, never paths or code. It runs after the detect output, has one 5-second deadline including token refresh, and any failure is silent. It is skipped when `CI` is set, when telemetry is off, when sync is off, or when nobody is signed in. An upload never changes what `detect` printed or its exit code.

## Upload limits and opt-outs

Every upload is bounded and honors the opt-outs. The table summarizes:

| Upload | Trigger | Carries | Never carries | Opt-out |
|--------|---------|---------|---------------|---------|
| Health scans | Full `detect` of a git tree, signed in | Counts, truncated hashes | Remote, path, snippet, code | `CI`, telemetry off, `health off`, signed out |
| Critiques | Critique publish, signed in | Metadata | Project identity beyond a report root | Telemetry off |
| Design | DESIGN.md sync, signed in, enabled | The design document | Disabled by default | `health off`, telemetry off |
| Setup | Detached daily worker | Installation shape | Paths | Setup grant |
| Telemetry | New design roll | Which directions shown and picked | Project name, files, code, PRODUCT.md | `DO_NOT_TRACK`, `IMPECCABLE_NO_TELEMETRY`, config |

The common rules: an upload never changes the command's output or exit code, every failure is silent, and every upload is skipped before network or git work when an opt-out applies.

The bounds are worth stating exactly, because they are the privacy contract. Health carries counts and truncated hashes. A truncated hash cannot be reversed into the code that produced it, but it can join two scans of the same file. Critiques carry the report metadata: total score, max score, and the heuristic fields the report already computed. Nothing in the critique payload is inferred from prose. Design carries the DESIGN.md document only when the user enabled the sync. Setup carries the installation shape: which harnesses are installed and at what scope, with no paths.

The opt-outs are checked in the environment before any network work. `CI` is treated as an opt-out for health, because a CI runner is not a user. `DO_NOT_TRACK` and `IMPECCABLE_NO_TELEMETRY` are environment opt-outs, and `"telemetry": false` in the project config is the per-project opt-out. The project name, files, code, and PRODUCT.md are never sent in any upload, not just telemetry.

## The account crate's place in the architecture

The account crate depends on `common` and `context`, and the CLI depends on it. It sits at the edge of the dependency graph, alongside `skills` and `agents`, away from the rule core. Nothing in `foundation`, `core`, `detect`, `html`, or `browser` knows sign-in exists. This is deliberate: the detector must run with no account, no network, and no license.

The one place the account crate reaches back is the critique upload, which the router calls after `critique-storage` saves a snapshot. That coupling is narrow: the storage verb returns the saved snapshot, and the account verb uploads it if sync is on. The measurement and the upload stay separate functions, so the measurement is testable without the account.

## The operational posture

Five rules govern every network call the account crate makes, and together they explain why the code looks the way it does.

First, the hot path stays cold. The detect command schedules the health upload only after printing its output, and the setup report runs in a detached worker. A trigger command or hook never does network work inline. The one exception is the cheap daily gate in the router's allowlist, which only schedules the detached process.

Second, every deadline is short and every failure is silent. Health uploads get 5 seconds including token refresh. The stale-grant notice gets 2 seconds. The plan catalog gets 5 seconds. Nothing retries, because a retry would hold the command open for a network the user did not ask for.

Third, the payload is the minimum that serves the feature. Health carries counts and truncated hashes. Critiques carry metadata. Design carries the document only when enabled. Setup carries installation shape. The privacy rule is uniform: no paths, no snippets, no code, no project names.

Fourth, opt-outs are checked before any work, not after. When `CI` is set, when telemetry is off, when sync is off, or when nobody is signed in, the upload is skipped before anything is read from the network or git. An opt-out that fires late would still leak the work of preparing the payload.

Fifth, sign-in state is a tombstone, not a flag. Logout writes the signed-out state before deleting the secret, so a refresh racing the logout sees the tombstone and stops instead of resurrecting a dead session.

These five rules are the difference between telemetry a user trusts and telemetry a user turns off. The code enforces each one in the type system and the deadlines, not in documentation.

## The trust chain in one diagram

```mermaid
flowchart TD
    LOGIN["login: OAuth 2.1 + PKCE"] --> TOKENS["access + refresh tokens"]
    TOKENS --> STORE{"backend"}
    STORE -->|"macOS / Windows"| KEY["OS keychain"]
    STORE -->|"no keychain"| FILE["private file 0600 in 0700 dir"]
    TOKENS --> REFRESH["refresh: adopt newer token, never reuse rotated"]
    PRO["Pro artifact"] --> MANIFEST["signed manifest: Ed25519 over exact bytes"]
    MANIFEST --> REV["artifact_revision floor: no rollback"]
    PRO --> LEASE["compact EdDSA JWS lease"]
    LEASE --> BIND["binds artifact to sign-in"]
    MANIFEST --> RUN{"verifies?"}
    LEASE --> RUN
    RUN -->|"no"| OPEN["open engine runs unchanged"]
    RUN -->|"yes"| ENABLED["Pro behavior enabled"]
```

## Aha: a broken Pro check must never break the free product

**Aha:** every Pro verification failure degrades to the open engine, not to an error. The obvious design is to fail closed: if the license cannot be verified, refuse to run the Pro behavior. The project rejects that for the failure direction it creates. A signed manifest key that rotates, an expired lease, or a clock skew would turn a paying user's tool into a brick, and a support ticket, and a reason to uninstall. The trust chain therefore gates only the Pro features. The detector, the hook, the live server, and the comp gates all run without any license. A failure to verify means the user gets the open product, which is the whole product minus the paid extras. The one place the system fails closed is supply-chain security: a skill bundle whose signature does not verify is fatal, because a tampered install is worse than no install.

## What to read next

- [05-context-hook-and-install.md](05-context-hook-and-install.md): the install path and signed skill bundles.
- [09-build-test-release.md](09-build-test-release.md): the release job that signs the Pro manifest.
- [10-end-to-end-workflows.md](10-end-to-end-workflows.md): where sign-in and doctor sit in the user journeys.
- [01-architecture.md](01-architecture.md): where the account crate sits in the dependency graph.
