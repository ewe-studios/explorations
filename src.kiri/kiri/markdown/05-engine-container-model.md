---
title: Engine and Container Model
---

# Engine and Container Model

The `Engine` is the daemon's memory of every container. It holds each record, the
Virtual Machine (VM) link, the networks, the volumes and the memory target. It is
also the only place where a container changes state. Every change happens under
one state mutex, then one condition variable (`changed`) wakes every waiter. The
engine then writes `containers.json` with a whole-file atomic replace, except for
containers made with `--rm` (remove on exit). This chapter follows one record from its fields,
through its life and locks, to its file on disk.

## The Engine struct and its shared Arc

`Engine::boot` builds the struct inside an `Arc`:

```rust
pub fn boot(store: Store) -> io::Result<Arc<Engine>>
```

`crates/kiri/src/daemon/engine.rs:1884`

The daemon clones that `Arc` for each connection. `accept` captures
`engine.clone()`, and each thread calls `api::serve(conn, engine.clone(), ...)`
(`crates/kiri/src/daemon/mod.rs:456-476`). Background loops hold a `Weak`
instead, through `me: OnceLock<Weak<Engine>>`, so they never keep the engine
alive.

| Field | Type | What it guards or holds |
|---|---|---|
| `volumes` | `Mutex<Volumes>` | Volume records |
| `link` | `Mutex<Option<Arc<VmLink>>>` | The VM while awake |
| `waking` | `Mutex<()>` | VM retirement and boot |
| `last_activity` | `AtomicU64` | Last request time; drives idle sleep |
| `sleeping` | `AtomicBool` | The VM is going to sleep |
| `stopped` | `AtomicBool` | Kiri Stop; survives restarts |
| `store` | `Store` | Image store and state root |
| `networks` | `Mutex<Networks>` | Docker networks |
| `state` | `Mutex<State>` | Containers, execs, health |
| `changed` | `Condvar` | Wakes every waiter |
| `layers` | `Mutex<()>` | Stops duplicate layer sends |
| `records` | `PathBuf` | `containers.json` |
| `saving` | `Mutex<()>` | Orders record writes; taken before `state` |
| `syncer` | `Mutex<Option<Sender<()>>>` | Wakes the disk sync thread |
| `syncer_syncs` | `Arc<AtomicU64>` | Count of syncs |
| `records_damage` | `Mutex<Damage>` | Why the list may be short |
| `on_disk` | `Mutex<Option<(usize, u64)>>` | Length and hash of the known file |
| `pending_copy` | `Mutex<Option<Vec<u8>>>` | Damaged bytes with no copy yet |
| `me` | `OnceLock<Weak<Engine>>` | Weak self |
| `held_restarts` | `Mutex<Vec<String>>` | Restarts held for Start |
| `power` | `Mutex<()>` | Orders Stop against Start |
| `parking` | `AtomicBool` | `sleep_now` is stopping containers |
| `ceiling` | `AtomicU64` | Memory ceiling in bytes |
| `cpus` | `AtomicUsize` | VM Central Processing Unit (CPU) count |
| `disk_gb` | `AtomicU64` | Data disk size in Gibibyte (GiB) |
| `swap_mib` | `AtomicU64` | Swap in Mebibyte (MiB) |
| `shared_nat` | `AtomicBool` | macOS shared network address translator |
| `balloon_enabled` | `AtomicBool` | Balloon adjusts memory |
| `memory_min` | `AtomicU64` | Memory floor in bytes |
| `pressure_events` | `AtomicU64` | Guest pressure count |
| `memory_target` | `Mutex<u64>` | Balloon target in bytes |
| `memory_used` | `AtomicU64` | Last guest use |
| `mem_available_kib` | `AtomicU64` | Last `MemAvailable`, kibibytes |
| `memory_stall` | `AtomicU64` | Pressure Stall Information (PSI) full avg10 |
| `oom_kills` | `AtomicU64` | Guest memory kills |
| `cpu_permyriad` | `AtomicU32` | VM busy share |
| `events` | `Mutex<Events>` | Recent events and listeners |
| `stopping_ops` | `Mutex<HashMap<String, String>>` | The operation that asked for a stop |
| `k8s_lb` | `Mutex<HashMap<(u16, String), Forwards>>` | Kubernetes load-balancer forwards |
| `k8s_routes` | `Mutex<Option<(usize, [u8; 4])>>` | Cluster routes |
| `k8s_fwd` | `Mutex<HashMap<u16, Forwards>>` | Kubernetes shares |
| `image_labels` | `Mutex<HashMap<String, serde_json::Value>>` | Cached image labels |
| `uplink` | `Mutex<serde_json::Value>` | Uplink status |
| `volume_sizes_cache` | `Mutex<VolumeSizesCache>` | Volume byte sizes |

`crates/kiri/src/daemon/engine.rs:1634-1758`

`State` is smaller:

```rust
#[derive(Default)]
struct State {
    vm_recovery_at: Option<std::time::Instant>,
    vm_crashes: u32,
    vm_booted_at: Option<std::time::Instant>,
    vm_recovery_running: bool,
    vm_recovery_generation: u64,
    containers: HashMap<String, Container>,
    execs: HashMap<String, Exec>,
    /// Exit codes of recently removed containers, for `wait?condition=removed`.
    removed: VecDeque<(String, i32)>,
    health: HashMap<String, HealthRun>,
    pinned_layers: HashMap<String, usize>,
}
```

`crates/kiri/src/daemon/engine.rs:1560-1580` (comments shortened)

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
| `lifecycle` | `Arc<Mutex<u64>>` | Orders start against stop, kill, remove, rename; holds a generation |
| `names_sync` | `Arc<Mutex<()>>` | Orders Domain Name System (DNS) name changes |
| `start_gate` | `Arc<StartGate>` | Shut during a start; exec, copy and pause wait |
| `id` | `String` | 32 random bytes as 64 hexadecimal characters |
| `name` | `String` | Unique Docker name |
| `spec` | `Spec` | Everything create stored |
| `layers` | `Vec<String>` | Image layer digests, reversed |
| `created` | `SystemTime` | Creation time |
| `status` | `Status` | `created`, `running` or `exited` |
| `started` / `finished` | `Option<SystemTime>` | Bounds of the last run |
| `exit_code` | `i32` | Exit code of the last run |
| `oom_killed` | `bool` | Kernel ended it for memory |
| `vm_stopped` | `bool` | The VM or engine stopped under it; code 255 |
| `stopped_by_user` | `bool` | A user stop blocks automatic restart |
| `restart_count` | `u32` | Restarts by policy; sets the backoff |
| `restart_pending` | `bool` | A policy restart is coming |
| `exits` | `u64` | Exit count; `wait?condition=next-exit` watches it |
| `size` | `Option<(u16, u16)>` | Terminal size from before the process |
| `ip` | `Option<[u8; 4]>` | Address on the first bridge |
| `pid` | `u32` | First process in the guest |
| `forwards` | `Option<Forwards>` | Published ports |
| `paused` | `bool` | Frozen by `docker pause` |
| `extra_ips` | `Vec<(String, [u8; 4])>` | Addresses on extra networks |
| `first_if` | `Option<u32>` | `eth{n}` of the first network |
| `extra_ifs` | `Vec<(String, u32)>` | `eth{n}` of each extra network |
| `ip6` / `extra_ip6s` | `Option<[u8; 16]>` / `Vec<(String, [u8; 16])>` | IPv6 addresses |
| `live` | `bool` | The guest has the process |
| `early_input` / `early_close` | `Vec<u8>` / `bool` | Input that came first |
| `start_owed` | `bool` | The `start` event is still to come |
| `log` | `Arc<Mutex<Log>>` | Stored output and followers |
| `attached` | `Vec<Sender<(Stream, Vec<u8>)>>` | Attach streams |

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

`paused` is not a `Status`. The Application Programming Interface (API) overlays the flag on `Running`:

```rust
fn state_word(c: &Container) -> &'static str {
    if c.paused { "paused" } else { c.status.as_str() }
}
```

`crates/kiri/src/daemon/api.rs:3569-3572`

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

`Spec` starts at `crates/kiri/src/daemon/engine.rs:590`. Its fields follow the
Docker request: image and command (`image`, `image_id`, `entrypoint`, `cmd`,
`env`, `cwd`, `user`); lifecycle (`auto_remove`, `restart`, `stop_signal`,
`stop_timeout`, `init`, `tty`, `open_stdin`, `console_size`); network
(`network_mode`, `aliases`, `extra_networks`, `ports`, `exposed`, addresses,
`dns` settings, `hostname`, `domainname`, `links`); storage (`mounts`,
`mount_info`, `mount_request`, `volumes`, `anon_volumes`, `volumes_from`);
security (`privileged`, `caps`, `cap_add`, `cap_drop`, `security_opt`,
`readonly_rootfs`, `pid_mode`, `host_opts`); `limits`; `healthcheck`, `shell`,
`log_config`; `labels` and `wsl_distro`.

`ExecConfig` describes one `docker exec`:

```rust
#[derive(Debug, Clone)]
pub struct ExecConfig {
    pub console_size: Option<(u16, u16)>,
    pub argv: Vec<String>,
    pub env: Vec<String>,
    pub cwd: String,
    pub user: String,
    pub tty: bool,
    pub stdin: bool,
    pub privileged: bool,
    /// Kiri's own: no events.
    pub internal: bool,
}
```

`crates/kiri/src/daemon/engine.rs:1164-1178` (comments shortened)

## The container state machine

The engine stores only three status values. `paused` sits on top of `running`.
`stopped`, `removing` and `dead` are not stored status strings. A client that
parses `created`, `running`, `paused` and `exited` sees the complete set.
"Removing" is an interval, not a state: an `--rm` container that exited stays
`Exited` until its record drops, and a start in that interval is refused with
`container is being removed` (`crates/kiri/src/daemon/engine.rs:4064`).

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

The transitions come from `create` inserting `Status::Created`
(`crates/kiri/src/daemon/engine.rs:3917-3955`), `start_on_vm` setting
`Status::Running` before it talks to the guest
(`crates/kiri/src/daemon/engine.rs:4077`), `pause` setting `c.paused`
(`crates/kiri/src/daemon/engine.rs:5446-5449`), the `Event::Exited` arm setting
`Status::Exited` (`crates/kiri/src/daemon/engine.rs:3238-3257`), and `remove`
deleting the record (`crates/kiri/src/daemon/engine.rs:5928`). An `--rm` exit
removes the record in the exit arm and calls `note_removed`
(`crates/kiri/src/daemon/engine.rs:3284-3291`). A VM loss moves every `Running`
container to `Exited` with code 255 and `vm_stopped = true`
(`crates/kiri/src/daemon/engine.rs:3388-3393`).

## Lifecycle operations and their locks

Three locks shape a lifecycle call. The per-container `lifecycle` mutex orders
start against stop, kill, remove and rename. Its `u64` value is a generation: a
stop, kill or remove bumps it, and a start that finds a new value knows it was
overtaken (`crates/kiri/src/daemon/engine.rs:4014-4019`). The `StartGate` keeps
exec, copy and pause out until the start ends. The state mutex covers the record.
`saving` is taken before `state`, never while holding it
(`crates/kiri/src/daemon/engine.rs:1660-1662`).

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

`stop` first waits for a start under way, with a 10 s grace. It takes the
lifecycle lock, freezes a paused container, marks a user stop, and sends the
signal. On timeout it sends `SIGKILL` and waits again:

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
        let killed = std::time::Instant::now() + Duration::from_secs(10);
        let mut exited = self.lock();
        while exited.containers.get(&id).is_some_and(|c| c.status == Status::Running) {
            let left = killed.saturating_duration_since(std::time::Instant::now());
            if left.is_zero() {
                return Err(Error::Io(io::Error::other(format!("cannot stop container: {}: it did not exit after SIGKILL", &id[..12]))));
            }
            exited = self.changed.wait_timeout(exited, left).unwrap_or_else(|e| e.into_inner()).0;
        }
        drop(exited);
        self.emit_container("stop", &id, &[]);
        return Ok(true);
    }
    st = self.changed.wait_timeout(st, left).unwrap_or_else(|e| e.into_inner()).0;
}
```

`crates/kiri/src/daemon/engine.rs:5745-5772`

`start` is the only call that closes a start gate. It takes the lifecycle lock,
checks the status and the pending restart, marks `Running`, sets a new gate, and
only then talks to the VM. The comment explains the order: "an exec or copy that
sees Running also finds the gate shut"
(`crates/kiri/src/daemon/engine.rs:4092-4094`). It waits outside every lock for
earlier starts that share a volume (`crates/kiri/src/daemon/engine.rs:4328-4341`).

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

`crates/kiri/src/daemon/engine.rs:5855-5868`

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

`save` takes the snapshot under the state lock and writes every container that
is not `auto_remove`:

```rust
fn save(&self) {
    let _one_writer = self.saving.lock().unwrap_or_else(|e| e.into_inner());
    if !self.keep_damaged_copy() {
        return;
    }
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

`crates/kiri/src/daemon/engine.rs:3048-3087` (damage checks and sync tail removed)

`jsonfile::replace` writes a temporary file in the same folder and renames it
over the old file. A reader sees the old list or the new list, never a mixture.
`Durable::Later` skips the sync, so starts and stops never wait for the disk
(`crates/kiri/src/daemon/engine.rs:3079-3081`). The `kiri-sync` thread syncs
after 100 ms of no save, or after 1 s of constant saves
(`crates/kiri/src/daemon/engine.rs:3152-3177`).

`Saved` and `SavedRef` hold `id`, `name`, `spec`, `layers`, `created_ns`,
`status`, `started_ns`, `finished_ns`, `exit_code`, `oom_killed`, `vm_stopped`,
`stopped_by_user`, `restart_count` and `health`
(`crates/kiri/src/daemon/engine.rs:1219-1317`). Times are Unix nanoseconds.

The file is written after `create`, a completed `start`, an exit that is not
`--rm`, `stop`, `kill`, `remove`, `rename`, `update`, a port or environment
change, a health change, and shutdown
(`crates/kiri/src/daemon/engine.rs:3957-3959`, `3341-3343`, `5483`, `5640`,
`6317-6342`).

`load` rebuilds each container. A container that was `Running` when the daemon
stopped returns as `Exited`, with code 255, `vm_stopped = true`, and
`unhealthy` health, as Docker does without live restore:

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

After the load, containers that join another container's network or link to
another start later (`crates/kiri/src/daemon/engine.rs:3018-3020`, `6447-6449`).
Log folders of containers not in the list are deleted, but only when the list is
complete (`crates/kiri/src/daemon/engine.rs:3007-3017`).

`read_records` protects a damaged file. It salvages the complete leading
records, keeps a `containers.json.corrupt-*` copy, and replaces the file in one
rename. A missing file is an empty list. Only an unreadable file is an error
(`crates/kiri/src/daemon/engine.rs:1492-1548`). While damage remains,
`keeps_everything` stops every guess-based deletion
(`crates/kiri/src/daemon/engine.rs:2035-2037`).

## wait: one condition variable

`wait` holds the state lock and calls `changed.wait(st)` in a loop. It records
the exit count first, so `next-exit` can compare. Each wake rechecks the same
predicate, so a spurious wake is harmless:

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

One condition variable serves every container because the predicate is the
record itself and `changed` carries no data. `notify_all` wakes every waiter,
and each waiter reads the map again under the same mutex.

`notify_all` runs on an exit, an exec exit, a VM loss, a removal, a pause, a user
stop and a health change (`crates/kiri/src/daemon/engine.rs:3212`, `3340`,
`3430`, `5455`, `5941`, `6277`, `7605`).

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

`crates/kiri/src/daemon/engine.rs:4502-4526` (legacy fields removed)

`RECENT_EVENTS` is 512 and `EVENT_QUEUE` is 256
(`crates/kiri/src/daemon/engine.rs:1814-1822`). `try_send` drops an event for a
listener with a full queue and drops the listener only when its receiver is
gone. A slow client misses events but never blocks the engine.

`subscribe` returns a copy of the recent list and a new receiver
(`crates/kiri/src/daemon/engine.rs:4528-4534`). The handler replays matching
recent records, then loops on `recv_timeout` for 500 ms and checks `until` and
disconnection (`crates/kiri/src/daemon/ops.rs:781-821`).

| Action | Emitted by |
|---|---|
| `create` | `create` |
| `start` | `start_on_vm`, or an exit that overtook it |
| `die` | `Event::Exited` |
| `destroy` | `remove`, or an `--rm` exit |
| `stop`, `kill` | `stop`, `kill`, `stop_together` |
| `pause`, `unpause` | `pause` |
| `rename` | `rename` |
| `update` | `update`, `set_ports`, `set_env` |
| `exec_create: cmd`, `exec_start: cmd`, `exec_die` | exec calls and exits |
| `health_status: status` | the health monitor |
| `pull`, `tag`, `untag`, `delete`, `load` | image operations |
| volume `create`, `destroy` | `volume_ensure`, `forget_volume` |
| network `connect`, `disconnect` | `connect`, `disconnect` |

`crates/kiri/src/daemon/engine.rs:3960`, `4497`, `5459`, `5487`, `5587`,
`5602`, `5655`, `5737`, `5875`, `5926`, `6101`, `6207`, `7606`

## Restart policy

The four names are `no`, `always`, `unless-stopped` and `on-failure`. The exit
arm decides:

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

`restart_backoff` is 100 ms doubled per attempt, capped at 60 s; it shifts by
`attempt.min(10)` (`crates/kiri/src/daemon/engine.rs:543-549`). After the delay,
a `kiri-restart` thread checks again that the container is still `Exited`, not
user-stopped, and not under a Kiri Stop, before it calls
`start_inner(&id, Start::Restart)` (`crates/kiri/src/daemon/engine.rs:3344-3362`).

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
(`crates/kiri/src/daemon/api.rs:3224`). A `--health-cmd` arrives as a `CMD-SHELL` test that runs through the container's shell. Defaults come from `health.rs`:
`interval` 30 s, `timeout` 30 s, `start_period` 0, `start_interval` 5 s,
`retries` 3, five `Log` entries, and 4096 bytes of output
(`crates/kiri/src/daemon/health.rs:12-21`).

A start calls `health_start` only when `Healthcheck::probe` returns arguments.
`probe` accepts `CMD`, or `CMD-SHELL` with the container's shell or `/bin/sh -c`
(`crates/kiri/src/daemon/health.rs:89-105`). `health_start` sets `starting`,
clears `failing_streak`, closes any monitor and starts a new one
(`crates/kiri/src/daemon/engine.rs:7516-7531`).

The monitor uses `Health::next_wait`: `start_interval` while `starting` inside
`start_period`, `interval` otherwise (`crates/kiri/src/daemon/health.rs:202-205`).
It waits on `changed` with a timeout, so a pause, exit or removal ends it early.
A probe is a real exec, with the container's working directory and user and no
terminal; on timeout the exec is killed (`crates/kiri/src/daemon/engine.rs:7614-7662`).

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

The balloon adds or removes guest pages. The headroom is `(ceiling / 4).clamp(512 MiB, 2 GiB)`. The floor is
`max(ceiling / 4, 1 GiB)` with an active container and 256 MiB with none;
`memory_min` raises it, clamped to the ceiling
(`crates/kiri/src/daemon/engine.rs:41-55`).

The loop samples the guest each second. A pressure event grows the target at
once by 1 GiB, up to the ceiling:

```rust
fn grow_memory(&self) {
    if !cfg!(target_os = "macos") || !self.balloon_enabled() {
        return;
    }
    let vm = self.awake();
    let mut target = self.memory_target.lock().unwrap_or_else(|e| e.into_inner());
    let next = target.saturating_add(MEMORY_GROW).min(self.ceiling());
    if next != *target {
        *target = next;
        if let Some(vm) = vm {
            vm.set_memory_target(next);
        }
    }
}
```

`crates/kiri/src/daemon/engine.rs:3529-3543`

The regular sample computes `need = max(live, committed, ws_peak)`, adds the
headroom, and clamps between floor and ceiling. A shrink moves at most 128 MiB,
and a change smaller than the 64 MiB deadband is skipped:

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

Before a memory kill is logged, `relieve_memory` sets the target to the ceiling,
so the guest had every byte it could have
(`crates/kiri/src/daemon/engine.rs:3545-3569`). A Linux host has no balloon, but
still records the telemetry
(`crates/kiri/src/daemon/engine.rs:3493-3527`).

## The helper modules

### top.rs: ps without ps

The guest has no `ps`. It sends one line of fields per process, and `top.rs`
prints the columns the arguments ask for. The default is `-ef`
(`crates/kiri/src/daemon/top.rs:255`). A line has 21 fields, from `USER` at
index 0 to `CMD` at index 20 (`crates/kiri/src/daemon/top.rs:65-87`). `check`
validates the arguments before the guest is asked; `answer` returns Docker's
`Titles` and `Processes` shape:

```rust
pub fn answer(ps_args: &str, lines: &[String]) -> Result<Value, Error> {
    validate(ps_args)?;
    let fmt = format(ps_args)?;
    let titles: Vec<&str> = fmt.cols.iter().flat_map(|c| split_ascii(&c.title)).collect();
    let Some(pid_at) = titles.iter().position(|t| *t == "PID") else {
        return Err(Error::Io(io::Error::other("Couldn't find PID field in ps output")));
    };
    ...
    Ok(json!({"Titles": titles, "Processes": procs}))
}
```

`crates/kiri/src/daemon/top.rs:488-539` (middle removed)

The engine's `top` resolves the container, refuses a stopped one, and returns
the guest lines (`crates/kiri/src/daemon/engine.rs:5501-5508`).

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

Defaults are 10 MiB per file, 3 files, 16 KiB per line, a 32 KiB flush threshold
and a 1 s flush delay (`crates/kiri/src/daemon/logfile.rs:40-50`). `Log::append`
splits each chunk into lines, sends every line to the followers, and still writes
it when no follower exists (`crates/kiri/src/daemon/logfile.rs:272-305`).
`docker logs --tail` walks records backwards, reading only length fields
(`crates/kiri/src/daemon/logfile.rs:459-492`). An `--rm` container with an
attached client keeps output in a 1 MiB ring
(`crates/kiri/src/daemon/logfile.rs:260-265`).

### vmcpu.rs: how busy the VM is

On macOS the VM runs in Apple's Virtualization process. `cpu_ns` finds it,
checks ownership, and reads user and system time with `proc_pid_rusage`
(`crates/kiri/src/daemon/vmcpu.rs:51-56`). On other systems the VM is in this
process, so it reads fields 14 and 15 of `/proc/self/stat`
(`crates/kiri/src/daemon/vmcpu.rs:75-87`). `start_cpu_meter` samples every 2 s
into `cpu_permyriad` (`crates/kiri/src/daemon/engine.rs:3689-3708`).

### names.rs: random Docker names

There are 34 adjectives and 34 names. One 4-byte random value picks both:

```rust
pub fn random() -> String {
    let r = super::engine::random_hex(4);
    let n = u32::from_str_radix(&r, 16).unwrap_or(0) as usize;
    format!("{}_{}", ADJECTIVES[n % ADJECTIVES.len()], NAMES[(n / ADJECTIVES.len()) % NAMES.len()])
}
```

`crates/kiri/src/daemon/names.rs:16-20`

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

`Volumes` holds a list and the `volumes.json` path
(`crates/kiri/src/daemon/volumes.rs:37-41`). `ensure` creates and saves,
`forget` removes and saves (`crates/kiri/src/daemon/volumes.rs:72-112`).
`volume_remove` refuses a volume any container uses, even with force, and
refuses without force while the container list may be damaged
(`crates/kiri/src/daemon/engine.rs:6019-6040`). `unshared` returns only the
anonymous volumes that no other container uses
(`crates/kiri/src/daemon/engine.rs:6042-6050`).

## Aha: one condition variable, and never a record for --rm

Two decisions make this engine simple and safe. First, every state change
notifies one condition variable, and every waiter rechecks its own predicate
under the one state mutex. That is enough because all container state sits in
one map behind one lock. A stop, a wait, a kill, a health monitor and a
`docker restart` all block on `changed`, and the `notify_all` after an exit wakes
them all. The engine needs no per-container condition variable.

Second, the engine writes a record on every change, but never for a `--rm`
container. The module comment says: "Container records are saved to
`containers.json` on every change (except `--rm` containers, which are gone by
the time anyone could ask)" (`crates/kiri/src/daemon/engine.rs:3-4`). `save`
enforces it with `.filter(|c| !c.spec.auto_remove)`, and create, start, exit,
stop and health guard their save with the same flag
(`crates/kiri/src/daemon/engine.rs:3066`, `3896`, `3261`, `3341`). A `--rm`
container is gone before any client could ask about it. Its exit code survives
in the bounded `removed` deque for `wait?condition=removed`. Writing its record
would only risk a stale result: if the daemon crashed between the write and the
removal, the next start would load a container that Docker says removes itself
on exit. A missing record cannot come back. A stale one can.

## Source map

| Source | What it holds |
|---|---|
| `engine.rs:1-6` | Module thesis |
| `engine.rs:23-331` | Memory constants and balloon policy |
| `engine.rs:543-588` | Backoff, `Start`, `Status`, `RestartPolicy` |
| `engine.rs:1219-1329` | `Saved`, `SavedRef`, `Records` |
| `engine.rs:1492-1548` | `read_records` and recovery |
| `engine.rs:1560-1580` | `State` |
| `engine.rs:1634-1758` | `Engine` fields |
| `engine.rs:1881-1950` | `boot` |
| `engine.rs:3888-4468` | `create`, `start`, `start_on_vm` |
| `engine.rs:4502-4547` | `emit`, `subscribe` |
| `engine.rs:5108-5131` | `wait` |
| `engine.rs:5429-5489` | `pause`, `update` |
| `engine.rs:5606-5701` | `rename` |
| `engine.rs:5710-5976` | `stop`, `kill`, `remove` |
| `engine.rs:7395-7662` | Health monitor and probe |
| `top.rs` | `ps` columns and `answer` |
| `logfile.rs` | Record format, rotation, tail |
| `vmcpu.rs` | VM CPU time |
| `names.rs` | Generated names |
| `volumes.rs` | Volume records |
| `health.rs` | Healthcheck rules and `State.Health` |
| `api.rs:3361-3401` | `ps --filter health=` |
| `api.rs:3569-3572` | `state_word` |
| `api.rs:366-373` | `restart` as stop, wait, start |
| `ops.rs:781-821` | `/events` |
| `mod.rs:456-476` | One `Arc<Engine>` per thread |
| `crates/kiri-image/src/jsonfile.rs:57-77` | Atomic replace |

## What to read next

- [04-docker-engine-api.md](04-docker-engine-api.md) turns these calls into Docker responses.
- [06-guest-wire-protocol.md](06-guest-wire-protocol.md) describes the `Run`, `Kill`, `Freeze` and `Exec` frames.
- [09-container-start.md](09-container-start.md) follows `start_on_vm` step by step.
- [12-storage-and-binds.md](12-storage-and-binds.md) covers mounts, volumes and the writable layer.
- [03-daemon-lifecycle.md](03-daemon-lifecycle.md) covers boot, sleep, Stop and shutdown.
- [README.md](README.md) lists the full documentation set.
