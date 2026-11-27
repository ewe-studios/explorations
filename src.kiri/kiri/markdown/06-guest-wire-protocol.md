---
title: Guest Wire Protocol
---

# Guest Wire Protocol

Kiri has no serialization library between the host and the guest. Every request begins with one frame in a hand-written binary protocol, defined in `crates/kiri-proto/src/lib.rs`; a `LayerBegin` request then adds raw blob bytes after its frame. The frame is `len: u32 little-endian (LE) | kind: u16 LE | payload`, and `len` counts `kind` plus payload. Encoding appends to a caller-owned buffer at its current end; callers clear that buffer before reuse. Decoding borrows slices of the frame. So steady-state traffic does not allocate. The protocol has 68 message variants, one control stream, one version number, and a frame size limit that both sides enforce. A frame over that limit costs the virtual machine (VM).

## One stream, one frame

The host listens on virtual socket (vsock) port 1024 (`HOST_PORT`, `crates/kiri-proto/src/lib.rs:19`). The guest dials it when ready; the host waits up to 10 seconds (`crates/kiri/src/guest.rs:216-222`). After `Hello`, all control traffic uses this stream, which gives total order for reply matching. Other streams have their own protocols and ports: `COPY_PORT = 1028`, `DNS_RELAY_PORT = 1037`, `EGRESS_TCP_PORT = 1038`, and `USB_PORT = 1040` for Universal Serial Bus (USB) passthrough (`crates/kiri-proto/src/lib.rs:268-282`).

```
offset:   0        4        6                         4 + len
        +--------+--------+---------------------------+
        | len    | kind   | payload                   |
        | u32 LE | u16 LE | len - 2 bytes             |
        +--------+--------+---------------------------+
```

`len` counts `kind` plus payload, so a frame takes `len + 4` bytes. A `Ping` with value 0 is a full example:

```
0A 00 00 00   02 00   00 00 00 00 00 00 00 00
^ len = 10    ^ kind  ^ eight-byte value
```

Sizes use Mebibyte (MiB) and Kibibyte (KiB). The limits are fixed (`crates/kiri-proto/src/lib.rs:19-64`):

| Constant | Value | Meaning |
|---|---|---|
| `HOST_PORT` | 1024 | port the host listens on |
| `HEADER` | 6 | length plus kind |
| `MAX_FRAME` | `1 << 20` (1 MiB) | largest accepted frame |
| `MAX_BODY` | `MAX_FRAME - HEADER` = 1,048,570 | send-side body budget |
| `MAX_OUTPUT_CHUNK` | `64 * 1024` (64 KiB) | largest output and input chunk |
| `INPUT_WINDOW` | `4 << 20` (4 MiB) | stdin credit per process |

`MAX_BODY` is the send-side budget: an oversized frame is a protocol error. The comment says one huge reply "overflows `MAX_FRAME`, the peer rejects the frame, and the whole VM is declared lost and restarted" (`crates/kiri-proto/src/lib.rs:29-33`).

## Encoding and decoding

`frame` is the only header writer: it reserves six bytes, runs the body, then fills in length and kind:

```rust
// crates/kiri-proto/src/lib.rs:1092
fn frame(out: &mut Vec<u8>, kind: u16, body: impl FnOnce(&mut Vec<u8>)) {
    let start = out.len();
    out.extend_from_slice(&[0; HEADER]);
    body(out);
    let len = (out.len() - start - 4) as u32;
    out[start..start + 4].copy_from_slice(&len.to_le_bytes());
    out[start + 4..start + HEADER].copy_from_slice(&kind.to_le_bytes());
}
```

Every string and byte blob carries its own 32-bit length prefix:

```rust
// crates/kiri-proto/src/lib.rs:922
fn put_str(out: &mut Vec<u8>, s: &str) {
    put_bytes(out, s.as_bytes());
}

fn put_bytes(out: &mut Vec<u8>, b: &[u8]) {
    put_u32(out, b.len() as u32);
    out.extend_from_slice(b);
}
```

The reader borrows. `Reader::take` is the only bounds check, and a short buffer becomes an error instead of a panic. `bytes` reads a `u32` length and that many bytes:

```rust
// crates/kiri-proto/src/lib.rs:1383
fn take(&mut self, n: usize) -> Result<&'a [u8], DecodeError> {
    let end = self.pos.checked_add(n).ok_or(DecodeError::Truncated)?;
    let s = self.buf.get(self.pos..end).ok_or(DecodeError::Truncated)?;
    self.pos = end;
    Ok(s)
}

fn str(&mut self) -> Result<&'a str, DecodeError> {
    core::str::from_utf8(self.bytes()?).map_err(|_| DecodeError::BadUtf8)
}
```

A list is a 32-bit count followed by that many strings. `Reader::list` checks every element once, so a bad frame fails early; the returned `StrList` re-parses those checked bytes lazily, so `Msg<'a>` stays small and `Copy`:

```rust
// crates/kiri-proto/src/lib.rs:776
pub struct StrList<'a> {
    count: u32,
    raw: &'a [u8],
}
```

Its methods are `len`, `is_empty` and `iter`, which walks `count` length-prefixed strings. Senders use `StrList::put`, which writes the count then each string, or `put_capped`, which drops trailing items so the frame stays within `MAX_BODY` (`crates/kiri-proto/src/lib.rs:789-832`).

```rust
// crates/kiri-proto/src/lib.rs:804
pub fn put<S: AsRef<str>>(out: &mut Vec<u8>, items: &[S]) {
    out.extend_from_slice(&(items.len() as u32).to_le_bytes());
    for s in items {
        put_str(out, s.as_ref());
    }
}
```

The crate is `#![forbid(unsafe_code)]` and `no_std` outside tests (`crates/kiri-proto/src/lib.rs:11-12`), so it runs in the guest's process identifier 1 (PID 1). Host and guest each reuse one write buffer and one read buffer (`crates/kiri/src/daemon/vmlink.rs:166`, `373`; `crates/kiri/src/guest.rs:128-138`). Host adapters allocate when they hand an owned `String` to a caller; the codec does not.

A reader sizes its read from the first four bytes. `frame_len` returns `TooLarge` for a `len` below 2, or for a total `len + 4` above `MAX_FRAME` (`crates/kiri-proto/src/lib.rs:1438-1444`). So a frame is at most `MAX_FRAME` bytes including its prefix. `decode` then matches `kind` at offset 4. The four errors are `TooLarge`, `UnknownKind`, `Truncated` and `BadUtf8` (`crates/kiri-proto/src/lib.rs:906-912`).

Each side runs `frame_len` on the four-byte header before it reads a body, so the receiver rejects an over-limit frame. `TooLarge` is fatal: the receiver cannot trust the stream position, so the connection ends. The other three come from `decode` after a whole frame was read; the host link survives them, failing the oldest call and keeping the stream (`crates/kiri/src/daemon/vmlink.rs:425-426`).

## The message catalogue

`Msg` is one enum of 68 variants, deriving `Copy` (`crates/kiri-proto/src/lib.rs:69-265`). Kinds 50 to 69 are unused, so the numbering jumps from 49 to 70. `H` is host to guest, `G` guest to host; a dash means no reply.

`OUT` and `STAT` are `copy_op` values; `NO_LIMIT` is `u64::MAX`.

| Variant, kind and direction | Fields | Reply |
|---|---|---|
| `Hello` 1 G | protocol, boot times, memory | First frame; host checks version |
| `Ping` 2 H and G | `u64` | `Pong` with the same value |
| `Pong` 3 H and G | `u64` | Answers `Ping` |
| `Shutdown` 4 H | none | Flush and power off |
| `Error` 5 G | text | No length prefix; text to frame end |
| `StatsRequest` 6 H | none | `Stats` |
| `Stats` 7 G | nine `u64` words | Answers `StatsRequest` |
| `LayerQuery` 8 H | digest | `LayerStatus` |
| `LayerStatus` 9 G | `bool` | Answers `LayerQuery` |
| `LayerBegin` 10 H | digest, media type, size | `LayerStored`; `size` raw bytes follow |
| `LayerStored` 11 G | unpacked bytes, elapsed | Answers `LayerBegin` |
| `Run` 12 H | `RunSpec` | `Started`, `Output`, `Exited` or `Error` |
| `Started` 13 G | id, pid, starting | Answers `Run`, `Exec` or `AwaitStart` |
| `Output` 14 G | id, stream, data | Event |
| `Exited` 15 G | id, code, timings, out of memory | Event |
| `Kill` 16 H | id, signal | — effect `Exited` |
| `Remove` 17 H | id | — |
| `SetTime` 18 H | Unix nanoseconds | — guest has no clock |
| `Input` 19 H | id, data | — |
| `CloseStdin` 20 H | id | — |
| `Resize` 21 H | id, rows, cols | — |
| `Exec` 22 H | `ExecSpec` | `Started`, `Output`, `Exited` with the exec id |
| `Retain` 23 H | container ids | — |
| `FsStatRequest` 24 H | id, path | `FsStat` |
| `FsStat` 25 G | `FsEntry` | Answers `FsStatRequest` |
| `FsListRequest` 26 H | id, path | `FsList` |
| `FsList` 27 G | count, raw entries | Use `fs_entries` |
| `FsRead` 28 H | id, path, offset, length | `FsData` |
| `FsData` 29 G | bytes | Answers `FsRead` or `FsReadLink` |
| `MemoryPressure` 30 G | available memory, stall | — event |
| `RemoveVolume` 31 H | name | — |
| `Copy` 32 H | `CopySpec` | `CopyStat` or `CopyDone`; first frame on a fresh `COPY_PORT` connection |
| `CopyStat` 33 G | entry, link target | Reply for `OUT` and `STAT` |
| `CopyDone` 34 G | none | Reply for the other operations |
| `Update` 35 H | id, `Limits` | `Ack` |
| `Freeze` 36 H | id, frozen | `Ack` |
| `StatsQuery` 37 H | id | `ContainerStats` |
| `ContainerStats` 38 G | 19 fields | Answers `StatsQuery` |
| `TopQuery` 39 H | id | `Top` |
| `Top` 40 G | lines | Answers `TopQuery` |
| `NetAttach` 41 H | id, interface, `NetSpec` | `Ack` |
| `NetDetach` 42 H | id, interface, bridge, address | `Ack` |
| `Ack` 43 G | none | Success |
| `InputConsumed` 44 G | id, bytes | Unsolicited credit |
| `Publish` 45 H | id, udp, host and container address and port | `Ack` |
| `Unpublish` 46 H | id | — |
| `ListenQuery` 47 H | id | `Listening` |
| `Listening` 48 G | lines | Answers `ListenQuery` |
| `Route` 49 H | destination, prefix, gateway, add | `Ack` |
| `UplinkQuery` 70 H | none | `Uplink` |
| `Uplink` 71 G | address, gateway | Answers `UplinkQuery` |
| `RemoveBridge` 72 H | bridge | — |
| `RetainLayers` 73 H | digests | — |
| `UsageQuery` 74 H | none | `Usage` through the side slot; the caller waits on a condvar |
| `Usage` 75 G | lines | Stored in the side slot; never takes a reply slot |
| `UsbNodesQuery` 76 H | none | `UsbNodes` |
| `UsbNodes` 77 G | lines | Answers `UsbNodesQuery` |
| `FsEvents` 78 H | operation and path lines | — |
| `AwaitStart` 79 H | id | `Started` or `Error` |
| `CancelStart` 80 H | id | — |
| `DnsRename` 81 H | id, bridge, Internet Protocol addresses, v4, names | — at most `MAX_DNS_NAMES` |
| `FsReadLink` 82 H | id, path | `FsData` |
| `SetUplink` 83 H | address, prefix, gateway, Domain Name System (DNS) address | `Ack` |
| `SetEgressRoutes` 84 H | Classless Inter-Domain Routing (CIDR) prefixes | — |
| `DiskUsageQuery` 85 H | none | `DiskUsage` |
| `DiskUsage` 86 G | in use, capacity | Answers `DiskUsageQuery` |
| `TrimDisk` 87 H | none | `DiskTrimmed` |
| `DiskTrimmed` 88 G | trimmed, in use, capacity | Answers `TrimDisk` |

Two details matter. `Error` takes the rest of the frame. `Started` writes its `starting` byte only when true, so a normal start matches the old wire format (`crates/kiri-proto/src/lib.rs:1163-1170`).

`Msg` is a Rust enum, so each variant has one of three forms: tuple, struct or unit:

| Form | Variants |
|---|---|
| tuple | `Hello(Hello)`, `Ping(u64)`, `Pong(u64)`, `Error(&str)`, `Stats(Stats)`, `LayerQuery(&str)`, `LayerStatus(bool)`, `LayerBegin(LayerBegin)`, `LayerStored(LayerStored)`, `Run(RunSpec)`, `Exited(Exited)`, `SetTime(u64)`, `Publish(Publish)`, `Exec(ExecSpec)`, `Retain(StrList)`, `RetainLayers(StrList)`, `Usage(StrList)`, `FsStat(FsEntry)`, `FsData(&[u8])`, `MemoryPressure(MemoryPressure)`, `Copy(CopySpec)`, `ContainerStats(ContainerStats)`, `Top(StrList)`, `Listening(StrList)`, `UsbNodes(StrList)`, `FsEvents(StrList)`, `SetEgressRoutes(StrList)` |
| struct | `Started`, `AwaitStart`, `CancelStart`, `Output`, `Kill`, `Remove`, `Input`, `CloseStdin`, `Resize`, `InputConsumed`, `Unpublish`, `FsStatRequest`, `FsListRequest`, `FsList`, `FsRead`, `FsReadLink`, `RemoveVolume`, `CopyStat`, `Update`, `Freeze`, `StatsQuery`, `TopQuery`, `NetAttach`, `NetDetach`, `ListenQuery`, `Route`, `Uplink`, `SetUplink`, `DnsRename`, `RemoveBridge`, `DiskUsage`, `DiskTrimmed` |
| unit | `Shutdown`, `StatsRequest`, `UsageQuery`, `CopyDone`, `Ack`, `UsbNodesQuery`, `UplinkQuery`, `DiskUsageQuery`, `TrimDisk` |

The payload types encode in field order. `str` is `u32` length plus bytes; `bytes` is the same; `StrList` is `u32` count plus that many `str` values (`crates/kiri-proto/src/lib.rs:776-809`). The wire widths follow:

| Type | Fields |
|---|---|
| `Hello` | `u16 protocol`; `u64 init_start_ns`, `ready_ns`, `mem_total_kib`, `mem_available_kib` |
| `Stats` | `u64 uptime_ns`, `mem_total_kib`, `mem_available_kib`, `agent_rss_kib`, `mem_used_kib`, `mem_stall`, `oom_kills`; then `u64 mem_balloon_kib`, `mem_committed_kib`, each `u64::MAX` for none |
| `RunSpec` | `str id`; `StrList layers`, `argv`, `env`; `str cwd`, `user`, `hostname`; `u32 flags`; `NetSpec net` (its `opts` comes after `caps`); `StrList mounts`; `Limits limits`; `u64 caps`; `StrList opts`; `bytes seccomp` (secure computing mode program) |
| `ExecSpec` | `str container_id`, `exec_id`; `StrList argv`, `env`; `str cwd`, `user`; `u32 flags`; `u64 caps`; `StrList opts` |
| `Limits` | `u64 memory_max`, `cpu_quota`; `u32 cpu_period`, `cpu_weight`, `pids_max`; `u64 shm_size`, `swap_max` |
| `NetSpec` | `str bridge`; `[u8;4] ip`; `u8 prefix`; `[u8;4] gateway`; `StrList extra_hosts`, `dns_names`, `opts` |
| `CopySpec` | `u8 op`; `str id`, `path`; `u32 flags`; `StrList layers`, `mounts` |
| `ContainerStats` | eight `u64` counters; `u32 online_cpus`, `pids`; six `u64` network and I/O counters; three optional `u64` throttling counters at the end |
| `Publish` | `str id`; `u32 udp`; `u32 host_ip` big-endian; `u32 host_port`; `u32 to_ip` big-endian; `u32 to_port` |
| `NetAttach` | `str id`, `ifname`, `bridge`; `[u8;4] ip`; `u8 prefix`; `[u8;4] gateway`; `StrList extra_hosts`, `dns_names`, `opts` |
| `Route` | `[u8;4] dst`; `u8 prefix`; `[u8;4] via`; `u8 add` |
| `SetUplink` | `[u8;4] ip`; `u8 prefix`; `[u8;4] gateway`; `[u8;4] dns` |
| `FsEntry` | `str name`; `u32 mode`; `u64 size`, `mtime`; `u32 mtime_nsec`; `u64 ino` |
| `Exited` | `str id`; `u32 code`; `u64 setup_ns`, `run_ns`; `u8 oom_killed` |
| `LayerBegin` / `LayerStored` | `str digest`, `media_type`; `u64 size` / `u64 unpacked_bytes`, `elapsed_ns` |
| `Top`, `Listening`, `Usage`, `UsbNodes`, `SetEgressRoutes` | `StrList`: a `u32` count, then each `u32` length and bytes |

`fs_entries` iterates an `FsList` without allocating. `Output.stream` is `Stream`, an enum with `Stdout = 1` and `Stderr = 2` (`crates/kiri-proto/src/lib.rs:734-738`). `Output` encodes `stream as u8`, and `decode` converts it back:

```rust
// crates/kiri-proto/src/lib.rs:1539
let stream = match r.u8()? {
    1 => Stream::Stdout,
    _ => Stream::Stderr,
};
```

The host-side `Reply` mirrors these payloads: `LayerStatus(bool)`, `LayerStored`, `Started(u32, bool)`, `Stats(Stats)`, `Pong`, `FsStat(FileInfo)`, `FsList(Vec<FileInfo>)`, `FsData(Vec<u8>)`, `Ack`, `ContainerStats(kiri_proto::ContainerStats)`, `Top(Vec<String>)`, `Listening(Vec<String>)`, `UsbNodes(Vec<String>)`, `Uplink([u8;4], [u8;4])`, `DiskUsage { in_use: u64, capacity: u64 }`, `DiskTrimmed { trimmed: u64, in_use: u64, capacity: u64 }` and `Error(String)` (`crates/kiri/src/daemon/vmlink.rs:22-43`).

## The bulk-data escape hatch

A layer blob can be hundreds of MiB, and `MAX_FRAME` is 1 MiB. So `LayerBegin` is a promise about the stream, not a container for data: the frame names digest, media type and size, then exactly `size` raw bytes follow outside any frame. The variant `Msg::LayerBegin` wraps the struct `LayerBegin`, which has the same name. The agent takes exactly `size` bytes and then drains any remainder, so the next frame lines up (`crates/kiri-init/src/linux/layers.rs:42-55`):

```rust
let mut limited = stream.take(begin.size);
let result = unpack(&mut limited, begin.media_type, &tmp, begin.size);
// Whatever happened, consume the rest of the blob so the next frame lines up.
io::copy(&mut limited, &mut io::sink())?;
```

The host opens the blob first, so a missing file fails one call, not the connection (`crates/kiri/src/daemon/vmlink.rs:627-635`). It takes the size from the open file and gives the writer the file and size; the writer sends the frame, then streams the file in 256 KiB pieces (`crates/kiri/src/daemon/vmlink.rs:193-210`).

The host-side boot client in `guest.rs` does the same with a 256 KiB buffer (`crates/kiri/src/guest.rs:293-313`):

```rust
// crates/kiri/src/guest.rs:296
self.send(Msg::LayerBegin(LayerBegin { digest, media_type, size }))?;
let mut buf = vec![0u8; 256 * 1024];
let mut left = size;
while left > 0 {
    let want = left.min(buf.len() as u64) as usize;
    let n = file.read(&mut buf[..want])?;
    if n == 0 {
        return Err(io::Error::new(io::ErrorKind::UnexpectedEof, "layer blob shrank while sending"));
    }
    self.conn.write_all(&buf[..n])?;
    left -= n as u64;
}
```

"Never copies" means the codec never builds a frame around the blob; the writer streams it through its 256 KiB buffer, so each chunk is copied once. The writer mutex is held for the frame and the whole blob, because `write_request` runs under the `writer` lock in `call_with` (`crates/kiri/src/daemon/vmlink.rs:478`, `494`); no other frame can interleave. A copy or export uses its own connection on `COPY_PORT`, one connection per copy, whose first frame is `Copy` (`crates/kiri-init/src/linux/copy.rs:40`). `call_long` is a call with the 600-second timeout. In the other direction, `Writer::fits` compares the whole encoded request, header included, with `MAX_FRAME` and refuses it before it is sent (`crates/kiri/src/daemon/vmlink.rs:172-177`): the agent ends on an over-limit frame, with every container, so the request must fail alone (`crates/kiri/src/daemon/vmlink.rs:1128-1131`). `MAX_BODY` is `MAX_FRAME - HEADER`, the budget a reply encoder uses so its frame fits; only the host builds requests large enough to exceed `MAX_FRAME`, while guest replies are capped by `put_capped` and `encode_fs_list`.

## Flow control on stdin

The guest buffers stdin for a process that does not read. `INPUT_WINDOW` is the credit, in bytes, that the host may send ahead of what the guest reported consumed (`crates/kiri-proto/src/lib.rs:40`). `Windows::open` gives a run or exec 4 MiB; `add` adds what `InputConsumed` reports, capped at the window; `take` blocks until enough credit exists:

```rust
// crates/kiri/src/daemon/vmlink.rs:332
fn take(&self, id: &str, n: usize) -> io::Result<bool> {
    let mut g = self.lock();
    loop {
        if g.lost {
            return Err(io::Error::other("the VM stopped"));
        }
        let Some(c) = g.by_id.get_mut(id) else { return Ok(false) };
        if *c >= n {
            *c -= n;
            return Ok(true);
        }
        g = self.changed.wait(g).unwrap_or_else(|e| e.into_inner());
    }
}
```

`VmLink::input` splits a client write into 64 KiB pieces and takes credit for each (`crates/kiri/src/daemon/vmlink.rs:773-782`). So the client write blocks. The guest never holds more than 4 MiB per process, and no input is dropped while the process lives. `Exited` closes the window: `close` removes the id and calls `notify_all`, so a blocked `take` wakes, finds no entry, and returns `Ok(false)` (`crates/kiri/src/daemon/vmlink.rs:299-302`). `Windows` is shared by the channel, writer and reader thread; the reader adds credit and wakes a blocked `take`.

```rust
// crates/kiri/src/daemon/vmlink.rs:299
fn close(&self, id: &str) {
    self.lock().by_id.remove(id);
    self.changed.notify_all();
}
```

```mermaid
sequenceDiagram
    participant C as client thread
    participant V as VmLink
    participant R as reader thread
    participant G as guest agent
    C->>V: write stdin bytes
    V->>V: take credit for each 64 KiB piece
    Note over V: take waits when credit is short
    V->>G: Input frame
    G->>R: InputConsumed bytes
    R->>V: add credit up to INPUT WINDOW
```

## Versioning: one number, nine stories

`PROTOCOL` is 11 (`crates/kiri-proto/src/lib.rs:61`). The guest sends it in `Hello`. The host compares it for equality and refuses a mismatch with a message that tells the user to reopen Kiri (`crates/kiri/src/guest.rs:244-250`). The agent ships in the same install, so another version means the files changed under a running program. The table below records what would break if that check were removed.

The file records nothing for versions 1 and 2. From 3, the comment on `PROTOCOL` records the reason for each number:

| Version | Change | Failure with an older peer |
|---|---|---|
| 3 | `InputConsumed` | The host waits for credit that never comes, so stdin blocks after `INPUT_WINDOW` bytes |
| 4 | `UsageQuery` | No positional reply; `Usage` arrives in a side slot, and an older agent's error is taken as the next reply |
| 5 | `RunSpec::seccomp` | The older agent ignores the container's own filter and runs the default one |
| 6 | `Started::starting` and `AwaitStart` | An older host reads a start still filling a volume as started, and lets an exec in early |
| 7 | `CancelStart` | No reply; the older agent's error is taken as the next request's reply |
| 8 | `DnsRename` | No reply; same confusion as version 7 |
| 9 | `Limits::swap_max` | The older agent reads the limits structure one field short |
| 10 | Payload on `MemoryPressure`: MemAvailable and Pressure Stall Information (PSI) full avg10 | The older agent sends a bare frame; decode rejects it as truncated |
| 11 | `SetEgressRoutes` | No reply, sent every boot; the older agent's error is taken as the next reply |

**Aha:** The hardest version change is not a new field. It is a new message with no reply. Requests block until a reply arrives, and replies are matched by position, not by a request identifier. An old guest answers an unknown frame with an `Error`. That error is not a reply to the no-reply frame, so the reader hands it to the oldest waiting caller, usually the *next* request. One version skew turns a rename into a failed status query. The source says:

> 4 added `UsageQuery`, which has no reply: an older agent's "unexpected" error would be taken as the reply to the next request. (`crates/kiri-proto/src/lib.rs:43-46`)

`SetEgressRoutes` is the sharpest case: a guest one version behind could not survive a single boot.

`takes_no_reply` covers exactly two kinds: `DnsRename` and `SetEgressRoutes`. Both are no-reply frames whose body can still fail to decode at the same version: `DnsRename` has semantic bounds (the IPv6 length and the name count), and an egress list can be malformed. The agent drops such a frame instead of answering it, because an `Error` would enter the reply stream (`crates/kiri-init/src/linux/agent.rs:964-969`). `CancelStart` is also no-reply but is not in the set, so an undecodable `CancelStart` does get an `Error` (`crates/kiri-proto/src/lib.rs:975-977`). The `Hello` check stops version skew at connect; this guard covers a bad frame within one version.

Tests pin each version, such as `the_protocol_version_covers_set_egress_routes` (`crates/kiri-proto/src/lib.rs:1833-1998`).

## The name limit on a rename

`MAX_DNS_NAMES` is 256 (`crates/kiri-proto/src/lib.rs:64`). A `DnsRename` carries one container's names on one bridge: its name, aliases and hostname. The decoder checks both bounds first:

```rust
// crates/kiri-proto/src/lib.rs:1601
// The address is empty or a whole IPv6 address, and the list is
// bounded, so the guest never reads a half address or a frame of
// endless names.
if !(ip6.is_empty() || ip6.len() == 16) || names.len() > MAX_DNS_NAMES {
    return Err(DecodeError::Truncated);
}
```

It is a decode-time bound, not a Docker policy: it stops an unbounded loop and makes the Internet Protocol version 6 (IPv6) field 16 bytes or absent.

The wire fields are `str id`; `str bridge`; `[u8;4] ip`, always present; `bytes ip6`, empty or 16 bytes; `u8 v4`; and `StrList names` (`crates/kiri-proto/src/lib.rs:232`, `1594-1608`). `v4` says the network has IPv4 addresses, so the guest writes an A record only then. On an IPv6-only network `ip` is still the container's key, but no IPv4 address exists for it.

## VmLink: the host side of the connection

`VmLink` owns the daemon transport (`crates/kiri/src/daemon/vmlink.rs:79-93`). It holds the channel, a layer-digest cache, the VM and a vsock connector:

```rust
// crates/kiri/src/daemon/vmlink.rs:79
pub struct VmLink {
    rpc: Channel,
    layers: Mutex<std::collections::HashSet<String>>,
    _vm: Mutex<Vm>,
    connector: kiri_vmm::Connector,
    #[cfg(target_os = "linux")]
    agent_dir: std::path::PathBuf,
}
```

`Channel` splits the stream: writers share one mutex, and `kiri-vm-reader` owns the read side (`crates/kiri/src/daemon/vmlink.rs:372`).

```mermaid
sequenceDiagram
    participant T as caller thread
    participant W as Writer
    participant Q as pending queue
    participant G as guest agent
    participant R as reader thread
    participant E as engine
    T->>Q: push reply slot
    T->>W: encode and write under writer lock
    W->>G: one frame
    G->>R: one reply frame
    R->>Q: pop oldest slot
    Q->>T: Reply
    G->>R: Output or Exited frame
    R->>E: Event callback
```

Correlation is positional: `call_with` encodes, checks the size, and pushes a reply slot **before** it writes, so a reply cannot arrive before its slot (`crates/kiri/src/daemon/vmlink.rs:476-495`). The reader sorts frames into three buckets: events call `on_event`, side values update slots, replies go to the oldest waiter:

```rust
// crates/kiri/src/daemon/vmlink.rs:376
let reply = match msg {
    Ok(Msg::Output { id, stream, data }) => {
        on_event(Event::Output { id, stream, data });
        continue;
    }
    Ok(Msg::Usage(lines)) => { /* store for VmLink::usage */ continue; }
    Ok(Msg::Exited(e)) => {
        wins.close(e.id);
        on_event(Event::Exited { id: e.id, code: e.code, oom: e.oom_killed });
        continue;
    }
    Ok(Msg::InputConsumed { id, bytes }) => {
        wins.add(id, bytes as usize);
        continue;
    }
    Ok(Msg::Started { pid, starting, .. }) => Reply::Started(pid, starting),
    // ...
    Ok(other) => Reply::Error(format!("unexpected message from guest: {other:?}")),
    Err(e) => Reply::Error(format!("bad frame from guest: {e:?}")),
};
```

An unexpected or bad frame does not crash the link: it becomes an error reply for the oldest caller, whose call returns `io::Error`. Recovery means failing that call and keeping the stream.

Two send paths exist. `call` and `call_long` push a reply slot before writing; `send` takes the same writer lock but pushes no slot, which is how every "No reply" kind goes out (`crates/kiri/src/daemon/vmlink.rs:530-538`). `Channel` owns the pending queue, stdin windows, usage slot and lost flag (`crates/kiri/src/daemon/vmlink.rs:104-120`). `Usage` is stored in that slot, so the catalogue calls it a side value. `Reply` has one variant per reply frame, listed with its payload above.

`Usage` is the answer, but not a FIFO reply: the version comment calls `UsageQuery` "no reply" because it takes no reply slot. `VmLink::usage` records the current slot count, sends `UsageQuery` with `send` (no slot), then waits on the slot's condition variable until the count changes or `wait` passes; the reader increments the count and stores the lines on `Msg::Usage` (`crates/kiri/src/daemon/vmlink.rs:383-389`, `604-610`). The caller blocks, but not on the pending queue.

Fast calls wait 30 seconds, long calls 600 (`crates/kiri/src/daemon/vmlink.rs:75-77`). A fast call can queue behind a long one because the guest answers requests in order. If its own 30 s expires while a long call is in flight and the 600 s budget has not passed, it waits until that budget instead (`crates/kiri/src/daemon/vmlink.rs:504-512`). The order rule covers replies only: `Output`, `Exited`, `InputConsumed` and `MemoryPressure` are unsolicited frames that the reader consumes without a reply slot, so they can arrive during any call. On a timeout, `disconnect` shuts the socket: the positional queue cannot be repaired once a slot is abandoned (`crates/kiri/src/daemon/vmlink.rs:513-516`).

`Event` is the link's event type:

```rust
// crates/kiri/src/daemon/vmlink.rs:64
pub enum Event<'a> {
    Output { id: &'a str, stream: Stream, data: &'a [u8] },
    Exited { id: &'a str, code: i32, oom: bool },
    Pressure { mem_available_kib: u64, mem_stall: u64 },
    Lost,
}
```

`Event::GuestConnected`, used by the boot client, is a different type: a `kiri_vmm::Event` from the VM (`crates/kiri/src/guest.rs:216-218`).

## When the socket closes

A frame that was read but does not decode is survivable: `decode` errors, the reader answers the oldest caller, and the stream keeps its position. A failed `read_frame` is fatal because the stream position is unknown; `TooLarge` is a `read_frame` failure, not a decode error, so an over-limit frame ends the connection. The reader loop ends on the first failed `read_frame`. Before it exits it publishes loss in a fixed order (`crates/kiri/src/daemon/vmlink.rs:432-439`): `wins.lose()` clears stdin credit and sets the lost flag, it drains `pending` with `Reply::Error("the VM stopped")`, it calls `on_event(Event::Lost)`, then `wins.finish_loss()`. A retry, a caller repeating the request after a loss, must not borrow the dead link during exit accounting, so `is_lost` waits for the end and `is_disconnected` only reads the flag (`crates/kiri/src/daemon/vmlink.rs:323-329`, `541-549`).

The engine handles `Event::Lost` as a mass exit (`crates/kiri/src/daemon/engine.rs:3370`). Every running container becomes exited with code 255 and `vm_stopped` set; its port forwards, published ports relayed to the host, close, and its addresses are released. If the VM crashed rather than stopping on request, and the restart policy says the container comes back, the engine marks it `restart_pending`, and a later start brings it back. The engine's VM accessor, `vm_inner`, sees the lost link on its next call and boots a fresh VM (`crates/kiri/src/daemon/engine.rs:2061-2067`).

## The host-side boot client

`crates/kiri/src/guest.rs` is the host-side, single-threaded boot client; its peer is the guest agent. `Guest` keeps the VM, the socket, and reused `frame` and `out` buffers (`crates/kiri/src/guest.rs:128-138`).

`Guest::start` waits for `Event::GuestConnected`, reads `Hello`, checks the protocol, and sends `SetTime` because the guest has no real-time source (`crates/kiri/src/guest.rs:238-256`). The VM config passes `agent_port: HOST_PORT` (`crates/kiri/src/guest.rs:163`, `199`).

Guest assets live under `guest_dir()`: `Image` on Apple silicon or `bzImage` on Intel, and `initramfs.cpio` (`crates/kiri/src/guest.rs:479-527`). On a Linux host the initrd is `kiri-init` (`crates/kiri/src/guest.rs:410-415`). The Mac's folders are shared under the tag `kiri-mac`; the guest mounts that tag at `/mnt/mac`, and only `Users`, `Volumes` and `private` are in it (`crates/kiri/src/guest.rs:18-33`), because sharing `/` would put the whole disk behind the mount (`crates/kiri/src/guest.rs:535-550`).

## The data disk on the host

The VM's writable state lives in `<data_dir>/vm/data.img`. On first use `data_disk` copies the template, the empty 64 GiB disk image, or unpacks the shipped sparse tarball `data.img.tgz`, whose holes `tar` recreates, then grows the file (`crates/kiri/src/guest.rs:420-451`); `guest/disk.rs` decides the size.

`DEFAULT_GB`, the template size, is 64; `MAX_UI_GB`, the Settings slider ceiling, is 1024 (`crates/kiri/src/guest/disk.rs:9-11`). `size_bytes` rejects zero and values above `i64::MAX` (`crates/kiri/src/guest/disk.rs:23-30`). `KIRI_DISK_GB` wins over `disk_gb`, the size stored in `vm.json`; an invalid value fails. `effective_gb` is the size reported to Settings and never shrinks below the current file. `grow` extends with `set_len`, which creates holes, and never shrinks (`crates/kiri/src/guest/disk.rs:110-124`). The guest grows the ext4 file system, the Linux disk format on the image, at the next boot; Settings uses `DiskUsageQuery` and `TrimDisk`.

## One Run, byte by byte

Take a container `c1` with one layer, arguments `echo hi`, working directory `/`, hostname `c1`, default limits and nothing else. `vmlink.run` opens the stdin window, then calls `encode_run` (`crates/kiri/src/daemon/vmlink.rs:656-663`).

`encode_run` writes the fields in order, seccomp last. The body is 154 bytes, so `len` is 156 and the frame is 160 bytes. Offsets are from the frame start:

```
off  bytes                                      field
0    9C 00 00 00  0C 00                         len 156, kind 12
6    02 00 00 00  63 31                         id "c1"
12   01 00 00 00                                layers, 1 entry
16   0A 00 00 00  73 68 61 32 35 36 3A 74 6F 70  "sha256:top"
30   02 00 00 00                                argv, 2 entries
34   04 00 00 00  65 63 68 6F                    "echo"
42   02 00 00 00  68 69                          "hi"
48   00 00 00 00                                env, 0 entries
52   01 00 00 00  2F                            cwd "/"
57   00 00 00 00                                user ""
61   02 00 00 00  63 31                         hostname "c1"
67   00 00 00 00                                flags 0
71   00 00 00 00                                bridge ""
75   00 00 00 00  00  00 00 00 00               ip 4, prefix 1, gateway 4
84   00 00 00 00                                extra hosts, 0
88   00 00 00 00                                DNS names, 0
92   00 00 00 00                                mounts, 0
96   00 00 00 00  00 00 00 00  00 00 00 00  00 00 00 00  memory_max, cpu_quota
112  00 00 00 00  00 00 00 00  00 00 00 00              cpu_period, cpu_weight, pids_max
124  00 00 00 00  00 00 00 00                          shm_size
132  FF FF FF FF FF FF FF FF                    swap_max = NO_LIMIT
140  00 00 00 00 00 00 00 00                    caps 0
148  00 00 00 00                                network options, 0
152  00 00 00 00                                container options, 0
156  00 00 00 00                                seccomp, empty
```

Every byte is accounted for: 6 header + 6 id + 18 layers + 18 argv + 4 env + 5 cwd + 4 user + 6 hostname + 4 flags + 4 bridge + 9 address block + 4 extra hosts + 4 DNS names + 4 mounts + 44 limits + 8 caps + 4 network options + 4 options + 4 seccomp = 160.

The address block sits in the network section, right after the bridge; it is not one of the trailing fields. The trailing fields are the network options, the container options and seccomp, in that order. The only non-zero limit is `swap_max`, `FF FF FF FF FF FF FF FF` (`NO_LIMIT`); every other limit is zero, which means no limit, but for `swap_max` zero would mean no swap.

The guest `decode` matches kind 12 and rebuilds the borrowed `RunSpec`. The trailing network options, container options and seccomp are read only if bytes remain, so an older daemon's frame still decodes (`crates/kiri-proto/src/lib.rs:1518-1526`).

State moves through four frames:

| Step | Direction | Frame | `VmLink` state | Engine state |
|---|---|---|---|---|
| 1 | H | `Run`, 160 bytes | 4 MiB credit for `c1`; one reply slot | start waits on `run` |
| 2 | G | `Started`, pid 421 | slot resolves as `Reply::Started(421, false)` | container marked running |
| 3 | G | `Output`, stream 1, `hi\n` | `Event::Output` | bytes appended to the log |
| 4 | G | `Exited`, code 0 | window closed; `Event::Exited` | exit status recorded |

`Started` is 16 bytes, `Output` 20, `Exited` 33; pid 421 is `A5 01 00 00`:

```
0C 00 00 00  0D 00  02 00 00 00 63 31  A5 01 00 00
10 00 00 00  0E 00  02 00 00 00 63 31  01  03 00 00 00 68 69 0A
1D 00 00 00  0F 00  02 00 00 00 63 31  00 00 00 00
80 4F 12 00 00 00 00 00  C0 C6 2D 00 00 00 00 00  00
```

The last block is `Exited` with code 0, setup 1,200,000 ns, run 3,000,000 ns and no memory kill. In the `Output` line, `01` is the stream and `03 00 00 00` is the data length. `Started` has no `starting` byte because the value is false.

`Started.starting` is true when the process runs but its root file system is not in place yet, because a new volume is still being filled; it is always false for an exec and from older agents (`crates/kiri-proto/src/lib.rs:93-100`). The host then asks `AwaitStart` with a backoff of 0, 1, 2, 4, 8 and 16 ms, then every 25 ms. The agent answers `Started` again, with `starting` false once the root is in place, or `Error` when the container is not running; an error fails the start (`crates/kiri/src/daemon/vmlink.rs:1035-1047`). If the stop flag is set at any ask, the host sends `CancelStart` once, before that `AwaitStart`, and does not repeat it (`crates/kiri/src/daemon/vmlink.rs:669-677`). A child still making its root, which has not begun filling a volume, is killed at once and its start fails; one filling a volume is killed when the fill ends; nothing happens if the root is in place (`crates/kiri-proto/src/lib.rs:101-106`).

## Source map

| Source | Lines | What it defines |
|---|---|---|
| `crates/kiri-proto/src/lib.rs` | 19-64 | ports and protocol constants |
| `crates/kiri/src/daemon/vmlink.rs` | 22-120 | `Reply`, `Event`, `VmLink`, `Channel` |
| `crates/kiri/src/guest/disk.rs` | 9-124 | disk size and sparse grow |

## What to read next

- [07-vm-boot.md](07-vm-boot.md) covers the VM and vsock, and produces `Event::GuestConnected`.
- [README.md](README.md) returns to the index.
