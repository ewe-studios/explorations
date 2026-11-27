---
title: The Native Window
---

# The Native Window

The Kiri window is the operating system's own Web View (webview) in a native window. It loads one Hypertext Markup Language (HTML) page. That page has its own hand-written Cascading Style Sheets (CSS) and one JavaScript Object Notation (JSON) bridge to the rest of Kiri. There is no user interface framework. There is no bundled browser engine. On macOS the window is AppKit and WebKit, driven through `objc2`, the Rust bindings for Objective-C (`crates/kiri/src/ui/mac.rs:1-3`). On Linux the window is GTK 3 and WebKitGTK 4.1 (`crates/kiri/src/ui/gtk.rs:1-4`). On Windows the same page loads in Microsoft Edge WebView2 through the front end in `crates/kiri-win`.

## 1. The two halves

The window has a native half and a page half. The native half owns the operating system. The page half owns every pixel a person sees. The header of `ui/mod.rs` states the split in one sentence: "The system's own WebKit in a native window: AppKit through objc2 on the Mac (`mac.rs`), GTK on Linux (`gtk.rs`). No UI framework and no bundled browser" (`crates/kiri/src/ui/mod.rs:1-5`).

| The native shell owns | The page owns |
|---|---|
| The window, its size, its chrome and its title bar | Every visible control, list, tab and dialog |
| The menu bar, the tray icon and the dock icon | The sidebar, the status bar and the toasts |
| The webview and its JavaScript evaluation | The stylesheet, the layout and the theme colours |
| File and folder dialogs | The terminal emulator, xterm.js |
| The clipboard, through `pbcopy`, `pbpaste` or GTK | The language lookup, `tr()` in the page |
| The engine thread and its socket client | The command strings it sends |
| Window drag and zoom | Keyboard shortcuts inside the page |

The native half is small in code. `mac.rs` is 987 lines and `gtk.rs` is 545 lines. Both contain the same entry points: `run`, `eval`, `quit`, `copy`, `paste`, `drag`, `zoom` and the dialogs. `index.html` is 12,629 lines.

The build selects the native half by target. On macOS, `mac.rs` is the `window` module. On Linux, `gtk.rs` is the `window` module. The rest of `ui/mod.rs` compiles once for both (`crates/kiri/src/ui/mod.rs:20-42`):

```rust
#[cfg(target_os = "macos")]
mod mac;
#[cfg(target_os = "macos")]
use mac as window;
#[cfg(target_os = "linux")]
mod gtk;
#[cfg(target_os = "linux")]
use gtk as window;
pub use window::run;
```

Windows is not in that `#[cfg]` selection. Its window is `crates/kiri-win/src/app.rs`, which includes the same `PAGE` and calls the same `assemble::page` (`app.rs:49`, `app.rs:60-62`). A shim injected before the page defines `window.webkit.messageHandlers.kiri.postMessage` over `chrome.webview.postMessage`, so the page's `send` helper is unchanged (`app.rs:76-88`). Events go through `Handle::eval(self, js: String)` (`app.rs:118`). The engine thread is `crates/kiri-win/src/engine.rs`, the terminal uses a Windows pseudo console in `crates/kiri-win/src/term.rs`, the tray is the notification area (`app.rs:32`), and first-run setup is `setup.html` and `setup.rs`.

The page itself is a compile-time constant. `mod.rs` includes it into the binary:

```rust
const PAGE: &str = include_str!("index.html");
```

That line is `crates/kiri/src/ui/mod.rs:59`. The constant is the raw page. `assemble::page` turns it into the string at run time, when the window makes its webview. The page does not live on disk after the build. It does not come from a web server. It is part of the executable.

The engine thread is the window's command path to the daemon; a separate watch thread reads the daemon's event stream. The daemon owns the Virtual Machine (VM) and the Docker Engine Application Programming Interface (API). The engine thread waits on its channel with a two-second timeout (`TICK`); each timeout runs the VM panel, and every thirty seconds (`LIST_EVERY`) it also sends the lists. A page command or a daemon event wakes it earlier (`mod.rs:62-65`, `mod.rs:236-240`).

## 2. The bridge protocol

The bridge has two directions. The page sends commands up. The engine sends events down. Both directions use JSON text, never a network port.

The page sends a command with one call. The window's header gives the canonical example, `webkit.messageHandlers.kiri.postMessage('{"cmd":"start"}')` (`crates/kiri/src/ui/mod.rs:4-6`). The page wraps that call in a helper:

```js
const send = (cmd, extra = {}) => window.webkit?.messageHandlers?.kiri?.postMessage(JSON.stringify({ cmd, ...extra }));
```

That helper is `crates/kiri/src/ui/index.html:2645`. A command is an object with a `cmd` field; extra fields carry the target and arguments. An action on a container is one object: `{"cmd":"container","action":"start","id":"…"}`. The answer begins with a literal event: `{"type":"state","state":"booting"}`.

On macOS, a `WKScriptMessageHandler` named `kiri` receives the text (`crates/kiri/src/ui/mac.rs:136-144`, `crates/kiri/src/ui/mac.rs:679-706`). Its callback passes the text to `super::handle`:

```rust
unsafe impl WKScriptMessageHandler for MessageHandler {
    #[unsafe(method(userContentController:didReceiveScriptMessage:))]
    fn did_receive(&self, _controller: &WKUserContentController, message: &WKScriptMessage) {
        let body = unsafe { message.body() };
        let Ok(text) = body.downcast::<NSString>() else { return };
        let ivars = self.ivars();
        let text = text.to_string();
        super::handle(&text, &ivars.tx, ivars.autostart, ivars.view.as_deref());
    }
}
```

The excerpt is inside the `define_class!` block for `MessageHandler`, and the native entry point is `pub(super) fn eval(js: String)` (`crates/kiri/src/ui/mac.rs:436`). On Linux, WebKitGTK has the same message handler under the same name. The registration and the callback are one short block (`crates/kiri/src/ui/gtk.rs:97-112`):

```rust
let content = UserContentManager::new();
content.add_script(&UserScript::new(SHIM, UserContentInjectedFrames::TopFrame, UserScriptInjectionTime::Start, &[], &[]));
content.register_script_message_handler("kiri");
content.connect_script_message_received(Some("kiri"), move |_, message| {
    if let Some(text) = message.js_value().map(|v| v.to_str()) {
        let text = text.to_string();
        super::handle(&text, &tx, autostart, view.as_deref());
    }
});
```

On Linux a user script runs before the page's own scripts. It sets `window.KIRI_OS` (a global that names the platform) to `"linux"` (`crates/kiri/src/ui/gtk.rs:39-40`, `crates/kiri/src/ui/gtk.rs:99`). Here `message.js_value()` returns an optional JavaScript value, and `to_str()` gives its text.

Windows also needs the `webkit` object. A shim injected before the page supplies it over `chrome.webview.postMessage`, so the page's `send` helper is unchanged (`crates/kiri-win/src/app.rs:76-88`):

```js
window.webkit = { messageHandlers: { kiri: { postMessage: m =>
  window.chrome.webview.postMessage(typeof m === "string" ? m : JSON.stringify(m)) } } };
```

The page receives events through a global object. `window.kiri` has one method, `on`, with a switch on `e.type` (`crates/kiri/src/ui/index.html:8762`). The host sends each event as JavaScript. The sender is one function (`crates/kiri/src/ui/mod.rs:186-190`):

```rust
/// Delivers one JSON event to the page. Callable from any thread.
fn emit(json: String) {
    window::eval(format!("window.kiri && kiri.on({json})"));
}
```

`emit` is safe to call from any thread. The platform's `eval` moves the work to the main thread. On macOS it uses `DispatchQueue::main().exec_async` (`crates/kiri/src/ui/mac.rs:436`). On Linux it uses `glib::MainContext::default().invoke` (`crates/kiri/src/ui/gtk.rs:249`). The guard `window.kiri &&` means an early event cannot fail if the page is not ready.

The page receives each event at that one object. Its `on` method switches on the event type:

```js
window.kiri = {
  on(e) {
    switch (e.type) {
      case "state": setVm(e.state, e.error); break;
```

Those four lines are the start of the handler at `crates/kiri/src/ui/index.html:8762-8766`.

The whole round trip looks like this:

```mermaid
sequenceDiagram
    participant P as Page index.html
    participant W as Native webview
    participant E as Engine thread
    participant D as kiri daemon
    P->>W: postMessage JSON with cmd start
    W->>E: Cmd Start on the channel
    E->>D: POST kiri wake on the socket
    D-->>E: JSON answer
    E->>D: GET info and lists
    D-->>E: JSON lists
    E-->>W: eval calls kiri on
    W-->>P: event object with type lists
```

The two paths are separate: a command goes through a Rust channel, and an event through JavaScript evaluation. The page therefore never blocks on a slow engine call, and worker threads never touch the webview.

## 3. The command set

`handle` deserialises the text into `PageCmd` and matches on `cmd` (`crates/kiri/src/ui/mod.rs:2151-2160`). `PageCmd` has seven fields (`crates/kiri/src/ui/mod.rs:126-145`). The `id` field accepts a string or a number, because a share has a number and a container has a string (`crates/kiri/src/ui/mod.rs:147-154`). Each arm turns the page's command into a `Cmd` value and sends it on the channel; `Cmd` is defined at `crates/kiri/src/ui/mod.rs:68-99`. Its variants are `Start`, `Stop`, `Connect`, `Quit`, `Refresh`, `Pull`, `RemoveImage`, `Run`, `Container`, `RemoveVolume`, `RemoveNetwork`, `About`, `Domains`, `TakeSocket`, `Ports` and `Env`.

| `PageCmd` field | Type | Meaning |
|---|---|---|
| `cmd` | string | the command name |
| `name` | string | a target, or a subcommand for `term` |
| `id` | string, from text or number | a container identifier or a share number |
| `action` | string | a verb for `container` and `k8s` |
| `ports` | JSON value | published ports |
| `path` | string | a path in a container, or a command line |
| `value` | JSON value | the arguments |

The fields follow no single rule. `container` and `k8s` put a verb in `action`; `term` puts its subcommand in `name` and its session in `id`; most other commands put a target in `name`.

Text that is not valid JSON is logged with `diag::warn!`. A valid command with an unknown name reaches the final `_ => Ok(())` arm and does nothing (`crates/kiri/src/ui/mod.rs:2154-2156`, `crates/kiri/src/ui/mod.rs:3105`).

The commands divide into families.

| Family | Commands |
|---|---|
| Engine and VM | `start`, `stop`, `refresh`, `restartengine`, `restartvm`, `about`, `usecontext`, `dockersock`, `takesocket`, `domains`, `https` |
| Containers | `container` with `action` of `start`, `stop`, `restart`, `pause`, `unpause` or `remove`; `inspect`, `logs`, `logsstop`, `stats`, `statsstop`, `lastlogs`, `exec`, `terminal`, `files`, `preview`, `download`, `reveal`, `listening` |
| Container settings | `ports`, `env` |
| Images | `pull`, `cancelpull`, `hubsearch`, `hubtags`, `rmi`, `run`, `scan`, `scanhistory`, `scanopen`, `savesbom`, `imagelayers`, `advisory` |
| Volumes, networks, builds | `rmvol`, `rmnet`, `builds`, `build`, `rmbuild`, `buildlayers`, `buildprune`, `buildwith`, `buildersettings`, `setbuildersettings` |
| Compose | `composeprojects`, `composefile`, `composeplan`, `composeapply`, `composelogs`, `composeforget`, `composecancel`, `composerestore`, `composeaction`, `composeopen` |
| Kubernetes | `k8s` with `action` of `list`, `start`, `stop`, `deletecluster`, `set`, `manifests`, `delete`, `logs`, `logsstop` or `copy` |
| Share (public links through Kiri's edge, `15-share.md`) | `shares`, `share`, `k8sshare`, `shareusage`, `sharetraffic`, `sharetunnels`, `sharestop`, `sharebrowse`, `unshare`, `shareopen`, `sharelogin`, `sharecancel`, `sharelogout` |
| Registries | `logins`, `login`, `logout`, `weblogin`, `webloginopen`, `webloginmfa`, `webloginsso`, `weblogincancel`, `awsprofiles` |
| Terminal | `term` with `name` of `shells`, `open`, `input`, `resize`, `close`, `closeall`, `copy`, `paste` or `link` |
| Settings | `setpref`, `fonts`, `proxy`, `setproxy`, `registryconfig`, `setregistryconfig`, `routerports`, `setrouterports`, `resources`, `setresources`, `vmnet`, `setvmnet`, `shellpath`, `setshellpath`, `uninstall` |
| Storage | `storage`, `volumesizes`, `storagepick`, `storagecheck`, `storagemove`, `storagereset`, `storageretry`, `storageremoveold`, `storagereclaim`, `storageprune` |
| Import | `importsources`, `inventory`, `import` |
| Updates | `updatecheck`, `updatedownload`, `updatecancel`, `updaterestart`, `updatenotes` |
| Diagnostics | `diaglogs`, `diagreport`, `diagsend`, `diagcrashes`, `diagsendcrash`, `diagfolder` |
| Window and page | `ready`, `drag`, `zoom`, `closewindow`, `copy`, `langwords`, `open`, `needs`, `usb`, `usbattach`, `usbdetach`, `toolsretry` |
| Onboarding | `onbcheck`, `onbfix`, `onbskip`, `onbopen`, and on Linux `onblogout` and `onbrestart` |

Some arms send no `Cmd`. `drag`, `zoom`, `closewindow` and `copy` call the native window directly, because they act on the window itself. The `term` subcommands `copy`, `paste` and `link` use the native clipboard and opener before `term::handle` runs (`crates/kiri/src/ui/mod.rs:2438-2456`).

Most arms translate and send. The engine thread does the work; its `Start` arm shows the shape (`crates/kiri/src/ui/mod.rs:246-274`):

```rust
Ok(Cmd::Start) => {
    emit(state("booting", None));
    match ensure_daemon().and_then(|()| expect_ok(client::request("POST", "/kiri/wake", None))) {
        Ok(()) => {
            std::thread::spawn(setup::ensure_builder);
            refresh(&mut connected);
        }
        Err(e) => {
            diag::warn!("action failed", action = "start", error = e);
            emit(state("stopped", Some(&e.to_string())));
        }
    }
}
```

A lifecycle command sends a page state first, calls the engine, and sends the lists after. On Linux `ensure_daemon` returns the service error, so this arm reports the `systemctl` command instead of starting the daemon.

The events are a matching vocabulary, built by Rust and switched by the page.

| Event type | Meaning |
|---|---|
| `state` | the VM is `booting`, `running`, `asleep`, `stopping` or `stopped` |
| `vm` | memory target, used and ceiling in mebibytes (MiB), stall percent, Out Of Memory (OOM) kills, Central Processing Unit (CPU) count and percent, running containers, and the engine's memory in kibibytes (KiB) |
| `lists` | containers, images, volumes and networks, each with a brand icon |
| `volumesizes` | disk use for each named volume |
| `usage` | the window's own memory and CPU, for the status bar |
| `status` | the engine's status line in the page |
| `inspect`, `logs`, `logs-end`, `stats`, `stats-end`, `lastlogs`, `listening` | the container page |
| `files`, `preview`, `exec`, `needs` | the container's files, a one-line command, and an image's start-up needs |
| `term` | the terminal's `shells`, `data`, `exit` or `paste` |
| `pull`, `pulled`, `removed`, `ran`, `startfailed` | image and run results |
| `hub` | Docker Hub search or tag results |
| `scanprogress`, `scanresult`, `scanhistory` | image security scans |
| `builds`, `build`, `buildlayers`, `buildwith`, `buildersettings`, `buildpruned` | BuildKit history, a build's steps, its layers, the builder choice and its settings |
| `importsources`, `inventory`, `importstep`, `importdone` | import from OrbStack or Docker Desktop |
| `usb`, `usbdone` | the host's Universal Serial Bus (USB) devices, and Attach or Detach results |
| `fonts`, `tools` | installed fonts, and the bundled command-line tools |
| `notice` | a toast, with an optional operation identifier and action |
| `detail`, `view`, `prefs`, `textsize`, `closekey` | window navigation and settings |
| `composeprojects`, `composefile`, `composeplan`, `composeapply`, `composelogs`, `composeopened`, `composerestored`, `composeaction` | Compose |
| `k8s` | pods and services |
| `share`, `shares`, `shareaccount`, `shareusage`, `sharetraffic`, `sharetunnels`, `sharelogin` | Share |
| `logins`, `login`, `weblogin`, `awsprofiles` | registries |
| `onboarding` | the setup checklist |
| `langpick`, `welcome`, `starprompt`, `buildask` | first-run and one-time cards |
| `update`, `updatestate`, `updateprogress`, `updateready`, `updateerror`, `updatecancelled` | updates |
| `enginerestarted`, `enginestale`, `vmrestarted`, `usedcontext`, `domains`, `dockersock` | engine and network state changes |
| `diaglogs`, `diagreport`, `diagsend`, `diagcrashes`, `diagsendcrash`, `lastcrash` | diagnostics |
| `storage`, `storagecheck`, `storagereclaimed`, `storagepruned` | storage |
| `proxy`, `registryconfig`, `routerports`, `resources`, `vmnet`, `shellpath` | settings |

Three commands are narrow. `open` opens only a local container address, a Docker rule page, or one of a fixed list of Kiri links (`mod.rs:3006-3013`); the page cannot open an arbitrary Uniform Resource Locator (URL). `copy` accepts at most 4096 bytes. The terminal's `link` accepts only Hypertext Transfer Protocol (HTTP) and Hypertext Transfer Protocol Secure (HTTPS) through `termwire::web_link` (`termwire.rs:58-61`). Every other command is one of the fixed names above, so the page cannot invent a new kind of action.

## 4. View assembly

`assemble.rs` turns `index.html` into the exact string the webview loads. The entry point is one function:

```rust
pub fn page(index: &str, lang: Option<&str>) -> String {
    let mut js = String::with_capacity(XTERM_JS.iter().map(|s| s.len() + 1).sum());
    for part in XTERM_JS {
        js.push_str(part);
        js.push('\n');
    }
    without_indent(&without_js_comment_lines(&without_css_comments(index)))
        .replacen("/*ICONS*/", ICONS_JS, 1)
        .replacen("/*LANGSTEP*/", LANGSTEP_JS, 1)
        .replacen("/*XTERM_CSS*/", XTERM_CSS, 1)
        .replacen("/*XTERM_JS*/", &js, 1)
        .replacen("/*LANG*/", &super::lang::boot_js(lang), 1)
        .replacen("/*STRINGS*/{}", &super::lang::strings_js(super::lang::resolve(lang)), 1)
}
```

That is `crates/kiri/src/ui/assemble.rs:30-44`. Six placeholders become content: the brand icons, the language step, the terminal stylesheet, four terminal scripts, the system language list and one language's words.

Four passes run before the splice. `without_css_comments` deletes CSS comments, keeps markers such as `/*XTERM_CSS*/`, and runs `tight_css`, which removes space after `;` and `{` and before `{` outside strings and custom properties (`assemble.rs:65-121`). `without_js_comment_lines` removes only whole lines starting `// `, so a `//` in a string or URL is safe (`assemble.rs:166-176`). `without_indent` trims lines its scanner reads as code, leaving strings, templates, comments, regular expressions and markup such as `<pre>` alone (`assemble.rs:322-355`).

With xterm.js and the English keys the page is about 1.5 million UTF-16 units; one language adds 40 to 60 thousand, and all of them about 2 million to every start (`assemble.rs:13-18`). The test ceiling of 8,000,000 units is only a guard (`assemble.rs:573-578`). The real cost is memory and parse time, so the page carries only the language it opens with.

A single file is better than a web server for three reasons. First, there is no server to bind or shut down: macOS calls `loadHTMLString_baseURL` with no base address (`crates/kiri/src/ui/mac.rs:152`), and Linux calls `load_html` (`crates/kiri/src/ui/gtk.rs:130`). Second, there is no reachable site to protect; a local server would expose the UI to any process and need a token. Third, the page and the code cannot drift, because the page is inside the binary.

Windows uses the same function; `kiri-win` includes `ui/assemble.rs` by path, so the page is identical on all three systems (`crates/kiri/src/ui/assemble.rs:1-5`). WebView2 needs a URL, so Kiri answers `https://kiri.invalid/` from an in-process `add_WebResourceRequested` handler, and the page has that origin (`crates/kiri-win/src/page.rs:1-30`). `.invalid` never resolves, the handler answers only that address, and no server listens. `NavigateToString` is limited to about 1.57 megabytes of UTF-8, so it now loads only the small error page (`crates/kiri-win/src/page.rs:5-11`).

## 5. The terminal

The terminal is a real shell on a real Pseudo-Terminal (PTY), drawn by xterm.js in the page. The emulator is xterm.js 6.0.0 with the fit, search and web-links add-ons, vendored unmodified under `crates/kiri/src/ui/xterm/` (`crates/kiri/src/ui/assemble.rs:24-26`).

The wire format is shared by every platform and lives in `termwire.rs`. Its header gives the full vocabulary (`crates/kiri/src/ui/termwire.rs:6-10`):

```text
The page sends {"cmd":"term","name":ACTION,"id":SESSION,"value":…}:
shells; open with {shell, cols, rows}; input with the bytes typed
(base64); resize with {cols, rows}; close; closeall when the page
starts; paste; and copy with the text. The app answers with events of
type term: shells, data (output, base64), exit, paste.
```

Output and input travel as base64. A read can end in the middle of a UTF-8 character, and a program can send bytes that are not text at all (`crates/kiri/src/ui/termwire.rs:12-13`). Two small guards keep the page honest. A session name must be short and alphanumeric: `!id.is_empty() && id.len() <= 16 && id.bytes().all(|b| b.is_ascii_alphanumeric())` (`crates/kiri/src/ui/termwire.rs:27-29`). A size is clamped to 2 through 1000, with defaults of 80 columns and 24 rows (`crates/kiri/src/ui/termwire.rs:32-35`).

The host side is `term.rs`. One session holds the master side of the PTY, the shell's process identifier, an input channel, a done flag and the last size (`crates/kiri/src/ui/term.rs:22-33`). A single mutex-guarded map holds every session (`crates/kiri/src/ui/term.rs:35-39`). `term::handle` has six arms:

```rust
pub fn handle(action: &str, id: &str, value: &Value, emit: fn(String)) {
    match action {
        "shells" => { let (list, default) = shells(); emit(termwire::shells(&list, &default)); }
        "open" if termwire::valid_id(id) => { /* only a shell from the list */ }
        "input" => { if let Some(bytes) = value.as_str().and_then(termwire::unb64) { /* send */ } }
        "resize" => { /* TIOCSWINSZ, then keep_size */ }
        "close" => { if let Some(s) = with(|s| s.remove(id)) { end(&s); } }
        "closeall" => { for (_, s) in with(std::mem::take) { end(&s); } }
        _ => {}
    }
}
```

The `open` value carries the shell identifier in `shell` and the session identifier in `id`. The host looks the shell identifier up in its own list. If it is unknown, the host uses the default shell. The page can never name a program (`crates/kiri/src/ui/term.rs:48-56`). The list comes from `/etc/shells`, plus Homebrew's folders, minus a fixed set: `nologin`, `false`, `true`, `rbash`, `git-shell`, `screen`, `tmux` and `sh` (`crates/kiri/src/ui/term.rs:199-230`). The user's own login shell comes first.

A new PTY uses `posix_openpt`, `grantpt` and `unlockpt`; `ptsname_r` on Linux, or `ptsname` on macOS, gives the slave's path (`crates/kiri/src/ui/term.rs:266-301`). The parent opens that path with `O_NOCTTY` and gives the child clones as stdin, stdout and stderr with `Stdio::from` (`crates/kiri/src/ui/term.rs:343-365`), so no `dup2` is needed and the window process does not acquire the PTY as its controlling terminal. The child calls `setsid` and `ioctl(TIOCSCTTY)`, so the shell leads its own session and process group (`crates/kiri/src/ui/term.rs:366-376`):

```rust
unsafe {
    cmd.pre_exec(|| {
        if libc::setsid() < 0 || libc::ioctl(0, libc::TIOCSCTTY as _, 0) < 0 {
            return Err(std::io::Error::last_os_error());
        }
        Ok(())
    });
}
```

Input goes through a channel to a writer thread, so "a shell that stops reading can't hold up the window" (`term.rs:386-396`). Output comes from a reader thread that asks for 64 kilobytes at a time (`term.rs:412-436`). Closing sends a hang-up signal to the process group, then a kill signal after two seconds if the group remains, which reaches a background job (`term.rs:91-105`).

A resize is `ioctl(TIOCSWINSZ)` on the master (`crates/kiri/src/ui/term.rs:310-314`). On macOS a resize that arrives as a command finishes is accepted and then put back. `keep_size` reads the size again at 1, 2, 4, 8, 16 and 32 milliseconds and sets it again if it moved back, unless the session's stored size changed (`crates/kiri/src/ui/term.rs:309-334`).

The guest side of a container terminal is not here. The container's own shell starts in the guest, and `09-container-start.md` explains that path. The window's terminal is a host shell, with Kiri's tools first on the `PATH` (`crates/kiri/src/ui/term.rs:251-263`).

Windows uses a Console Pseudo-Terminal (ConPTY) instead of a Unix PTY. It includes `termwire.rs` unchanged, so the page and the wire protocol are identical (`crates/kiri/src/ui/termwire.rs:1-4`).

## 6. The engine thread and the way back to the page

The native window owns one thread that speaks to the daemon. `engine(rx: Receiver<Cmd>, tx: Sender<Cmd>)` receives commands and sends the lists to the page (`crates/kiri/src/ui/mod.rs:230`). `run` creates the channel and the thread, then starts the window (`crates/kiri/src/ui/mac.rs:60-62`, `crates/kiri/src/ui/gtk.rs:51-53`). The same sender goes to the event watch thread, which sends `Cmd::Refresh` on it. The lists themselves reach the page only through `emit`.

The engine thread follows the daemon's event stream on a second thread named `kiri-ui-events` (`crates/kiri/src/ui/mod.rs:397-410`). Each event on that stream becomes one `Cmd::Refresh`. When the daemon is not alive, the loop sleeps one second and tries again. When the daemon returns, the lists appear again without a click.

Events arrive in bursts. A create, a start and a network attach can arrive within milliseconds. The `Refresh` arm collects further refreshes for 60 milliseconds and then sends one list update. Any other command ends the burst and runs next, so a `container` command that arrives inside the burst is not lost (`crates/kiri/src/ui/mod.rs:277-291`).

The page is not the only consumer. The menu bar and the tray icon read the same `MenuState`: the VM state and up to twelve running containers, with a local address when the container publishes a port (`crates/kiri/src/ui/mod.rs:157-165`). `refresh` writes that state before it sends the lists (`crates/kiri/src/ui/mod.rs:1584-1594`).

`hub.rs` is not the bridge. It is the Docker Hub suggestion cache: it answers `hubsearch` and `hubtags`, keeps answers in `~/Library/Caches/Kiri/hub.json`, treats one as fresh for 24 hours and keeps 300 per kind (`crates/kiri/src/ui/hub.rs:1-4`, `crates/kiri/src/ui/hub.rs:12-15`). It emits the cached answer first and then a fresh one, so a search seen before appears at once (`crates/kiri/src/ui/hub.rs:152-172`). The bridge is the command channel plus `emit`.

A background thread reaches the page because `emit` is the only door, and it defers to the main thread. macOS keeps the webview in a thread-local, touched only on the main queue. `QUEUED` is a `RefCell<Option<Vec<String>>>`: `Some(Vec::new())` while a new page loads; `ready` takes it and evaluates each script in order (`mac.rs:32-37`, `mac.rs:436-452`). There is no bound. Linux uses the same shape with `glib::MainContext::invoke` (`gtk.rs:34-36`, `gtk.rs:249-265`). No worker thread touches a webview directly.

## 7. The Linux tray icon

On Linux the tray icon uses the Status Notifier Item (SNI) protocol over the Desktop Bus (D-Bus). The menu uses `com.canonical.dbusmenu`. Both run on GTK's own main loop through `gio`, with no extra crate (`crates/kiri/src/ui/sni.rs:1-3`).

The item is available only when a watcher accepts it. Kiri exports `org.kde.StatusNotifierItem` at `/StatusNotifierItem` and `com.canonical.dbusmenu` at `/MenuBar`, then watches `org.kde.StatusNotifierWatcher` on the session bus (`crates/kiri/src/ui/sni.rs:48-62`). `tray_available()` is true only after `RegisterStatusNotifierItem` succeeds, and false again when the watcher leaves the bus (`crates/kiri/src/ui/sni.rs:214-240`, `crates/kiri/src/ui/sni.rs:320-343`).

In `run`, the delete event checks the flag. With a tray, the window hides and, when Settings → Closing the window is Close, releases its webview too. Without a tray, it sends `Cmd::Quit` and ends `kiri ui` (`gtk.rs:79-88`). The header's rule: "the window never hides behind a tray icon that isn't there" (`sni.rs:11-14`).

The menu matches the macOS menu bar item. It has the VM state, up to twelve running containers, Open Kiri, Start, Stop and Quit Kiri. The identifiers are fixed constants (`crates/kiri/src/ui/sni.rs:65-77`):

```rust
const ID_ROOT: i32 = 0;
const ID_STATE: i32 = 1;
const ID_SEP_TOP: i32 = 2;
const ID_EMPTY: i32 = 3;
const ID_MORE: i32 = 4;
const ID_SEP_MID: i32 = 5;
const ID_OPEN: i32 = 6;
const ID_START: i32 = 7;
const ID_STOP: i32 = 8;
const ID_SEP_BOT: i32 = 9;
const ID_QUIT: i32 = 10;
const ID_CONTAINER: i32 = 100;
const MAX_CONTAINERS: usize = 12;
```

`menu_entries` builds the list from `MenuState`. A container with a local address shows its name and address. A click on a container shows the window and sends a `detail` event for that container (`crates/kiri/src/ui/sni.rs:468-530`).

The fallback is graceful in both directions. If the tray host goes away while the window is hidden, `tray_gone` shows the window again (`crates/kiri/src/ui/gtk.rs:289-299`).

## 8. The macOS menu bar and the window chrome

The macOS window is AppKit through `objc2`. `run` sets the activation policy to `Regular`, sets the dock icon, installs the main menu, installs the menu bar item and creates the window (`crates/kiri/src/ui/mac.rs:64-87`).

The window is 1280 by 800 points, and never more than nine tenths of the screen. Its minimum is 760 by 480 (`crates/kiri/src/ui/mac.rs:90-122`). It uses `FullSizeContentView`, a transparent title bar and a hidden title. The page draws its own header. The title only names the window in Mission Control. The traffic lights (the close, minimise and zoom buttons) are placed inside a 44-point strip (`crates/kiri/src/ui/mac.rs:210`, `crates/kiri/src/ui/mac.rs:227`).

The main menu carries the standard shortcuts: Check for Updates…, Settings… (Command-comma), Hide, Close Window and Quit; the text keys in Edit; Actual Size, Zoom In and Zoom Out in View (`mac.rs:363-418`). Close Window sends `{"type":"closekey"}` to the page first (`mac.rs:817-820`). The page closes the terminal pane if the terminal has focus; otherwise it sends `{"cmd":"closewindow"}`, and the host defers `performClose` to the next main-queue turn, so the page is not released in its own callback (`mac.rs:506-515`).

The dock icon obeys the same rule as the Linux tray. When the last window closes, the app switches to `Accessory`, so the dock icon goes and Kiri lives in the menu bar. Open Kiri in the menu bar item brings the window and the dock icon back (`crates/kiri/src/ui/mac.rs:731-743`, `crates/kiri/src/ui/mac.rs:795-800`). Quit sends `Cmd::Quit` and joins the engine thread. The daemon keeps running and sleeps when idle (`crates/kiri/src/ui/mac.rs:744-770`).

The menu bar item is a 22 by 18 template image, which macOS tints (`mac.rs:271-300`). Its menu is rebuilt each time it opens: the VM line, up to twelve containers, "and N more…", Open Kiri, Settings…, Start or Stop Linux VM, and Quit Kiri (`mac.rs:867-915`). A container item's tag maps back to the container the menu drew (`mac.rs:846-864`).

The page covers the title bar, and WebKit does not honour CSS drag regions. The page asks for a drag on mouse-down over the empty part of the title bar. The host starts it from the last real press, and only while the button is still held, so a quick click cannot hold the window (`crates/kiri/src/ui/mac.rs:475-504`).

The setup checklist is `macsetup.rs`. It reports the steps that `setup::first_launch` could not do: `context`, `commands` and `login` (`crates/kiri/src/setup.rs:136`). `commands` and `login` are optional. The event is `{"type":"onboarding","os":"mac",…}`. `ready` is true only when `context` passed, because without it plain `docker` cannot reach Kiri (`crates/kiri/src/ui/macsetup.rs:12-39`).

## 9. Compose grouping

The Compose view groups containers by project. A container belongs to a project through its labels (`crates/kiri/src/ui/compose.rs:40-44`):

```rust
const PROJECT: &str = "com.docker.compose.project";
const SERVICE: &str = "com.docker.compose.service";
const WORKDIR: &str = "com.docker.compose.project.working_dir";
const FILES: &str = "com.docker.compose.project.config_files";
const ENV_FILES: &str = "com.docker.compose.project.environment_file";
```

`projects` reads `/containers/json?all=1` and groups by the `PROJECT` label. A container with no label is skipped. The newest container supplies the working directory, files and environment files. Members are sorted by service name, then container name (`crates/kiri/src/ui/compose.rs:71-108`):

```rust
pub fn projects(containers: &Value) -> Vec<Project> {
    let mut by: BTreeMap<String, Project> = BTreeMap::new();
    let mut newest: HashMap<String, i64> = HashMap::new();
    for c in containers.as_array().into_iter().flatten() {
        let label = |k: &str| c["Labels"][k].as_str().unwrap_or_default().to_owned();
        let name = label(PROJECT);
        if name.is_empty() { continue; }
        // the newest container supplies dir, files and env files
        // every container adds a Member
    }
    let mut out: Vec<Project> = by.into_values().collect();
    for p in &mut out {
        p.members.sort_by(|a, b| a.service.cmp(&b.service).then(a.name.cmp(&b.name)));
    }
    out
}
```

This is an excerpt: the loop body that fills `by` is summarised by its comments, and the function returns `out`.

The project name is the label value, the name Compose gave the project. For a file that has never run, the page sends a name and Kiri keeps the opened file in `~/.kiri/compose.json` (`mod.rs:174-177`). The name comes from the file's top-level `name:` when safe, never from a secret-named variable—one that `secret_name` reads as a credential, such as `POSTGRES_PASSWORD` (`compose.rs:1055`). When it would, Kiri uses the folder's name and says so (`compose.rs:521-552`, `compose.rs:620-631`).

What a compose file means comes from `docker compose config --format json`, not a second parser. That keeps extends, overrides, profiles and `.env` interpolation as Compose defines them (`crates/kiri/src/ui/compose.rs:6-12`). Apply writes the page's draft back to the project's own compose file, then runs `docker compose up -d`, so only changed services are recreated (`crates/kiri/src/ui/compose.rs:1-5`).

`composetech.rs` gives each service a logo and a role, such as Database or Cache. It tries the build context first (the Dockerfile's FROM lines, then the folder's manifests), then the image's environment and start command, then a distroless or scratch image's own build information (`composetech.rs:6-18`). The result is cached per Dockerfile or image, so the list costs nothing after the first look.

## 10. Needs and onboarding

Two features produce checklists, in different files.

`needs.rs` is the Run-time check. Before Run, the page asks what the image needs. Kiri reads `/images/{name}/json`. `script_of` skips init wrappers (`tini`, `dumb-init`, `gosu`, `su-exec`, `catatonit`) and their flags; a shell with `-c` makes the next argument the script text, any other command its path (`needs.rs:61-88`). `read_script` tries the absolute path, the working directory or each `PATH` directory, reads `/containers/{id}/archive?path=…`, follows a symlink up to four times, and accepts the file only if its first line starts with `#!` and contains `sh` (`needs.rs:90-118`). A scratch image has no such script, so the event carries no `vars`. Kiri creates a container with `Entrypoint: ["true"]`, reads the script, then removes it (`needs.rs:41-59`). The scanner counts only checks that stop the script: a `[ -z "$VAR" ]` block that exits or calls a function that exits, and `${VAR:?message}` (`needs.rs:335-427`). It also records alternatives, such as Postgres's `POSTGRES_HOST_AUTH_METHOD=trust`. The event is `{"type":"needs","image":…,"id":…,"vars":[…]}` (`needs.rs:31-39`).

The onboarding checklist is separate. On Linux it is `linux::onboarding`. Each check is `ok`, `no` (fix it), `bad` (broken), `off` (waiting on an earlier check) or `restart` (after a new sign-in) (`linux.rs:235-246`). The checks are `engine`, `running`, `access`, `docker` and `builds`. `ready` means the engine is installed and this account can reach it; `complete` adds the optional `docker` and `builds` passing or skipped (`linux.rs:240-268`).

On macOS the checklist is `macsetup::checks`. It uses `crate::setup::FIRST_STEPS` and marks each step `ok` or `no` with an error message (`crates/kiri/src/ui/macsetup.rs:19-39`). Either platform shows the checklist only while `complete` is not true (`crates/kiri/src/ui/macsetup.rs:42-44`, `crates/kiri/src/ui/linux.rs:274-276`).

## 11. Usage and the memory panel

`usage.rs` measures what the window itself costs. It appears in the status bar beside the version. Its event is `{"type":"usage","mem":…,"cpu":…,"cores":…,"parts":[…]}`. Memory is in bytes. CPU is a percentage of one core, measured since the last look; the page divides by the core count (`crates/kiri/src/ui/usage.rs:25-59`):

```rust
pub fn event() -> String {
    let procs = procs();
    // ...
    json!({
        "type": "usage", "mem": mem, "cpu": round(cpu),
        "cores": std::thread::available_parallelism().map_or(1, |n| n.get()),
        "parts": parts.iter().map(|(name, mem, cpu, n)| json!({"name": name, "mem": mem, "cpu": round(*cpu), "n": n})).collect::<Vec<_>>(),
    }).to_string()
}
```

On macOS the parts are `Window`, `Page`, `Graphics`, `Network` and `Helpers`. WebKit's processes are children of launchd, macOS's service manager, so the code asks macOS which application each works for (`crates/kiri/src/ui/usage.rs:61-101`). Linux reads the tree from `/proc`.

The sidebar's memory panel is a different event: `vm_panel` reads `/info` and sends `type: "vm"` (`crates/kiri/src/ui/mod.rs:1622-1649`). Disk figures come from `storage` and `volumesizes`, not `usage.rs`.

## 12. The container detail page

A container's page has four tabs: Overview, Logs, Terminal and Files (`crates/kiri/src/ui/index.html:3561`). Each tab has its own data source and thread, so a slow container never stalls the window (`crates/kiri/src/ui/detail.rs:1-3`).

| Tab | Data source | Rust entry point |
|---|---|---|
| Overview | `GET /containers/{id}/json`, then `GET /containers/{id}/stats?stream=1` | `inspect`, `stats` (`crates/kiri/src/ui/detail.rs:34`, `crates/kiri/src/ui/detail.rs:135`) |
| Logs | `GET /containers/{id}/logs?follow=1` | `logs` (`crates/kiri/src/ui/detail.rs:43`) |
| Terminal | `exec sh -c` in the container, or the host's own terminal app | `exec`, `terminal` (`crates/kiri/src/ui/detail.rs:193`, `crates/kiri/src/ui/detail.rs:204`) |
| Files | files under `~/Kiri/<container>`; on macOS the engine mounts them with Network File System (NFS) | `files`, `preview`, `download`, `reveal` (`crates/kiri/src/ui/detail.rs:268`) |

The Logs tab streams and batches. Docker's log stream has an 8-byte frame header unless the container has a terminal. The reader strips the header and sends batches every 60 milliseconds or 400 chunks, so a chatty container cannot flood the page (`crates/kiri/src/ui/detail.rs:80-103`). One stream exists at a time; a generation counter silences a replaced one (`crates/kiri/src/ui/detail.rs:18-25`).

The Overview tab computes CPU as `(cpu_delta / sys_delta * 100).min(100)`, from the container's `total_usage` change and the host's `system_cpu_usage` change (`detail.rs:162-183`). That is a share of all CPUs; Docker's per-core figure reads 250 percent on a four-CPU engine.

The Files tab reads through a host mount: the engine mounts each container's root at `~/Kiri/<name>` (NFS on macOS); on Linux that folder is the storage. On macOS the mount must be present; if `~/Kiri` holds the person's files, Kiri leaves them alone and reports that the files are not mounted (`detail.rs:246-267`). `host_path` rejects an empty name, a name with `/` or a leading `.`, and any component that is not a plain name, so a request cannot leave that folder (`detail.rs:246-267`). A preview is 256 KiB of UTF-8 text; a larger file opens in Finder, and a binary file is reported (`detail.rs:28`, `detail.rs:305-314`).

## 13. Kubernetes, Share, logins, brands and Linux specifics

The Kubernetes section reads and writes through `kubectl` inside the `kiri-k8s` container, by the engine's exec API, so the Mac needs no `kubectl` and no kube configuration file (`k8s.rs:1-8`). The actions are `list`, `start`, `stop`, `deletecluster`, `set`, `manifests`, `delete`, `logs`, `logsstop` and `copy` (`k8s.rs:51-94`). Lists are read only while the node runs, and carry `X-Kiri-Background: 1`, so they do not wake an idle VM. `k8s_items.rs` turns `kubectl get pods,services -A -o json` into the page's rows (`k8s_items.rs:17-60`).

Share publishes a local port or container through Kiri's edge as a public URL; a tunnel is that live connection. `15-share.md` covers the protocol. The tunnels come from `crate::share`, the same library as `kiri share`, so the window and the command share one implementation (`sharing.rs:1-8`). Commands cover listing, opening, traffic, tunnels, stop, browse, close and sign-in. Events are `share`, `shares`, `shareaccount`, `shareusage`, `sharetraffic`, `sharetunnels` and `sharelogin`.

Registry sign-in is in `logins.rs` and `weblogin.rs`. `logins.rs` finds a sign-in as the `docker` Command Line Interface (CLI) does: `credHelpers`, then `credsStore`, then `auths` in `config.json`; it saves with the configured helper, or in the macOS Keychain or Windows Credential Manager, and a password never enters `config.json`, a log or an event (`logins.rs:1-8`). `weblogin.rs` uses the registry's own page: the `docker login` browser flow on a PTY, `gh auth`, or `aws` for Amazon Elastic Container Registry (ECR) (`weblogin.rs:1-19`). Its states are `code`, `waiting`, `done`, `failed`, `notool` and `sso`.

`brands.rs` is generated by `scripts/ui-icons.py`. It holds two sorted tables: `BRANDS` as (slug, colour, path) and `IMAGES` as (repository, slug) (`crates/kiri/src/ui/brands.rs:1-6`, `crates/kiri/src/ui/brands.rs:135`). `brand` looks up the full repository first, then its last part (`crates/kiri/src/ui/mod.rs:1725-1740`).

`linux.rs` makes the Linux window behave like a Linux program. The daemon is a systemd service, not something the window starts: `ensure_daemon` returns `linux::engine_down`, which names the command—log out and back in for a new group, `sudo systemctl restart kiri`, or `sudo systemctl enable --now kiri` (`mod.rs:1545-1558`, `linux.rs:1-15`). The GTK view is drawn on the CPU, not OpenGL, because WebKit's OpenGL compositing redrew the whole window for every animation and cost 26 percent of a core when idle (`gtk.rs:114-123`). `whole_frames` turns off `PropagateDamagingInformation`, because that feature made GTK 3 clear the rest of the view on every partial repaint (`gtk.rs:152-188`).

## 14. Languages

The window speaks 42 languages; the chosen one is the `lang` field in `~/.kiri/ui.json`. English is the key language and has no file. The other 41 each have one JSON file under `crates/kiri/src/ui/lang/` (`crates/kiri/src/ui/lang.rs:22-66`).

English is the key. Every entry in a translation file maps one English string to its translation. A word that is missing from a file stays English (`crates/kiri/src/ui/lang.rs:1-12`). `tr` makes that rule literal:

```rust
pub fn tr(lang: &str, en: &str) -> String {
    match maps().get(lang).and_then(|m| m.get(en)) {
        Some(w) if rtl(lang) => rtl_ready(w.clone()),
        Some(w) => w.clone(),
        None => en.to_owned(),
    }
}
```

That is `crates/kiri/src/ui/lang.rs:210-216`. The page has the same rule in its own `tr()`.

The key set is the union of every English key in every file, sorted once (`lang.rs:68-76`). Each language is a list in that order, `null` for a missing word. The page opens with the keys plus one language (`strings_js`). Another language arrives when the page sends `langwords`; the host evaluates `words_js`, which calls `kiriWords` with that language's words—JavaScript evaluation, not an event (`lang.rs:88-103`).

`resolve` turns the `lang` setting into a language tag. `"system"` reads the operating system's preferred languages; the first one that `lang_for` knows wins, and if none is known the window uses English (`crates/kiri/src/ui/lang.rs:143-149`). `lang_for` maps common variants: a `zh-Hant` tag, or Chinese written in Taiwan, Hong Kong or Macao, reads Traditional, any other Chinese reads Simplified, any Portuguese reads Brazilian, `in` reads Indonesian, `no` and `nn` read Norwegian Bokmål, and `ku-Arab` reads Central Kurdish (`crates/kiri/src/ui/lang.rs:117-140`).

Arabic, Persian and Central Kurdish read right to left; `rtl` names them (`lang.rs:175-177`). A right-to-left sentence that opens with a Latin name gets a right-to-left mark in front. A `{placeholder}` is filled as its own island, so a size or address keeps its order (`lang.rs:195-245`).

`should_ask` decides whether the first-start language card appears. It appears once on a fresh start, and after an update only for a person whose computer is in a language Kiri now speaks and who never picked one (`crates/kiri/src/ui/lang.rs:156-166`).

## 15. Lifetime

Three pieces keep a long-running window current.

`recheck.rs` asks for a newer release every six hours. The timer wakes every ten minutes, because a monotonic sleep stops while the computer sleeps. A laptop that wakes after a night therefore checks within minutes (`crates/kiri/src/ui/recheck.rs:1-16`, `crates/kiri/src/ui/recheck.rs:35-49`).

`lastlogs.rs` reads a stopped container's last lines, so the page can say why it stopped. The page gets 60 lines, the Logs tab 5000 lines (`crates/kiri/src/ui/lastlogs.rs:5-10`). The reader removes Docker's frame headers unless the container has a terminal (`crates/kiri/src/ui/lastlogs.rs:14-31`).

The daemon can die under the window. The watch thread notices that `client::alive()` is false, stops sending refreshes, and retries every second. `refresh` reports failure by clearing the connection flag, resetting the menu state to "Not running", and sending `state: stopped` (`crates/kiri/src/ui/mod.rs:1564-1601`). The page keeps its last lists and shows the stopped state. When the daemon returns, the next refresh replaces the lists with no user action.

Closing the window is not stopping Kiri. On macOS, Quit stops the engine thread and leaves the daemon running; on Linux without a tray, closing `kiri ui` quits the window, and the daemon keeps running as a system service. Only "Stop engine on quit" runs the full sequence: close the shares, stop the containers, write `~/.kiri/stopped`, and stop the daemon (`mod.rs:578-592`). The setting is `stopOnQuit` in `~/.kiri/ui.json`, off by default (`mod.rs:523-524`).

```mermaid
flowchart TD
    Alive["daemon answers ping"]
    Dead["daemon does not answer"]
    Watch["watch thread retries every second"]
    Refresh["refresh reads the lists"]
    Stopped["state stopped and menu Not running"]
    Lists["page keeps last lists"]
    Alive -->|"lists read"| Refresh
    Refresh -->|"sent to page"| Lists
    Dead -->|"retry every second"| Watch
    Watch -->|"still no answer"| Dead
    Watch -->|"daemon answers"| Alive
    Dead -->|"state event"| Stopped
    Stopped -->|"page shows"| Lists
```

## 16. Aha

**Aha:** The page is inside the binary, assembled at run time, and the window reaches the daemon only through the same JSON socket as the command line. That buys three things. One protocol: the window, `docker` and `kiri share` use one socket and one route set, so a route or a bug is shared, not duplicated. No second privileged path: the window gets no private channel, and the page sends strings that the host checks; macOS and Linux load the page from memory, and Windows answers `https://kiri.invalid/` from memory, with no server listening. One window on three platforms: all three load the same assembled page and share the modules mounted by path; only the shell differs—AppKit, GTK 3 or WebView2.

## Source map

| Claim | Source |
|---|---|
| window thesis, no framework, no bundled browser | `crates/kiri/src/ui/mod.rs:1-6` |
| platform module selection and `page` constant | `crates/kiri/src/ui/mod.rs:20-59` |
| `TICK` two seconds, `LIST_EVERY` thirty seconds | `crates/kiri/src/ui/mod.rs:62-65` |
| `PageCmd` fields and number-or-text identifier | `crates/kiri/src/ui/mod.rs:126-154` |
| `emit` and its main-thread deferral | `crates/kiri/src/ui/mod.rs:186-190`, `crates/kiri/src/ui/mac.rs:436`, `crates/kiri/src/ui/gtk.rs:249` |
| engine thread and event watch thread | `crates/kiri/src/ui/mod.rs:230`, `crates/kiri/src/ui/mod.rs:397-410` |
| burst refresh coalescing | `crates/kiri/src/ui/mod.rs:277-291` |
| command dispatch and unknown-command log | `crates/kiri/src/ui/mod.rs:2151-3105` |
| start and stop lifecycle arms | `crates/kiri/src/ui/mod.rs:246-274` |
| `WKScriptMessageHandler` on macOS | `crates/kiri/src/ui/mac.rs:679-706` |
| script message handler on Linux | `crates/kiri/src/ui/gtk.rs:97-112` |
| page `send` helper and `window.kiri.on` | `crates/kiri/src/ui/index.html:2645`, `crates/kiri/src/ui/index.html:8762` |
| assembly, splice points, stripping | `crates/kiri/src/ui/assemble.rs:20-44`, `crates/kiri/src/ui/assemble.rs:65-176`, `crates/kiri/src/ui/assemble.rs:322-355` |
| page size budget and test ceiling | `crates/kiri/src/ui/assemble.rs:13-18`, `crates/kiri/src/ui/assemble.rs:573-578` |
| single-file load calls | `crates/kiri/src/ui/mac.rs:152`, `crates/kiri/src/ui/gtk.rs:130` |
| Windows page address and resource handler | `crates/kiri-win/src/page.rs:1-30` |
| Windows shim, message handler and eval | `crates/kiri-win/src/app.rs:76-88`, `crates/kiri-win/src/app.rs:118`, `crates/kiri-win/src/app.rs:835-850` |
| Windows engine, terminal, tray and setup | `crates/kiri-win/src/engine.rs:1-6`, `crates/kiri-win/src/term.rs:1-5`, `crates/kiri-win/src/app.rs:32`, `crates/kiri-win/src/setup.rs:1-6` |
| file path validation and preview limit | `crates/kiri/src/ui/detail.rs:246-267`, `crates/kiri/src/ui/detail.rs:28` |
| CPU formula | `crates/kiri/src/ui/detail.rs:162-183` |
| terminal wire vocabulary | `crates/kiri/src/ui/termwire.rs:6-13`, `crates/kiri/src/ui/termwire.rs:27-64` |
| PTY creation, session, signals | `crates/kiri/src/ui/term.rs:22-39`, `crates/kiri/src/ui/term.rs:91-105`, `crates/kiri/src/ui/term.rs:266-281`, `crates/kiri/src/ui/term.rs:366-396` |
| macOS resize re-check | `crates/kiri/src/ui/term.rs:309-334` |
| Docker Hub cache | `crates/kiri/src/ui/hub.rs:1-20`, `crates/kiri/src/ui/hub.rs:152-172` |
| Linux tray protocol and fallback | `crates/kiri/src/ui/sni.rs:1-14`, `crates/kiri/src/ui/sni.rs:48-77`, `crates/kiri/src/ui/sni.rs:214-343` |
| GTK close behavior and tray-gone | `crates/kiri/src/ui/gtk.rs:79-88`, `crates/kiri/src/ui/gtk.rs:289-299` |
| macOS window chrome and menu | `crates/kiri/src/ui/mac.rs:90-122`, `crates/kiri/src/ui/mac.rs:363-418` |
| macOS activation and quit | `crates/kiri/src/ui/mac.rs:731-770` |
| macOS status item and fill menu | `crates/kiri/src/ui/mac.rs:271-300`, `crates/kiri/src/ui/mac.rs:867-915` |
| macOS drag from the kept press | `crates/kiri/src/ui/mac.rs:475-504` |
| setup checklist | `crates/kiri/src/ui/macsetup.rs:12-53` |
| Compose labels and grouping | `crates/kiri/src/ui/compose.rs:40-108` |
| Compose names and secret rule | `crates/kiri/src/ui/compose.rs:521-552`, `crates/kiri/src/ui/compose.rs:620-631` |
| Compose service technology | `crates/kiri/src/ui/composetech.rs:6-18` |
| needs scan and probe | `crates/kiri/src/ui/needs.rs:31-59`, `crates/kiri/src/ui/needs.rs:335-427` |
| Linux onboarding states | `crates/kiri/src/ui/linux.rs:235-276` |
| window usage event | `crates/kiri/src/ui/usage.rs:25-101` |
| VM memory panel | `crates/kiri/src/ui/mod.rs:1622-1649` |
| detail tabs and sources | `crates/kiri/src/ui/index.html:3561`, `crates/kiri/src/ui/detail.rs:34-190`, `crates/kiri/src/ui/detail.rs:204-332` |
| Kubernetes actions and items | `crates/kiri/src/ui/k8s.rs:51-94`, `crates/kiri/src/ui/k8s_items.rs:17-60` |
| Share links and events | `crates/kiri/src/ui/sharing.rs:1-8`, `crates/kiri/src/ui/sharing.rs:64-109` |
| registry sign-in | `crates/kiri/src/ui/logins.rs:1-8`, `crates/kiri/src/ui/weblogin.rs:1-19` |
| brand tables and lookup | `crates/kiri/src/ui/brands.rs:1-6`, `crates/kiri/src/ui/mod.rs:1725-1740` |
| language files, fallback and direction | `crates/kiri/src/ui/lang.rs:22-66`, `crates/kiri/src/ui/lang.rs:117-245` |
| release recheck and last logs | `crates/kiri/src/ui/recheck.rs:1-49`, `crates/kiri/src/ui/lastlogs.rs:5-31` |
| engine death handling | `crates/kiri/src/ui/mod.rs:1564-1601` |

## What to read next

Read [01-architecture.md](01-architecture.md) for the process model that the window sits on, and [03-daemon-lifecycle.md](03-daemon-lifecycle.md) for what the `start`, `stop` and `connect` commands reach. Read [04-docker-engine-api.md](04-docker-engine-api.md) for the routes the window calls and [05-engine-container-model.md](05-engine-container-model.md) for the state behind them. Read [09-container-start.md](09-container-start.md) for the guest side of a container terminal and [06-guest-wire-protocol.md](06-guest-wire-protocol.md) for the bytes across the VM boundary. Read [10-networking-and-domains.md](10-networking-and-domains.md) for the local addresses that the menu bar and the tray show. Read [15-share.md](15-share.md) for the tunnels behind the Share view and [16-kubernetes-and-machines.md](16-kubernetes-and-machines.md) for the cluster behind the Pods and Services views. Read [17-windows-wsl.md](17-windows-wsl.md) for the Windows front end that loads the same page. Read [18-security-model.md](18-security-model.md) for the rules that limit the page's commands. Read [README.md](README.md) for the full document set.
