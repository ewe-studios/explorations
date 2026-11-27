---
title: Kubernetes and Linux Machines
---

# Kubernetes and Linux Machines

Kiri has one container engine, the part of Kiri that runs containers. The Kubernetes (K8s) cluster and the Linux machines use that engine. They are not two more engines. `kiri k8s start` runs one node of the Kubernetes Distribution (k3s) in a container (`crates/kiri/src/k8s.rs:688-787`). `kiri machine create` runs a long-lived Linux system with the caller's account, user identifier, passwordless sudo and host home folder at the same path (`crates/kiri/src/machine.rs:195-278`). Both are ordinary containers with a label. Start, stop, logs, exec, port forwarding and the window therefore serve them with no second supervisor.

## 1. Two features, one engine

The node container has the name `kiri-k8s` and the label `dev.kiri.k8s` (`crates/kiri/src/k8s.rs:20`, `crates/kiri/src/k8s.rs:742`). Its state lives in the volume `kiri-k8s`, mounted at `/var/lib/rancher/k3s` (`crates/kiri/src/k8s.rs:21`, `crates/kiri/src/k8s.rs:472-479`). A machine has the container name `machine-NAME` and the label `dev.kiri.machine` (`crates/kiri/src/machine.rs:16`, `crates/kiri/src/machine.rs:29-31`).

Both use the same create, start, stop, inspect and exec routes (`crates/kiri/src/k8s.rs:732-757`, `crates/kiri/src/machine.rs:262-263`).

Two names keep two Kiris apart. `crate::flavor::CONTEXT` is `kiri` or `kiri-dev` (`crates/kiri/src/flavor.rs:95`). `crate::flavor::STATE` is `.kiri` or `.kiri-dev`, and the cluster's settings file is `<state>/k8s.json` (`crates/kiri/src/k8s.rs:116-118`).

## 2. The Kubernetes command surface

The dispatcher matches the first argument (`crates/kiri/src/k8s.rs:505-546`). `--use` and `--json` are found anywhere in the argument list (`crates/kiri/src/k8s.rs:528`).

| Command | Flags | Effect | Source |
|---|---|---|---|
| `kiri k8s start` | `--use` | Create the node if missing, start it, wait for Ready, write the context. `--use` makes `kiri` current | `crates/kiri/src/k8s.rs:530`, `crates/kiri/src/k8s.rs:688-787` |
| `kiri k8s stop` | none | Stop the node. A `304` is success. The volume keeps the state | `crates/kiri/src/k8s.rs:531-540` |
| `kiri k8s status` | `--json` | One summary line, or one JavaScript Object Notation (JSON) object | `crates/kiri/src/k8s.rs:541`, `crates/kiri/src/k8s.rs:1053-1081` |
| `kiri k8s delete` | none | Remove the container, volume, private kubectl Configuration (kubeconfig) and kubectl entry | `crates/kiri/src/k8s.rs:1083-1097` |
| `kiri k8s set` | see below | Save the settings and recreate a running node | `crates/kiri/src/k8s.rs:398-429` |

| `set` flag | Effect | Source |
|---|---|---|
| `--lan on\|off` | Bind the Application Programming Interface (API) server and `LoadBalancer` services on every interface (`on`, `true`, `1`) or on `127.0.0.1` | `crates/kiri/src/k8s.rs:199-203` |
| `--tls-san NAME,…` | Replace the extra certificate names with a validated list | `crates/kiri/src/k8s.rs:204-210` |
| `--port N` | Ask for host port `N`, at least 1024. `6443` is stored as unset, the default | `crates/kiri/src/k8s.rs:211-219`, `crates/kiri/src/k8s.rs:112-114` |
| `--version TAG\|default` | Use `rancher/k3s:TAG`. `default` or empty resets to `v1.37.1-k3s1` | `crates/kiri/src/k8s.rs:220-236`, `crates/kiri/src/k8s.rs:16-18` |
| `--k3s-arg ARG` | Append one `k3s server` argument. At most 64 values, each at most 512 bytes | `crates/kiri/src/k8s.rs:237-254`, `crates/kiri/src/k8s.rs:57-59` |
| `--clear-k3s-args` | Empty the extra argument list | `crates/kiri/src/k8s.rs:255-256` |

`apply_set_args` edits a clone, so a bad value changes nothing (`crates/kiri/src/k8s.rs:193-266`). A settings file that cannot be parsed is an error, not a replacement (`crates/kiri/src/k8s.rs:130-150`). A running node with changed settings is recreated. A stopped node takes them at its next start. With no node, they wait for the first `start` (`crates/kiri/src/k8s.rs:410-428`).

## 3. A cluster start, step by step

```mermaid
sequenceDiagram
  participant U as User
  participant C as kiri k8s start
  participant E as Kiri engine
  participant N as kiri-k8s container
  participant K as kubectl config file
  U->>C: kiri k8s start
  C->>E: GET containers kiri-k8s json
  E-->>C: missing or existing state
  alt node is missing
    C->>E: pull rancher k3s image
    C->>E: create volume kiri-k8s
    C->>E: create node with privileged options
  end
  C->>E: POST containers kiri-k8s start
  loop every 1 s, up to 180 s
    C->>N: exec kubectl get nodes
    N-->>C: node status column
  end
  C->>N: read the k3s kubeconfig
  C->>K: install context kiri, current only on --use or a new file
  C-->>U: Kubernetes is ready in N s
```

When the node exists, the start rebuilds the settings label and compares it with the node's (`crates/kiri/src/k8s.rs:431-450`). A node with other settings, or one not running, is removed and made again; the volume keeps the state (`crates/kiri/src/k8s.rs:697-720`).

When the node is missing, the start asks for a free port. The asked-for port is the configured one, or `6443`. `pick_port` tries that port and the next 20 (`crates/kiri/src/k8s.rs:53-55`, `crates/kiri/src/k8s.rs:102-110`). It pulls `rancher/k3s:<tag>`, creates the volume, creates the container and starts it (`crates/kiri/src/k8s.rs:729-757`).

Readiness is not a sleep. The start runs `kubectl get nodes --no-headers` inside the node, with `timeout -s KILL 20`, and accepts the answer when the second column is `Ready` (`crates/kiri/src/k8s.rs:676-679`). It polls every second and gives up after 180 seconds (`crates/kiri/src/k8s.rs:669-686`). The same loop stops early when the node exits or crash-loops. It compares `RestartCount` with the value at the start (`crates/kiri/src/k8s.rs:556-570`, `crates/kiri/src/k8s.rs:615-655`).

The readiness time is measured. A successful start prints the elapsed seconds (`crates/kiri/src/k8s.rs:785`). The project documentation states the usual result: "ready in about 20 s" (`README.md:137`) and "ready in ~20 s" (`docs/features.md:138-139`).

## 4. The k3s container

It is one privileged container with a restart policy. The body is at `crates/kiri/src/k8s.rs:738-751`:

```rust
let body = json!({
    "Image": cfg.image(),
    "Cmd": cmd,
    "Hostname": "kiri",
    "Labels": {"dev.kiri.k8s": "1", PORT_LABEL: port.to_string(), CONFIG_LABEL: made_with_for(&cfg, zfs)},
    "ExposedPorts": {"6443/tcp": {}},
    "HostConfig": {
        "Privileged": true,
        "Tmpfs": {"/run": "", "/var/run": ""},
        "Binds": binds_for(zfs),
        "PortBindings": {"6443/tcp": [{"HostIp": if cfg.lan { "0.0.0.0" } else { "127.0.0.1" }, "HostPort": port.to_string()}]},
        "RestartPolicy": {"Name": "unless-stopped"},
    },
});
```

`Privileged` is true because the node starts a container runtime and kubelet inside the container. It must set cgroups, mount filesystems and make network namespaces for pods. `/run` and `/var/run` are tmpfs, so the node has a writable runtime directory. The binds are the state volume and the host folders (`crates/kiri/src/k8s.rs:472-479`). The host folders are `/Users` and `/Volumes` on macOS, and `/home`, `/mnt` and `/media` on Linux (`crates/kiri/src/k8s.rs:457`), so a pod `hostPath` names a host file directly. `Hostname` is `kiri`, the node name. The restart policy is `unless-stopped`, not `always` (`crates/kiri/src/k8s.rs:749`). The labels keep the port of a stopped node and the settings it was made with (`crates/kiri/src/k8s.rs:80-89`, `crates/kiri/src/k8s.rs:431-450`).

The command vector is at `crates/kiri/src/k8s.rs:312-336`:

```rust
pub(crate) fn server_cmd_for(cfg: &Config, zfs: bool) -> Vec<String> {
    let mut cmd: Vec<String> = [
        "server",
        "--disable",
        "traefik",
        "--tls-san",
        "127.0.0.1",
        "--tls-san",
        "localhost",
        "--write-kubeconfig-mode",
        "644",
    ]
    .map(String::from)
    .to_vec();
    for name in cfg.tls_san.iter().filter(|n| valid_san(n)) {
        cmd.extend(["--tls-san".to_owned(), name.clone()]);
    }
    if zfs && !has_kubelet_root_dir(&cfg.k3s_args) {
        cmd.push(ZFS_KUBELET_ROOT_ARG.to_owned());
    }
    for arg in cfg.k3s_args.iter().filter(|a| valid_k3s_arg(a)) {
        cmd.push(arg.clone());
    }
    cmd
}
```

The node runs `k3s server` with Traefik disabled. The certificate always covers `127.0.0.1` and `localhost`. The kubeconfig inside the node is mode 644, so the host can read it with exec. Custom arguments come last, so a caller can override a default. The `zfs` flag means the volume folder is on ZFS; it adds a kubelet root directory and a `:nocopy` bind (`crates/kiri/src/k8s.rs:268-289`).

## 5. The kubectl configuration file

The cluster's own kubeconfig file is inside the node at `/etc/rancher/k3s/k3s.yaml` (`crates/kiri/src/k8s.rs:790-796`). Kiri reads it with exec, so the host needs no kubectl. It writes two copies. The private copy is `<state>/kubeconfig`, `~/.kiri/kubeconfig` for Kiri, mode 0600 (`crates/kiri/src/k8s.rs:965-970`). The shared copy is the user's kubectl file: the first path in `KUBECONFIG`, else `.kube/config` in the home folder (`crates/kiri/src/kubeconfig.rs:26-40`).

The k3s file is renamed. The certificate authority data and the client certificate stay as k3s wrote them (`crates/kiri/src/kubeconfig.rs:44-61`):

```rust
pub fn from_k3s(raw: &str, name: &str, port: u16) -> String {
    raw.lines()
        .map(|l| {
            let t = l.trim_start();
            let indent = &l[..l.len() - t.len()];
            match t {
                "name: default" | "- name: default" => l.replace("default", name),
                "cluster: default" | "user: default" => format!("{indent}{}", t.replace("default", name)),
                "current-context: default" => format!("current-context: {name}"),
                // The node's own port, published on the host's `port`.
                t if t.starts_with("server: https://127.0.0.1:") => format!("{indent}server: https://127.0.0.1:{port}"),
                _ => l.to_owned(),
            }
        })
        .collect::<Vec<_>>()
        .join("\n")
        + "\n"
}
```

`merge` keeps every top-level key and every list item not named `kiri`, and puts Kiri's three items in place (the cluster, user and context) (`crates/kiri/src/kubeconfig.rs:278-340`). A user context is never overwritten. The current context changes only on request:

```rust
if top.key == "current-context" && use_context {
    out.push(format!("current-context: {name}"));
    out.extend(top.lines[1..].iter().map(|l| l.to_string()));
    current = true;
    continue;
}
```

The old item with the same name is dropped by this filter (`crates/kiri/src/kubeconfig.rs:320`):

```rust
let kept: Vec<&Vec<&str>> = items.iter().filter(|i| item_name(i, dash) != Some(name)).collect();
```

A JSON or multi-document file is refused, never rewritten (`crates/kiri/src/kubeconfig.rs:258-263`, `crates/kiri/src/kubeconfig.rs:169-200`). Indentation and Windows line endings are kept (`crates/kiri/src/kubeconfig.rs:265-274`).

`--use` is the only switch that moves `current-context`. A new file gets `kiri` as current, because the file did not exist. An existing file keeps the user's context unless `--use` is present (`crates/kiri/src/kubeconfig.rs:304-337`, `crates/kiri/src/kubeconfig.rs:469-475`). `kiri k8s delete` removes the three items and clears the context if it was `kiri` (`crates/kiri/src/kubeconfig.rs:344-379`, `crates/kiri/src/k8s.rs:1093-1094`).

After an engine restart, a background hook at daemon start installs the context again (`crates/kiri/src/k8s.rs:986-1041`, `crates/kiri/src/daemon/mod.rs:336`).

## 6. Certificate names, ports and the local network

`--tls-san` adds a name to the server certificate. A value is an Internet Protocol (IP) address or a Domain Name System (DNS) name, and `*.` is allowed. `127.0.0.1` and `localhost` are always present.

`--port` sets the host port only. The API server listens on `6443` inside the node, and the container publishes `6443/tcp` on the chosen host port (`crates/kiri/src/k8s.rs:53`, `crates/kiri/src/k8s.rs:742-748`). If the port is taken, the node takes the next free one and the kubeconfig gets the live port (`crates/kiri/src/k8s.rs:782-785`). A stopped node keeps its port in the label, and a restart moves it only if something else took it (`crates/kiri/src/k8s.rs:80-89`, `crates/kiri/src/k8s.rs:702-718`).

`--lan` changes the address from `127.0.0.1` to `0.0.0.0` (`crates/kiri/src/k8s.rs:748`). The daemon uses the same setting for LoadBalancer services, so their host ports also move to every interface (`crates/kiri/src/daemon/engine.rs:2362`, `crates/kiri/src/daemon/engine.rs:2367-2370`).

The security consequence follows from the address. With the default, only programs on this computer reach the API server and the published services. With `--lan`, every computer on the local network reaches them. The client certificate is still necessary for the API server, and it is cluster administrator access. The published LoadBalancer services need no certificate at all. Use `--lan` only on a trusted network. A settings change recreates the node, and the cluster state stays (`crates/kiri/src/k8s.rs:426-428`).

## 7. LoadBalancer services on localhost

A Service of type `LoadBalancer` is a Load Balancer (LB) service. It gets its port on the host. The engine keeps three fields (`crates/kiri/src/daemon/engine.rs:1738-1746`):

```rust
    /// Kubernetes LoadBalancer services published on the Mac's localhost:
    /// (port, protocol) → its forward.
    k8s_lb: Mutex<HashMap<(u16, String), super::ports::Forwards>>,
    /// The cluster's pod and service ranges routed to the node, in which VM
    /// (its link's address) and through which node address.
    k8s_routes: Mutex<Option<(usize, [u8; 4])>>,
    /// Shares of Kubernetes services and pods: the Mac port → its forward
    /// to a cluster address. They go when the cluster does.
    k8s_fwd: Mutex<HashMap<u16, super::ports::Forwards>>,
```

`start_k8s_lb` runs one thread for the engine's life. It sleeps 3 seconds per round, finds the running container with the `dev.kiri.k8s` label, and asks its node for the LoadBalancer ports with a jsonpath query (`crates/kiri/src/daemon/engine.rs:2331-2360`). Each wanted port and protocol without a forward gets one. The forward binds the host port equal to the service port and targets the node address (`crates/kiri/src/daemon/engine.rs:2372-2384`):

```rust
let b = super::ports::Binding { container_port: port, proto: proto.clone(), host_ip: host_ip.into(), host_port: port };
match super::ports::start(vm.clone(), &format!("lb-{port}-{proto}"), &[b], ip) {
```

It is the same forwarder as `docker run -p` (`crates/kiri/src/daemon/ports.rs:972-974`). Forwards of services that are gone are dropped, and a new binding address rebinds them all (`crates/kiri/src/daemon/engine.rs:2367-2371`). When the node stops, every forward and share is cleared (`crates/kiri/src/daemon/engine.rs:2339-2349`).

```mermaid
flowchart TD
  A[Client on the host connects to localhost port 8080] --> B[Forward bound on 127.0.0.1 port 8080]
  B --> C[Guest relay inside the VM]
  C --> D[Node container address port 8080]
  D --> E[k3s service load balancer]
  E --> F[kube-proxy on the node]
  F --> G[Pod]
  H[k8s_lb map keyed by port and protocol] -.-> B
  I[kubectl get svc inside the node every 3 s] -.-> H
```

The Kubernetes ranges are routed too. `K8S_RANGES` is `10.42.0.0/16` for pods and `10.43.0.0/16` for services (`crates/kiri/src/daemon/engine.rs:1802-1811`). `route_k8s` installs both routes to the node address, once per Virtual Machine (VM) and node pair (`crates/kiri/src/daemon/engine.rs:2392-2409`). These routes carry a ClusterIP packet from the host to the node, where kube-proxy forwards it to a pod; a share of a service or pod needs this. `POST /kiri/k8s/forward` opens such a forward, and `DELETE /kiri/k8s/forward/{port}` closes it (`crates/kiri/src/daemon/api.rs:234-236`). See [15-share.md](15-share.md).

## 8. The status object

`kiri k8s status --json` prints one object, built at `crates/kiri/src/k8s.rs:383-394`:

```rust
serde_json::json!({
    "state": info.map(|i| i["State"]["Status"].as_str().unwrap_or("unknown")),
    "version": info.map_or_else(|| cfg.version_tag(), |i| node_version(i, cfg)),
    "port": info.map(|i| bound_port(i).unwrap_or(API_PORT)),
    "requested_port": cfg.api_port(),
    "lan": cfg.lan,
    "tls_san": cfg.tls_san,
    "k3s_args": cfg.k3s_args,
    "context": CONTEXT.get(),
})
```

`state` is the container's `State.Status`, such as `running` or `exited`. `version` is the running image tag, else the configured tag. `port` is the live host port, and `requested_port` is the configured port, `6443` by default. `context` is `kiri` or `kiri-dev`. With no node, `state` and `port` are `null` (`crates/kiri/src/k8s.rs:1383-1385`). The human line has the same data, plus a note when the port moved (`crates/kiri/src/k8s.rs:352-370`).

## 9. Linux machines

`kiri machine create NAME [--distro D] [--image IMAGE] [--systemd]` makes one container that stays up. The default is `ubuntu` (`crates/kiri/src/machine.rs:70`). Seven names are known (`crates/kiri/src/machine.rs:18-27`):

| Name | Image |
|---|---|
| `ubuntu` | `ubuntu:24.04` |
| `debian` | `debian:trixie` |
| `alpine` | `alpine:3.22` |
| `fedora` | `fedora:42` |
| `arch` | `archlinux:latest` |
| `rocky` | `rockylinux:9` |
| `opensuse` | `opensuse/tumbleweed:latest` |

Any other `--image` value is a full reference (`crates/kiri/src/machine.rs:141-165`). Kiri probes `GET /images/{ref}/json` and pulls only on `404`, as `docker run --pull=missing` does (`crates/kiri/src/machine.rs:167-193`). A machine name has letters, digits and dashes, and does not start with a dash (`crates/kiri/src/machine.rs:256-258`).

The account is the caller's, and the home is the host home at the same path (`crates/kiri/src/machine.rs:99-115`):

```rust
fn user() -> (String, u32, u32) {
    // SAFETY: getuid/getgid cannot fail.
    let (uid, gid) = unsafe { (libc::getuid(), libc::getgid()) };
    let name = if uid == 0 { "root".to_owned() } else { std::env::var("USER").ok().filter(|u| !u.is_empty()).unwrap_or_else(|| "user".to_owned()) };
    (name, uid, gid)
}

const HOMES: &str = if cfg!(target_os = "macos") { "/Users" } else { "/home" };

fn home(user: &str) -> String {
    if user == "root" { "/root".to_owned() } else { format!("{HOMES}/{user}") }
}
```

The machine spec is at `crates/kiri/src/machine.rs:219-238`:

```rust
let mut body = json!({
    "Image": image,
    "Cmd": ["/bin/sh", "-c", init],
    "Hostname": name,
    "Labels": {LABEL: name},
    "HostConfig": {
        "Binds": [format!("{HOMES}:{HOMES}")],
        "RestartPolicy": {"Name": "unless-stopped"},
        "CapAdd": ["NET_ADMIN", "SYS_PTRACE"],
    },
});
if systemd {
    body["StopSignal"] = "SIGRTMIN+3".into();
    body["Env"] = json!(["container=docker"]);
    body["HostConfig"]["Privileged"] = true.into();
    body["HostConfig"]["Tmpfs"] = json!({"/run": "exec", "/run/lock": "", "/tmp": "exec"});
}
```

The bind of `HOMES` at the same path makes the machine's home the host home. The first command creates the user and the sudo rule (`crates/kiri/src/machine.rs:200-211`). If the image has a user with the same user identifier, as Ubuntu's `ubuntu` does at 1000, that account is renamed to the caller's name. The sudo rule is one line:

```sh
mkdir -p /etc/sudoers.d && echo '{user} ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/kiri && chmod 440 /etc/sudoers.d/kiri
```

A machine stays alive two ways. Without `--systemd`, it traps `TERM` and `INT` and sleeps in a loop (`crates/kiri/src/machine.rs:215-217`):

```sh
trap 'exit 0' TERM INT
while :; do sleep 3600 & wait $!; done
```

With `--systemd`, it starts systemd as process identifier 1, and installs systemd first when the image has none (`crates/kiri/src/machine.rs:212-214`). The extra settings give systemd its own cgroup tree, writable `/run` and `/tmp` with `exec`, the `container=docker` marker, and `SIGRTMIN+3` as the stop signal.

`create_with` starts the container, then waits up to 300 steps of 0.1 seconds for `id -u USER` to succeed (`crates/kiri/src/machine.rs:262-269`). Without that wait, a shell straight after create failed with "unknown user" on Fedora.

## 10. The machine lifecycle

```mermaid
stateDiagram-v2
  [*] --> Running: machine create
  Running --> Stopped: machine stop
  Stopped --> Running: machine start
  Running --> Running: machine restart
  Running --> [*]: machine delete
  Stopped --> [*]: machine delete
```

`list` and `ls` read the container list with the label filter. `--json` gives `name`, `image`, `state` and `status` per machine (`crates/kiri/src/machine.rs:280-302`).

`start`, `stop` and `restart` send one request to `/containers/machine-NAME/{verb}`. A `304` means the wanted state is already there, and it is success (`crates/kiri/src/machine.rs:79-88`). `delete` and `rm` remove the container with `?force=1&v=1`. A removed container loses its writable layer and its anonymous volumes (`crates/kiri/src/machine.rs:89-94`).

`docker container prune` skips containers with the `dev.kiri.machine` label (`crates/kiri/src/daemon/ops.rs:386-389`).

`kiri machine shell NAME [-- CMD...]` opens a login shell as the caller's user. It uses the docker command line tool with `DOCKER_HOST` set to Kiri's socket and `DOCKER_CONTEXT` removed, so a second Kiri's machines do not answer "No such container" (`crates/kiri/src/machine.rs:311-322`):

```rust
c.env("DOCKER_HOST", format!("unix://{}", client::socket()?.display())).env_remove("DOCKER_CONTEXT");
let tty = unsafe { libc::isatty(0) } == 1;
c.args(["exec", if tty { "-it" } else { "-i" }, "-u", &user, "-w", &cwd, "-e", &format!("HOME={home}"), &container(name)]);
if cmd.is_empty() {
    c.args(["sh", "-c", "exec $(command -v bash || command -v sh) -l"]);
} else {
    c.args(cmd);
}
```

The working directory is the same path as on the host under `HOMES`, else the home (`crates/kiri/src/machine.rs:315`). Without a command, the shell is bash when present, else `sh`. The `--` split keeps `kiri machine shell dev -- ls --help` from reading as help for `kiri machine` (`crates/kiri/src/machine.rs:42-52`, `crates/kiri/src/machine.rs:74-78`). The window terminal is in [14-native-window.md](14-native-window.md).

## 11. The window

The window's Kubernetes page and machine rows read the same data as the command line.

The Kubernetes page does not start the cluster itself; its buttons run the command. It reads `/containers/kiri-k8s/json` and reports `absent` for a `404` (`crates/kiri/src/ui/k8s.rs:190-196`). For a running node it runs kubectl inside the container, with a 30-second kill timeout (`crates/kiri/src/ui/k8s.rs:221-229`). The list call is `kubectl get pods,services --all-namespaces -o json`, reduced to pod and service rows (`crates/kiri/src/ui/k8s.rs:285-293`, `crates/kiri/src/ui/k8s_items.rs:17-60`). A pod row carries the status `kubectl get pods` prints (`crates/kiri/src/ui/k8s_items.rs:62-106`).

The page's actions are the command itself. `start`, `stop`, `deletecluster` and `set` spawn a child process of the same binary, and each output line becomes page progress (`crates/kiri/src/ui/k8s.rs:328-389`). Settings sends `set` with `--lan`, `--tls-san`, `--port`, `--version` and `--k3s-arg` or `--clear-k3s-args` (`crates/kiri/src/ui/k8s.rs:59-81`).

Machines have no separate page. A machine is a container row. The window reads `/containers/json?all=1` (`crates/kiri/src/ui/mod.rs:1567`) and filters out only probe containers and BuildKit workers (`crates/kiri/src/ui/index.html:8786`). The row shows `machine-NAME`, the image and the status, and the detail view shows the labels. `kiri machine list` filters that same list.

## 12. Aha: one supervisor

**Aha:** the Kubernetes cluster is a container with the restart policy `unless-stopped` (`crates/kiri/src/k8s.rs:749`), and a machine has the same policy (`crates/kiri/src/machine.rs:226`). Kiri therefore needs no second supervisor. The engine starts them, stops them, restarts them after a failure and reports their state, as for any container.

Logs use the same path: the cluster's error message tells the user to run `docker --context kiri logs kiri-k8s` (`crates/kiri/src/k8s.rs:604`, `crates/kiri/src/k8s.rs:650`). Exec serves status, readiness, kubeconfig, manifest sync and the window (`crates/kiri/src/k8s.rs:676-679`, `crates/kiri/src/ui/k8s.rs:200-215`). A LoadBalancer service uses the ordinary published-port forwarder, so it gets the same binding code, error text and teardown (`crates/kiri/src/daemon/engine.rs:2377`). Stop and start tolerate a `304`, and delete uses the ordinary remove route (`crates/kiri/src/k8s.rs:534-537`, `crates/kiri/src/k8s.rs:754-757`, `crates/kiri/src/k8s.rs:1085`).

A separate supervisor would bring its own state machine, log buffer, port forwarder and crash handling. Each would need a second set of fixes. Because both are containers, one loop detects a crash loop through `RestartCount` and the last log lines (`crates/kiri/src/k8s.rs:556-570`, `crates/kiri/src/k8s.rs:615-655`). The cluster inherits container rules: it needs `Privileged` for its nested runtime, and the host folders it binds must exist. That cost is explicit in one container body (`crates/kiri/src/k8s.rs:738-751`), not spread across a second subsystem.

## Source map

| Claim | Source |
|---|---|
| cluster as one k3s container, volume and context | `crates/kiri/src/k8s.rs:1-5`, `crates/kiri/src/k8s.rs:16-21` |
| machine as one long-lived container | `crates/kiri/src/machine.rs:1-7`, `crates/kiri/src/machine.rs:16-31` |
| `Config` fields and defaults | `crates/kiri/src/k8s.rs:34-61` |
| dispatch of start, stop, status, delete, set | `crates/kiri/src/k8s.rs:505-546` |
| start sequence, pull, volume, create, start | `crates/kiri/src/k8s.rs:688-787` |
| k3s command vector | `crates/kiri/src/k8s.rs:312-336` |
| node binds and host folders | `crates/kiri/src/k8s.rs:457-491` |
| privileged body and restart policy | `crates/kiri/src/k8s.rs:738-751` |
| readiness, timeout, crash detection | `crates/kiri/src/k8s.rs:277`, `crates/kiri/src/k8s.rs:556-686` |
| "about 20 s" in the documentation | `README.md:137`, `docs/features.md:138-139` |
| kubeconfig path and `KUBECONFIG` | `crates/kiri/src/kubeconfig.rs:26-40` |
| rename and port rewrite | `crates/kiri/src/kubeconfig.rs:44-61` |
| merge, user items, `--use` | `crates/kiri/src/kubeconfig.rs:278-340` |
| LB fields, forwarder, ranges, routes | `crates/kiri/src/daemon/engine.rs:1738-1746`, `crates/kiri/src/daemon/engine.rs:1802-1811`, `crates/kiri/src/daemon/engine.rs:2331-2409` |
| `status --json` fields | `crates/kiri/src/k8s.rs:383-394`, `crates/kiri/src/k8s.rs:1380-1386` |
| machine distributions and image pull | `crates/kiri/src/machine.rs:18-27`, `crates/kiri/src/machine.rs:141-193` |
| machine spec, sudo, alive loop, systemd | `crates/kiri/src/machine.rs:195-240` |
| user, home, created-user wait | `crates/kiri/src/machine.rs:99-115`, `crates/kiri/src/machine.rs:262-269` |
| list, start, stop, delete, prune | `crates/kiri/src/machine.rs:79-97`, `crates/kiri/src/machine.rs:280-302`, `crates/kiri/src/daemon/ops.rs:386-389` |
| `machine shell` terminal and socket | `crates/kiri/src/machine.rs:311-336` |
| window Kubernetes page and items | `crates/kiri/src/ui/k8s.rs:1-8`, `crates/kiri/src/ui/k8s.rs:190-389`, `crates/kiri/src/ui/k8s_items.rs:10-115` |

## What to read next

Read [05-engine-container-model.md](05-engine-container-model.md) for the container record both features create, and [09-container-start.md](09-container-start.md) for what happens in the Virtual Machine at start. Read [04-docker-engine-api.md](04-docker-engine-api.md) for the routes they call, and [12-storage-and-binds.md](12-storage-and-binds.md) for the volume and host folder binds. Read [10-networking-and-domains.md](10-networking-and-domains.md) for the forwarder and guest relay behind the LoadBalancer path. Read [15-share.md](15-share.md) for service and pod shares, and [18-security-model.md](18-security-model.md) for the privileged container and `--lan` exposure. Read [14-native-window.md](14-native-window.md) for the window terminal and page bridge. Read [README.md](README.md) for the full document set.
