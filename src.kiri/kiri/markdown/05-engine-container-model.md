---
title: Engine and Container Model
---

# Engine and Container Model

The `Engine` is the daemon's memory of every container. It holds each record, the
Virtual Machine (VM) link, the networks, the volumes and the memory target. It is
also the only place where a container changes state. Every change happens under
one state mutex, then one condition variable (`changed`) wakes every waiter. The
engine then writes `containers.json` with a whole-file atomic replace, except for
containers made with `--rm` (remove on exit). This chapter follows one record
through its fields, locks and file, and ends with that trace.

## The Engine struct and its shared Arc

`Engine::boot` builds the struct inside an `Arc`:

```rust
pub fn boot(store: Store) -> io::Result<Arc<Engine>>
```

`crates/kiri/src/daemon/engine.rs:1884`

The daemon clones that `Arc` for each connection. `accept` captures
`engine.clone()`, and each thread calls `api::serve(conn, engine.clone(), ...)`
(`crates/kiri/src/daemon/mod.rs:456-476`). Background loops hold a `Weak`
through `me`, so they never keep the engine alive.

### Types used in this chapter

| Type | What it is |
|---|---|
| `VmLink`, `Event` | The guest link and its `Output`, `Exited`, `Pressure`, `Lost` messages (`vmlink.rs:64-97`) |
| `Forwards`, `Stream` | A port forward that closes on drop; `Stdout = 1`, `Stderr = 2` (`ports.rs:484-495`, `kiri-proto/src/lib.rs:734-738`) |
| `Log` | The append-only log and its followers (`logfile.rs:192-213`) |
| `Damage`, `Health`, `HealthRun`, `Saved`, `SavedRef` | Short-list state; health; disk records (`engine.rs:1413-1421`, `1553-1558`, `1219-1317`, `health.rs:162-168`) |
| `ensure_layers`, `SHUTTING_DOWN`, `keeps_everything`, `keep_damaged_copy` | Layer send; shutdown flag; damage guards (`engine.rs:3843-3849`, `1605-1606`, `2035-2037`, `3089-3111`) |

`StartGate` is the per-container start latch. Its fields are a shut flag, the
condition variable that opens it, a cancel flag and the cancel reason:

```rust
#[derive(Debug, Default)]
struct StartGate {
    shut: Mutex<bool>,
    opened: Condvar,
    cancel: std::sync::atomic::AtomicBool,
    cancel_by: std::sync::atomic::AtomicU8,
}
```

`crates/kiri/src/daemon/engine.rs:963-973` (comments removed)

The Engine's fields:

| Field | Type | What it guards or holds |
|---|---|---|
| `volumes`, `link`, `waking` | `Mutex<Volumes>`, `Mutex<Option<Arc<VmLink>>>`, `Mutex<()>` | Volumes; the awake VM; boot and retirement |
| `last_activity`, `sleeping`, `stopped` | `AtomicU64`, `AtomicBool`, `AtomicBool` | Request time; VM sleep; Kiri Stop |
| `store` | `Store` | Image store and state root |
| `networks` | `Mutex<Networks>` | Docker networks |
| `state`, `changed` | `Mutex<State>`, `Condvar` | Containers; wake every waiter |
| `layers` | `Mutex<()>` | Stops duplicate layer sends |
| `records` | `PathBuf` | `containers.json` |
| `saving` | `Mutex<()>` | Orders record writes |
| `syncer`, `syncer_syncs` | `Mutex<Option<Sender<()>>>`, `Arc<AtomicU64>` | Disk sync thread and its count |
| `records_damage`, `on_disk`, `pending_copy` | `Mutex<Damage>`, `Mutex<Option<(usize, u64)>>`, `Mutex<Option<Vec<u8>>>` | Damage state and known file |
| `me` | `OnceLock<Weak<Engine>>` | Weak self |
| `held_restarts` | `Mutex<Vec<String>>` | Restarts held for Start |
| `power`, `parking` | `Mutex<()>`, `AtomicBool` | Stop against Start; sleep stop |
| `ceiling`, `memory_min` | `AtomicU64`, `AtomicU64` | Memory cap and floor |
| `cpus`, `disk_gb`, `swap_mib`, `shared_nat` | `AtomicUsize`, `AtomicU64`, `AtomicU64`, `AtomicBool` | VM CPU count, disk Gibibyte (GiB), swap Mebibyte (MiB), network translator |
| `balloon_enabled` | `AtomicBool` | Balloon adjusts memory |
| `pressure_events`, `memory_target` | `AtomicU64`, `Mutex<u64>` | Pressure count; balloon target |
| `memory_used`, `mem_available_kib`, `memory_stall`, `oom_kills` | `AtomicU64` | Guest use, `MemAvailable`, Pressure Stall Information (PSI), memory kills |
| `cpu_permyriad` | `AtomicU32` | VM busy share |
| `events` | `Mutex<Events>` | Recent events and listeners |
| `stopping_ops` | `Mutex<HashMap<String, String>>` | The operation that asked for a stop |
| `k8s_lb`, `k8s_routes`, `k8s_fwd` | three `Mutex` maps | Kubernetes forwards and routes |
| `image_labels` | `Mutex<HashMap<String, serde_json::Value>>` | Cached image labels |
| `uplink` | `Mutex<serde_json::Value>` | Uplink status |
| `volume_sizes_cache` | `Mutex<VolumeSizesCache>` | Volume byte sizes |

`crates/kiri/src/daemon/engine.rs:1634-1758`

`State` holds `containers`, `execs`, `removed`, `health`, `pinned_layers` and
the VM recovery fields (`crates/kiri/src/daemon/engine.rs:1560-1580`).

`removed` is bounded at 1024 by `note_removed`, so `docker run --rm` can still
learn the exit code of a container that is gone
(`crates/kiri/src/daemon/engine.rs:6474-6481`).

## Container, Spec, Status, ExecConfig and RestartPolicy

`Container` holds the record and the live state.

```rust
#[derive(Debug)]
pub struct Container {
    /// Serializes start with stop/kill/remove through guest creation.
    lifecycle: Arc<Mutex<u64>>,
    /// Orders the changes to the container's DNS names in the guest.
    names_sync: Arc<Mutex<()>>,
    /// See `StartGate`.
    start_gate: Arc<StartGate>,
    pub id: String,
    pub name: String,
    pub spec: Spec,
    pub layers: Vec<String>,
    pub created: SystemTime,
    pub status: Status,
    pub started: Option<SystemTime>,
    pub finished: Option<SystemTime>,
    pub exit_code: i32,
    pub oom_killed: bool,
    pub vm_stopped: bool,
    pub stopped_by_user: bool,
    pub restart_count: u32,
    restart_pending: bool,
    exits: u64,
    size: Option<(u16, u16)>,
    pub ip: Option<[u8; 4]>,
    pub pid: u32,
    pub forwards: Option<super::ports::Forwards>,
    pub paused: bool,
    pub extra_ips: Vec<(String, [u8; 4])>,
    pub first_if: Option<u32>,
    pub extra_ifs: Vec<(String, u32)>,
    pub ip6: Option<[u8; 16]>,
    pub extra_ip6s: Vec<(String, [u8; 16])>,
    live: bool,
    early_input: Vec<u8>,
    early_close: bool,
    start_owed: bool,
    log: Arc<Mutex<super::logfile::Log>>,
    attached: Vec<Sender<(Stream, Vec<u8>)>>,
}
```

`crates/kiri/src/daemon/engine.rs:1073-1143`

| Field | Type | Purpose |
|---|---|---|
| `lifecycle` | `Arc<Mutex<u64>>` | Orders start with stop, kill, remove and rename; holds a generation |
| `names_sync` | `Arc<Mutex<()>>` | Orders Domain Name System (DNS) name changes |
| `start_gate` | `Arc<StartGate>` | Shut during a start; exec, copy and pause wait |
| `id`, `name` | `String` | 64 hexadecimal characters; unique Docker name |
| `spec`, `layers` | `Spec`, `Vec<String>` | Create input; reversed layer digests |
| `created`, `status` | `SystemTime`, `Status` | Creation time; `created`, `running` or `exited` |
| `started`, `finished` | `Option<SystemTime>` | Bounds of the last run |
| `exit_code`, `oom_killed`, `vm_stopped` | `i32`, `bool`, `bool` | Last code; memory kill; VM or engine stop (code 255) |
| `stopped_by_user`, `restart_count`, `restart_pending` | `bool`, `u32`, `bool` | User stop, backoff count, pending policy restart |
| `exits`, `size` | `u64`, `Option<(u16, u16)>` | Exit count; terminal size before the process |
| `ip`, `pid`, `forwards` | `Option<[u8; 4]>`, `u32`, `Option<Forwards>` | First-bridge address; guest process; published ports |
| `paused`, `live` | `bool`, `bool` | Frozen; the guest has the process |
| `extra_ips`, `first_if`, `extra_ifs` | `Vec<(String, [u8; 4])>`, `Option<u32>`, `Vec<(String, u32)>` | Extra addresses and interface numbers |
| `ip6`, `extra_ip6s` | `Option<[u8; 16]>`, `Vec<(String, [u8; 16])>` | IPv6 addresses |
| `early_input`, `early_close`, `start_owed` | `Vec<u8>`, `bool`, `bool` | Input before the process; `start` event owed |
| `log`, `attached` | `Arc<Mutex<Log>>`, `Vec<Sender<(Stream, Vec<u8>)>>` | Output and attach streams |

`Status` has exactly three stored values, written to disk in lower case:

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum Status {
    Created,
    Running,
    Exited,
}

impl Status {
    pub fn as_str(self) -> &'static str {
        match self {
            Status::Created => "created",
            Status::Running => "running",
            Status::Exited => "exited",
        }
    }
}
```

`crates/kiri/src/daemon/engine.rs:565-581`

`paused` is not a `Status`. The Application Programming Interface (API) reports
it with this helper:

```rust
fn state_word(c: &Container) -> &'static str {
    if c.paused { "paused" } else { c.status.as_str() }
}
```

`crates/kiri/src/daemon/api.rs:3569-3572`

`state_word` reports `paused` whenever the flag is set. `pause` sets it only
after it confirms `Running` and freezes the guest (`engine.rs:5439-5449`); the
exit and VM-loss paths clear it (`3256`, `3386`). It is a frozen flag, not a
fourth status.

`RestartPolicy` keeps the Docker name and retry limit:

```rust
#[derive(Debug, Clone, Default, PartialEq, Eq, Serialize, Deserialize)]
pub struct RestartPolicy {
    /// `no`, `always`, `unless-stopped` or `on-failure`.
    pub name: String,
    pub max_retries: u32,
}
```

`crates/kiri/src/daemon/engine.rs:583-588`

`Spec` starts at `crates/kiri/src/daemon/engine.rs:590`. It holds the image and
command, lifecycle flags, network settings and addresses, mounts and volumes,
security options, `limits`, `healthcheck`, `shell`, `log_config`, `labels` and
`wsl_distro`.

`ExecConfig` holds `console_size`, `argv`, `env`, `cwd`, `user`, `tty`, `stdin`,
`privileged` and `internal` (`crates/kiri/src/daemon/engine.rs:1164-1178`).

## The container state machine

The engine stores three statuses. `paused` sits on top of `running`.
`stopped`, `removing` and `dead` are not stored status strings; clients parse
`created`, `running`, `paused` and `exited`. "Removing" is an interval, not a
state: an exited `--rm` container stays `Exited` until its record drops, and a
start then fails with `container is being removed` (`engine.rs:4064`).

```mermaid
stateDiagram-v2
    [*] --> created: create
    created --> running: start
    running --> paused: pause
    paused --> running: unpause
    running --> exited: process exits
    exited --> running: start or restart policy
    running --> removing: auto remove exit
    exited --> removing: rm or auto remove
    removing --> [*]
    exited --> [*]: rm
    created --> [*]: rm
```

`create` inserts `Created` (`engine.rs:3917-3955`), `start_on_vm` sets
`Running` (`4077`), `pause` sets `c.paused` (`5446-5449`), the exit arm sets
`Exited` (`3238-3257`), and `remove` deletes the record (`5928`). An `--rm` exit
removes the record and calls `note_removed` (`3284-3291`). A VM loss moves every
`Running` container to `Exited` with code 255 and `vm_stopped = true`
(`3388-3393`).

## From start to start_on_vm

Three functions make a start. `start` (`engine.rs:3982`) calls `start_inner`
(`3986`) with a reason, and `start_inner` calls `start_on_vm` (`4037`) once it
has a VM.

`Start` names why a start happens:

```rust
#[derive(Clone, Copy, PartialEq, Eq)]
enum Start {
    User,
    Restart,
    DaemonRestart,
    /// Held by Stop, or by a VM that did not boot: Start or `retry_held`.
    Held,
    VmRecovery,
}
```

`crates/kiri/src/daemon/engine.rs:555-563`

`start_inner` takes the container's lifecycle lock and reads its generation.
It drops the lock while it gets a VM, then takes it again and compares the
generation. A stop, kill or remove in that window bumps the value, so the start
knows it was overtaken:

```rust
let prepared = self.vm_inner(reason == Start::VmRecovery);
let starting = lifecycle.lock().unwrap_or_else(|e| e.into_inner());
if *starting != generation {
    // Removed meanwhile: "No such container", as on Docker.
    self.resolve(key)?;
    return Err(Error::Conflict("container start was canceled".into()));
}
```

`crates/kiri/src/daemon/engine.rs:4013-4019`

The bumps are the `wrapping_add(1)` in `stop` (`5728`), `kill` (`5859`, `5871`)
and `remove` (`5925`).

`start_on_vm`, under the state lock, sets `Running`, sets `started`, clears
`oom_killed` and `vm_stopped`, and replaces the gate with a new shut one through
`begin_start` (`crates/kiri/src/daemon/engine.rs:4077-4097`). Exec, copy and
pause wait on that gate. `wait_for_start` reads the gate and calls `wait()`
with no lock held; `copy` also waits for the gates of earlier starts that share
a volume; `exec_start` calls `wait_for_start` before it sends the exec
(`crates/kiri/src/daemon/engine.rs:4934-4940`, `4943-4965`, `6166`).

## Lifecycle operations and their locks

Four locks shape a call. `lifecycle` orders start against stop, kill, remove and
rename; `StartGate` holds exec, copy and pause until a start ends; `state`
covers the record; `saving` is taken before `state`; never take `saving` while
holding `state`.

| Operation | Guest message | What it waits for |
|---|---|---|
| `create` | Missing image layers through `ensure_layers` | Layer transfer; may boot the VM |
| `start` | `Run` with layers, arguments, limits, caps, mounts, seccomp, network options | The start answer and first Process Identifier (PID) |
| `stop` | Stop signal, default `SIGTERM` | `Running` to end, up to the timeout; then `SIGKILL` and 10 s more |
| `kill` | The requested signal | For `SIGKILL`, the exit record, up to 10 s |
| `restart` | A stop, then a start | The exit record through `wait(id, "not-running")` |
| `pause` / `unpause` | `freeze` | The guest answer |
| `remove` | `SIGKILL` first when forced | The exit record; then the writable layer removal |
| `rename` | `dns_rename` for each network | Nothing; a failure is logged |
| `update` | `vm.update` with `Limits::wire` | The guest answer |

`crates/kiri/src/daemon/engine.rs:3888-4467`, `5717-5976`, `5429-5489`,
`5606-5657`, `crates/kiri/src/daemon/api.rs:366-373`

`create` validates the name with Docker's rule `[a-zA-Z0-9][a-zA-Z0-9_.-]*`,
rejects a name in use, and makes a random name when none is given
(`crates/kiri/src/daemon/engine.rs:3899-3916`, `6562-6564`).

This `stop_as` excerpt follows the start wait, the user-stop mark and the
signal. Its signature is `fn stop_as(&self, key: &str, timeout: Duration, by_user: bool) -> Result<bool, Error>`,
so each `?` returns the full `Result`:

```rust
let deadline = std::time::Instant::now() + timeout;
let mut st = self.lock();
while st.containers.get(&id).is_some_and(|c| c.status == Status::Running) {
    let left = deadline.saturating_duration_since(std::time::Instant::now());
    if left.is_zero() {
        drop(st);
        if let Some(vm) = self.awake() {
            vm.kill(&id, libc::SIGKILL as u32)?;
        }
        ...
    }
    st = self.changed.wait_timeout(st, left).unwrap_or_else(|e| e.into_inner()).0;
}
```

`crates/kiri/src/daemon/engine.rs:5745-5772`, excerpt from `5717-5776`. The
omitted block waits 10 s for the exit.

`kill` also cancels a policy restart. If the container is not running but its
policy would bring it back, `SIGKILL` or `SIGTERM` marks the user stop, saves,
and returns success:

```rust
if !self.is_running(&id) {
    if (signal == libc::SIGKILL as u32 || signal == libc::SIGTERM as u32)
        && self.with(&id, recover_after_vm_loss)?
    {
        *killing = killing.wrapping_add(1);
        self.mark_stopped(&id);
        self.save();
        return Ok(());
    }
    ...
    return Err(Error::Conflict(format!("Container {} is not running", &id[..12])));
}
```

`crates/kiri/src/daemon/engine.rs:5855-5869`

`docker restart` is three calls in the API: `stop`, `wait(id, "not-running")`,
then `start` (`crates/kiri/src/daemon/api.rs:366-373`).

## Persistence: containers.json

The module comment gives the rule:

```rust
//! Container records are saved to `containers.json` on every change (except
//! `--rm` containers, which are gone by the time anyone could ask), so `docker
//! ps -a` survives a daemon restart. Every state change notifies one
//! condition variable, which is what `wait` blocks on.
```

`crates/kiri/src/daemon/engine.rs:1-6`

`save` holds the enforcement point. It takes `saving`, then `state`, snapshots
every container that is not `auto_remove`, and replaces the file:

```rust
fn save(&self) {
    let _one_writer = self.saving.lock().unwrap_or_else(|e| e.into_inner());
    ...
    let json = {
        let st = self.lock();
        let saved: Vec<SavedRef<'_>> = st
            .containers
            .values()
            .filter(|c| !c.spec.auto_remove)
            .map(|c| SavedRef::from_container(c, st.health.get(&c.id).map(|h| &h.health)))
            .collect();
        serde_json::to_vec(&saved)
    };
    let Ok(json) = json else { return };
    if let Err(e) = kiri_image::jsonfile::replace(&self.records, &json, kiri_image::jsonfile::Durable::Later) {
        crate::diag::error!("saving containers failed", error = e);
        return;
    }
    ...
}
```

`crates/kiri/src/daemon/engine.rs:3048-3087` (excerpt)

The lock order is visible in those two lines: `saving` at 3053, then `self.lock()`
at 3062. The `saving` comment states the rule: "Taken before the engine's state
lock, never while holding it" (`crates/kiri/src/daemon/engine.rs:1660-1662`).
Call sites keep it by dropping the state guard before they call `save`, as
`create` does at `3956-3958`.

Some call sites skip the call: `create` (`3896`, `3957`), exit (`3261`,
`3341`), `mark_stopped` (`6272`, `6278`), `start_on_vm` (`4464`), `remove`
(`5946`) and health (`7595`, `7607`). Those skips cannot change the result.

`jsonfile::replace` writes a temporary file in the same folder and renames it
over the old file, so a reader sees one list. `Durable::Later` skips the
sync (`3079-3081`). `save` sends `()` on `syncer`, or calls `sync_records`
itself when it is gone (`3082-3086`). The `kiri-sync` thread waits up to 100 ms
for another save (`SYNC_QUIET`) and no more than 1 s in all (`SYNC_AT_MOST`),
then calls `jsonfile::sync` once (`3152-3177`). Shutdown syncs last (`6337-6341`).

`Saved` and `SavedRef` hold `id`, `name`, `spec`, `layers`, `created_ns`,
`status`, `started_ns`, `finished_ns`, `exit_code`, `oom_killed`, `vm_stopped`,
`stopped_by_user`, `restart_count` and `health`
(`crates/kiri/src/daemon/engine.rs:1219-1317`). Times are Unix nanoseconds.

`load` rebuilds each container. A container that was `Running` when the daemon
stopped returns as `Exited`, with code 255, `vm_stopped = true`, and its health
record becomes `unhealthy`:

```rust
for s in saved {
    let was_running = s.status == Status::Running;
    let mut c = Container {
        ...
        status: if was_running { Status::Exited } else { s.status },
        exit_code: if was_running { 255 } else { s.exit_code },
        oom_killed: !was_running && s.oom_killed,
        vm_stopped: was_running || s.vm_stopped,
        ...
    };
    if let Some(mut health) = s.health {
        if was_running {
            health.status = super::health::UNHEALTHY.into();
        }
        st.health.insert(c.id.clone(), HealthRun { health, epoch: 0, monitoring: false });
    }
    if comes_back(&c) {
        c.restart_pending = true;
        restart.push(c.id.clone());
    }
    st.containers.insert(s.id, c);
}
```

`crates/kiri/src/daemon/engine.rs:2955-3006` (parts removed)

The `load` comment says containers that ran when the daemon stopped "are
recorded as exited, as Docker does without live restore"
(`crates/kiri/src/daemon/engine.rs:2942-2943`). The health comment adds that a
stopped monitor reads as unhealthy (`2993-2997`).

After load, joining or linked containers start later
(`crates/kiri/src/daemon/engine.rs:3018-3020`, `6447-6449`). Log folders of
unlisted containers are deleted only when the list is complete (`3007-3017`).

`read_records` salvages the leading records of a damaged file, keeps a
`.corrupt-*` copy, and replaces the file in one rename. A missing file is empty;
only an unreadable file is an error (`engine.rs:1492-1548`). While damage
remains, `keeps_everything` stops guess-based deletion (`2035-2037`).

## wait: one condition variable

`wait` holds the state lock and calls `changed.wait(st)` in a loop. It records
the exit count first, so `next-exit` can compare:

```rust
pub fn wait(&self, key: &str, condition: &str) -> Result<i32, Error> {
    let mut st = self.lock();
    let id = resolve(&st, key)?;
    let exits_before = st.containers.get(&id).map_or(0, |c| c.exits);
    loop {
        match st.containers.get(&id) {
            None => {
                let code = st.removed.iter().find(|(r, _)| *r == id).map_or(0, |(_, c)| *c);
                return Ok(code);
            }
            Some(c) => match condition {
                "removed" => {}
                "next-exit" if c.exits > exits_before => return Ok(c.exit_code),
                "next-exit" => {}
                _ if c.status != Status::Running => return Ok(c.exit_code),
                _ => {}
            },
        }
        st = self.changed.wait(st).unwrap_or_else(|e| e.into_inner());
    }
}
```

`crates/kiri/src/daemon/engine.rs:5108-5131`

`*r == id` compares two `String` values. Rust's `==` borrows both operands, so
`id` is not moved and the loop can use it again. Each wake rechecks the same
predicate, so a spurious wake is harmless.

One condition variable serves every container because the predicate is the
record and `changed` carries no data; `notify_all` wakes every waiter to
recheck.

`notify_all` runs on an exit, an exec exit, a VM loss, a removal, a pause, a
user stop and a health change (`crates/kiri/src/daemon/engine.rs:3212`, `3340`,
`3430`, `5455`, `5941`, `6277`, `7605`).

## One record end to end

This trace follows one container from create to reload.

1. **create.** Pins layers, takes `state`, inserts `Created`, drops the lock,
   saves unless the record is `--rm`, then emits `create`
   (`engine.rs:3888-3962`). Locks: `layers`, `state`, `saving`.
2. **start.** Takes `lifecycle`, sets `Running`, `started` and a shut
   `StartGate`, then drops `state` before `vm.run`. The PID returns under
   `state`. The gate opens when its `StartGuard` drops. Then `health_start` and
   `save` (`3982-4467`). `lifecycle` is held across the guest call.
3. **exit.** `on_event(Event::Exited)` takes `state`, sets `Exited`, the code
   and `finished`, releases addresses, clears `paused`, adds one to `exits`,
   drops the lock, emits `die`, calls `notify_all`, then saves if needed
   (`3195-3363`).
4. **wait.** A blocked waiter is inside `changed.wait(st)`. The `notify_all`
   wakes it, it sees `Exited`, and it returns the code (`5110-5131`).
5. **save.** Takes `saving`, then `state`, filters `auto_remove`, writes and
   renames the file, and signals `kiri-sync` (`3048-3087`).
6. **reload.** `boot` calls `load` and `read_records`. A record that was
   `Running` becomes `Exited` with code 255 and `vm_stopped = true`.
   `comes_back` may add it to the restart list, and
   `start_inner(Start::DaemonRestart)` starts it (`1884-1950`, `2942-3046`).

## Events

`emit` builds one JavaScript Object Notation (JSON) record, logs it, keeps it
for `--since`, and sends it to every listener:

```rust
pub fn emit(&self, typ: &str, action: &str, actor: &str, attributes: serde_json::Map<String, serde_json::Value>, legacy: Option<(&str, &str)>) {
    log_event(typ, action, actor, &attributes);
    let now = SystemTime::now().duration_since(UNIX_EPOCH).unwrap_or_default();
    let mut ev = serde_json::json!({
        "Type": typ, "Action": action,
        "Actor": {"ID": actor, "Attributes": attributes},
        "scope": "local", "time": now.as_secs(), "timeNano": now.as_nanos() as u64,
    });
    ...
    e.recent.push_back(ev.clone());
    while e.recent.len() > RECENT_EVENTS {
        e.recent.pop_front();
    }
    e.listeners.retain(|tx| !matches!(tx.try_send(ev.clone()), Err(std::sync::mpsc::TrySendError::Disconnected(_))));
}
```

`crates/kiri/src/daemon/engine.rs:4502-4526` (excerpt)

`RECENT_EVENTS` is 512 and `EVENT_QUEUE` is 256
(`crates/kiri/src/daemon/engine.rs:1814-1822`). `try_send` drops an event for a
full queue and drops a listener only when its receiver is gone, so a slow client
never blocks the engine.

`subscribe` returns a copy of the recent list and a new receiver
(`crates/kiri/src/daemon/engine.rs:4528-4534`). The handler replays matching
recent records, then loops on `recv_timeout` for 500 ms and checks `until` and
disconnection (`crates/kiri/src/daemon/ops.rs:781-821`).

| Action | Emitted by |
|---|---|
| `create` | `create` |
| `start` | `start_on_vm`, or an exit that overtook it |
| `die`, `destroy` | the exit arm |
| `stop`, `kill` | `stop`, `kill`, `stop_together` |
| `pause`, `unpause`, `rename`, `update` | their operations |
| `exec_create: cmd`, `exec_start: cmd`, `exec_die` | exec calls and exits |
| `health_status: status` | the health monitor |
| image and volume and network actions | their operations |

`crates/kiri/src/daemon/engine.rs:3960`, `4497`, `5459`, `5487`, `5587`,
`5602`, `5655`, `5737`, `5875`, `5926`, `6101`, `6207`, `7606`

## Restart policy

The names are `no`, `always`, `unless-stopped` and `on-failure`. The exit arm
decides:

```rust
let p = &c.spec.restart;
let wants = match p.name.as_str() {
    "always" | "unless-stopped" => !c.stopped_by_user,
    "on-failure" => code != 0 && !c.stopped_by_user && (p.max_retries == 0 || c.restart_count < p.max_retries),
    _ => false,
};
let engine_stop = SHUTTING_DOWN.load(std::sync::atomic::Ordering::SeqCst) || self.parking.load(std::sync::atomic::Ordering::SeqCst) || self.is_stopped();
if wants && !c.spec.auto_remove && !engine_stop {
    let backoff = restart_backoff(c.restart_count);
    c.restart_count = c.restart_count.saturating_add(1);
    c.restart_pending = true;
    restart_in = Some(backoff);
}
```

`crates/kiri/src/daemon/engine.rs:3262-3276`

The backoff code:

```rust
const RESTART_BASE: Duration = Duration::from_millis(100);
const RESTART_CAP: Duration = Duration::from_secs(60);

fn restart_backoff(attempt: u32) -> Duration {
    RESTART_BASE.saturating_mul(1 << attempt.min(10)).min(RESTART_CAP)
}
```

`crates/kiri/src/daemon/engine.rs:543-549`

Attempts 0 to 9 give 100 ms to 51.2 s; attempt 10 would give 102.4 s, so the
60 s cap binds from 10 on. `min(10)` keeps the shift safe. After the delay, a
`kiri-restart` thread checks again that the container is still `Exited`, not
user-stopped and not under a Kiri Stop, then calls
`start_inner(&id, Start::Restart)` (`3344-3362`).

`restart_count` resets on a user start. It rises with each policy start and each
VM-loss recovery (`crates/kiri/src/daemon/engine.rs:4088-4091`, `3403-3405`).

At daemon restart a different rule applies:

```rust
fn comes_back(c: &Container) -> bool {
    let policy = c.spec.restart.name.as_str();
    (policy == "always" || (policy == "unless-stopped" && !c.stopped_by_user)) && !c.spec.auto_remove
}
```

`crates/kiri/src/daemon/engine.rs:6437-6443`

`recover_after_vm_loss` also requires `vm_stopped` and `restart_pending`
(`crates/kiri/src/daemon/engine.rs:1872-1875`). The VM has its own backoff from
`vm_crashes`; a VM that ran `VM_STABLE` = 10 s resets the count
(`crates/kiri/src/daemon/engine.rs:551-553`, `3407-3415`).

## Health checks

A create merges the container's `Healthcheck` over the image's with
`health::merge`, and stores the result in `Spec.healthcheck`
(`crates/kiri/src/daemon/api.rs:3224`). A `--health-cmd` arrives as a
`CMD-SHELL` test that runs through the container's shell. Defaults come from
`health.rs`: `interval` 30 s, `timeout` 30 s, `start_period` 0,
`start_interval` 5 s, `retries` 3, five `Log` entries, and 4096 bytes of output
(`crates/kiri/src/daemon/health.rs:13-21`).

`Health` is serializable and has `status`, `failing_streak` and `log`
(`crates/kiri/src/daemon/health.rs:162-168`).
`HealthRun { health: Health, epoch: u64, monitoring: bool }` is not serialized.
`epoch` changes whenever the monitor must stop, so a monitor that sees a
different epoch quits (`crates/kiri/src/daemon/engine.rs:1553-1558`).

A start calls `health_start` only when `Healthcheck::probe` returns arguments.
`probe` accepts `CMD`, or `CMD-SHELL` with the container's shell or `/bin/sh -c`
(`crates/kiri/src/daemon/health.rs:89-105`). `health_start` sets `starting`,
clears `failing_streak`, closes any monitor and starts a new one
(`crates/kiri/src/daemon/engine.rs:7516-7531`).

The monitor uses `Health::next_wait`: `start_interval` while `starting` inside
`start_period`, `interval` otherwise (`crates/kiri/src/daemon/health.rs:202-205`).
It waits on `changed` with a timeout, so pause, exit or removal ends it early.
A probe is an exec with the container's directory and user and no terminal; on
timeout it is killed (`crates/kiri/src/daemon/engine.rs:7614-7662`).

`Health::record` keeps the last five results. A success sets `healthy` and clears
the streak. A failure inside the start period while `starting` does not count.
After `retries` failures the status becomes `unhealthy`
(`crates/kiri/src/daemon/health.rs:180-198`). A status change emits
`health_status: <status>` and saves unless the container is `--rm`
(`crates/kiri/src/daemon/engine.rs:7604-7610`).

`docker ps --filter health=` reads `health_statuses()`, which copies every
`Health` under the state lock (`crates/kiri/src/daemon/engine.rs:7511-7514`).
The filter compares the value to `h.status`, or to `none`
(`crates/kiri/src/daemon/api.rs:3401`). An unknown value is a bad request
(`crates/kiri/src/daemon/api.rs:3361-3364`).

## Memory management

| Constant | Value |
|---|---|
| `MEMORY_HEADROOM_MIN` | 512 MiB |
| `MEMORY_HEADROOM_MAX` | 2 GiB |
| `MEMORY_FLOOR_IDLE` | 256 MiB |
| `MEMORY_FLOOR_ACTIVE_MIN` | 1 GiB |
| `MEMORY_GROW` | 1 GiB |
| `MEMORY_SHRINK_STEP` | 128 MiB |
| `MEMORY_DEADBAND` | 64 MiB |
| `SHRINK_COOLDOWN` | 60 s |
| `WS_PEAK_DECAY_INTERVAL` | 5 s |
| `WS_PEAK_DECAY_STEP` | 64 MiB |

`crates/kiri/src/daemon/engine.rs:23-39`

The loop is the thread `kiri-balloon`. It sleeps 1 s per pass, reads guest
statistics, and calls `record_balloon_stats`, which calls
`BalloonState::next_target_at` and applies the answer
(`crates/kiri/src/daemon/engine.rs:3502-3527`, `3487-3490`):

```rust
fn next_target_at(
    &mut self,
    stats: &kiri_proto::Stats,
    used: u64,
    policy: BalloonPolicy,
    target: u64,
    pressure: bool,
    now: std::time::Instant,
) -> Option<u64>
```

`crates/kiri/src/daemon/engine.rs:191-199` (signature)

The excerpt is from `next_memory_target`, which takes a `MemorySample` and a
`BalloonPolicy` (`engine.rs:96-103`, `79-83`). In the sample below, `ceiling` is
the VM memory cap and `target` the balloon's setting. `headroom` is `(ceiling / 4).clamp(512 MiB, 2 GiB)`, and `floor` is the
idle or active floor. `u_live` is live non-available memory, `u_commit` is
bounded committed address space, and `ws_peak` is the working-set peak
(`engine.rs:59-140`).

The floor is `max(ceiling / 4, 1 GiB)` when active and 256 MiB when idle;
`memory_min` raises it (`crates/kiri/src/daemon/engine.rs:41-55`). A
pressure event calls `grow_memory`, which adds 1 GiB up to the ceiling
(`3529-3543`). The regular sample shrinks in steps and skips small changes:

```rust
let need = u_live.max(u_commit).max(sample.ws_peak);
let want = need.saturating_add(headroom).clamp(floor, ceiling);
...
let next = if want < target { want.max(target.saturating_sub(MEMORY_SHRINK_STEP)) } else { want };
(next.abs_diff(target) >= MEMORY_DEADBAND).then_some(next)
```

`crates/kiri/src/daemon/engine.rs:126-139`

```mermaid
flowchart TD
    A[Guest Stats sample each second] --> B[estimate used memory]
    B --> C[compute live need]
    B --> D[compute committed need]
    C --> E[need is the largest of live committed and ws peak]
    D --> E
    E --> F[want is need plus headroom]
    F --> G[clamp want between floor and ceiling]
    G --> H{next below target}
    H -->|yes| I[shrink by at most 128 MiB]
    H -->|no| J[grow at once]
    I --> K{difference is at least 64 MiB}
    J --> K
    K -->|yes| L[set the balloon target]
    K -->|no| M[leave the target]
    L --> N[hold ws peak 60 s then decay 64 MiB each 5 s]
    P[Guest pressure event] --> Q[grow target by 1 GiB up to ceiling]
    Q --> L
```

The working-set peak is the largest live need seen. The engine holds it for
`SHRINK_COOLDOWN` after any grow, pressure event or new peak. Then
`next_target_at` drops it by `WS_PEAK_DECAY_STEP` per elapsed
`WS_PEAK_DECAY_INTERVAL`, and stops at the current live need
(`crates/kiri/src/daemon/engine.rs:247-286`). The peak prevents two errors. A
short spike cannot be forgotten before the guest recovers its pages. A one-time
spike cannot pin memory for ever, because the hold ends and the value falls by
at most 64 MiB per 5 s.

Before a memory kill is logged, `fn relieve_memory(&self)` sets the target to
the ceiling; `classify_exit` calls it (`crates/kiri/src/daemon/engine.rs:3550`,
`3579`). A Linux host has no balloon, but still records the telemetry
(`crates/kiri/src/daemon/engine.rs:3493-3527`).

## The helper modules

### top.rs: ps without ps

The guest has no `ps`; it sends one line of fields per process. The default
arguments are `-ef` (`top.rs:255`). A line has 21 fields, `USER` to `CMD`
(`top.rs:65-87`). `check` validates before the guest is asked; `answer` returns
Docker's shape:

```rust
pub fn answer(ps_args: &str, lines: &[String]) -> Result<Value, Error> {
    ...
    Ok(json!({"Titles": titles, "Processes": procs}))
}
```

`crates/kiri/src/daemon/top.rs:488-539` (excerpt; it validates, finds the `PID`
title, and builds the rows)

The engine's `top` resolves the container, refuses a stopped one, and returns
guest lines (`crates/kiri/src/daemon/engine.rs:5501-5508`).

### logfile.rs: the stored output

Each container has `containers/<id>/container.log`. A record is a big-endian
length, a stream byte, a big-endian nanosecond time, the data, and the length
again:

```rust
fn encode(out: &mut Vec<u8>, stream: Stream, time: u64, data: &[u8]) {
    let len = (9 + data.len()) as u32;
    out.extend_from_slice(&len.to_be_bytes());
    out.push(stream as u8);
    out.extend_from_slice(&time.to_be_bytes());
    out.extend_from_slice(data);
    out.extend_from_slice(&len.to_be_bytes());
}
```

`crates/kiri/src/daemon/logfile.rs:174-181`

Defaults are 10 MiB per file, 3 files, 16 KiB per line, 32 KiB flush and 1 s
flush delay (`logfile.rs:40-50`). `Log::append` splits chunks into lines and
sends each to the followers (`272-305`). `--tail` walks records backwards
(`459-492`). An attached `--rm` container uses a 1 MiB ring (`260-265`).

### vmcpu.rs: how busy the VM is

On macOS the VM runs in Apple's Virtualization process. `cpu_ns` finds it and
reads user and system time with `proc_pid_rusage` (`vmcpu.rs:51-56`). Elsewhere
the VM is in this process, so it reads fields 14 and 15 of `/proc/self/stat`
(`75-87`). `start_cpu_meter` samples every 2 s into `cpu_permyriad`
(`engine.rs:3689-3708`).

### names.rs: random Docker names

The lists hold 34 adjectives and 34 names (`names.rs:3-14`). `random` takes 4
random bytes as `n`, uses `n % 34` for the adjective and `(n / 34) % 34` for the
name:

```rust
pub fn random() -> String {
    let r = super::engine::random_hex(4);
    let n = u32::from_str_radix(&r, 16).unwrap_or(0) as usize;
    format!("{}_{}", ADJECTIVES[n % ADJECTIVES.len()], NAMES[(n / ADJECTIVES.len()) % NAMES.len()])
}
```

`crates/kiri/src/daemon/names.rs:16-20`

It reaches all 1,156 pairs. The 32-bit range is not a multiple of 1,156, so
some pairs are slightly more likely.
`create` retries until the name is free, so a collision never fails a create
(`crates/kiri/src/daemon/engine.rs:3910-3915`).

### volumes.rs: the engine-facing types

The engine holds `Mutex<Volumes>`. A `Volume` is a name, a time, labels, an
anonymous flag and local driver options:

```rust
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Volume {
    pub name: String,
    pub created_ns: u64,
    #[serde(default)]
    pub labels: serde_json::Value,
    #[serde(default)]
    pub anonymous: bool,
    #[serde(default, skip_serializing_if = "BTreeMap::is_empty")]
    pub options: BTreeMap<String, String>,
}
```

`crates/kiri/src/daemon/volumes.rs:23-35`

`Volumes` holds a list and the `volumes.json` path (`volumes.rs:37-41`).
`ensure` creates and saves; `forget` removes and saves (`72-112`).
`volume_remove` refuses a volume any container uses, even with force
(`engine.rs:6019-6040`). `unshared` returns anonymous volumes no other container
uses (`6042-6050`).

## Aha: one condition variable, and never a record for --rm

**Aha:** Two decisions make this engine simple and safe. First, every state change
notifies one condition variable, and every waiter rechecks its predicate under
the one state mutex. All state sits in one map behind one lock, so no
per-container condition variable is needed. A stop, a wait, a kill, a health
monitor and a `docker restart` all block on `changed`.

Second, the engine never writes a `--rm` container. The rule is one flag,
`auto_remove`, and it has one enforcement point: the filter in `save`
(`crates/kiri/src/daemon/engine.rs:3066`). The module comment says: "Container records are saved to
`containers.json` on every change (except `--rm` containers, which are gone by
the time anyone could ask)" (`crates/kiri/src/daemon/engine.rs:3-4`).

A `--rm` container is gone before any client could ask. Its exit code survives
in the bounded `removed` deque for `wait?condition=removed`. Writing it would
risk a stale result: a crash between write and removal would load a container
that Docker says removes itself on exit. A missing record cannot come back. A
stale one can.

## Source map

| Source | What it holds |
|---|---|
| `engine.rs:1-6`, `23-331` | Module thesis; memory policy |
| `engine.rs:543-588`, `963-973` | Backoff, `Start`, `Status`, `RestartPolicy`; `StartGate` |
| `engine.rs:1073-1143`, `1219-1329` | `Container`; records |
| `engine.rs:1492-1580`, `1634-1758`, `1884-1950` | Reads, state types, `Engine`, `boot` |
| `engine.rs:2942-3177` | `load`, `save`, syncer |
| `engine.rs:3982-4468`, `4502-4547` | Start path; events |
| `engine.rs:5108-5131`, `5717-5976` | `wait`; `stop`, `kill`, `remove` |
| `engine.rs:6437-6443`, `7395-7662`; helper modules | `comes_back`; health; `top`, `logfile`, `vmcpu`, `names`, `volumes`, `health` |
| `api.rs:3361-3401`, `3569-3572`, `366-373`; `ops.rs:781-821` | Health filter, state word, restart, `/events` |
| `mod.rs:456-476`; `crates/kiri-image/src/jsonfile.rs:57-77` | Shared `Arc`; atomic replace |

## What to read next

- [04-docker-engine-api.md](04-docker-engine-api.md) turns these calls into Docker responses.
- [06-guest-wire-protocol.md](06-guest-wire-protocol.md) describes the `Run`, `Kill`, `Freeze` and `Exec` frames.
- [09-container-start.md](09-container-start.md) follows `start_on_vm` step by step.
- [README.md](README.md) lists the full documentation set.
