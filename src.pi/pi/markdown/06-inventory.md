# Pi source map

Generated from Git revision `d5c6ac060b`. Counts include tests, assets and configuration tracked under each directory.

## Packages and applications

The last two columns reflect direct workspace declarations in dependencies and devDependencies. They omit external modules and peer dependencies. See [the deployment map](16-deployment.md) for indirect use at runtime.

| Directory | Files | Responsibility | Runtime | Development |
| --- | --- | --- | --- | --- |
| [apps/roam](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam) | 5018 | Pi Roam: one Pi per person (the server, its command `pi-roam`, and the API plugins import) | ai, chord, codemode, durable, env, mcp, schema | telemetry |
| [apps/roam-mac](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam-mac) | 280 | SwiftUI and WebKit desktop host | — | — |
| [apps/roam-windows](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam-windows) | 244 | WinUI and WebView2 desktop host | — | — |
| [packages/agent](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/agent) | 21 | General-purpose agent with transport abstraction, state management, and attachment support | ai, schema | — |
| [packages/ai](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/ai) | 522 | Unified LLM API with automatic model discovery and provider configuration | schema, telemetry | — |
| [packages/chord](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/chord) | 1117 | Object runtime for apps across processes: contracts, documents, a store, links, plugins with hot reload, HTTP, web and terminal clients | schema, telemetry | — |
| [packages/codemode](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/codemode) | 39 | Sandboxed JavaScript execution where the only capability is calling injected tools | — | — |
| [packages/coding-agent](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/coding-agent) | 909 | Coding agent CLI with read, bash, edit, write tools and session management | agent, ai, codemode, mcp, schema, tui | — |
| [packages/durable](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/durable) | 336 | Durable conversation, task, and document runtime for Pi | ai, chord, codemode, schema, telemetry | — |
| [packages/env](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/env) | 112 | Remote execution environments for Pi Durable: a small daemon deployed over SSH and its ExecutionEnv client | chord, durable | — |
| [packages/evals](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/evals) | 86 | Behavioral evaluations for the coding agent | — | ai, coding-agent |
| [packages/mcp](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/mcp) | 66 | Standalone Model Context Protocol client for pi and other applications | schema | — |
| [packages/schema](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/schema) | 260 | JSON Schema validation without eval: drafts 2020-12 and 7, compiled into plain closures | — | — |
| [packages/telemetry](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/telemetry) | 20 | Vendor-neutral telemetry contracts and typed schema utilities for pi | — | — |
| [packages/tui](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/tui) | 134 | Terminal User Interface library with differential rendering for efficient text-based applications | — | — |

## 44 built-in Roam plugins

Descriptions and direct requirements come from each plugin manifest. A manifest describes available code. The active set depends on policy and installation.

| Plugin | Purpose | Requires |
| --- | --- | --- |
| [pi.agent-to-agent](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/agent-to-agent) | A session's main agent messages, asks and stops other sessions' agents in its network, and replies to those that wrote to it. | pi.harness, pi.sessions |
| [pi.auth](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/auth) | Sign-in flows with external services: attempts and their forms, and browser returns caught on Pi's own callback. | pi.secrets |
| [pi.backup](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/backup) | Backup targets, uploads and restore, and what a restore carries over on top of the restored Pi. | pi.secrets, pi.sessions, pi.environments |
| [pi.canvas](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/canvas) | Shared boards people and agents sketch on together, live, with everyone's cursors. | pi.harness |
| [pi.chrome](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/chrome) | The page's frame: the app switcher and tiles, the Plugins page, the person's settings, appearance and language. | pi.sign-in, pi.control, pi.things |
| [pi.coding](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/coding) | The coding app and its workspace kinds: projects and their sessions. | pi.layout, pi.sessions, pi.transcript |
| [pi.commands](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/commands) | Commands, the command palette and keyboard shortcuts, with an editor for a person's keys. | pi.preferences |
| [pi.context](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/context) | The agents' tools over their own context: search and read their conversation's earlier messages, and hand off to a fresh context. | pi.search |
| [pi.control](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/control) | The owner's view of plugins: their state, Apply and restart, for people and agents. | — |
| [pi.debug](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/debug) | Session Info: a debugging view into a session, its conversations, resolved prompt and tools, a trace of each run, its Durable tasks and documents, and where it is stored. | — |
| [pi.docs](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/docs) | Tells every agent what Pi and Pi Roam are, and lets it read Pi Roam's docs and every plugin's. | pi.harness |
| [pi.environments](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/environments) | The machine interface, This device and the machine rule, the machine connections and HTTP requests sent from a machine. | — |
| [pi.files](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/files) | A machine's files from a session: browsing, previews, downloads and uploads, and the composer's attachments. | pi.sign-in |
| [pi.git](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/git) | Git repositories for version control reviews: a branch's commits from where it left the default branch, the uncommitted changes, and their diffs. | — |
| [pi.harness](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/harness) | The agent's runtime on a session's worker: the kinds' tools and parts, and the agents' things tools. | — |
| [pi.home](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/home) | The home app: the Pi Roam intro, a new Pi's first run (a model provider chosen beside Global's things) and the returning Home (apps, Global's things, Models). | pi.providers |
| [pi.host-bridge](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/host-bridge) | The page's side of the channel to the desktop apps and the Radius shell. | pi.chrome |
| [pi.html-widgets](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/html-widgets) | HTML widgets the agents write, every version kept, each shown in a sandboxed frame of its own. | pi.harness, pi.sign-in |
| [pi.layout](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/layout) | The pane grid of a page: splits, chips and moving panes. | — |
| [pi.markdown-documents](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/markdown-documents) | Markdown documents agents and people write, every version kept, with comments sent to the session's agent. | pi.harness, pi.sign-in |
| [pi.mcp](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/mcp) | Model Context Protocol servers Pi connects to, their sign-ins and tools, and the servers of mcp.json files. | pi.secrets, pi.auth |
| [pi.mentions](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/mentions) | Mentions in the composer: @ people, agents and other mention types, expanded for the agent when sent. | pi.environments |
| [pi.model-tools](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/model-tools) | The agents' image generation and classifier tools, over the models their model providers offer. | — |
| [pi.onboarding](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/onboarding) | A walk through your real Pi for its owners: Global's things, a session and its agent, what it makes, and your Pi on your phone. Show me around opens it from Home or from a new session in Coding. | pi.home, pi.transcript, pi.sessions, pi.coding |
| [pi.ports](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/ports) | Port forwards: a program on a port of a machine reached at an address of its own, private or public. | — |
| [pi.preferences](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/preferences) | Versioned personal values, their controls, and the sections plugins add to a person's settings. | — |
| [pi.prompt](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/prompt) | What reaches the agents' prompt: instructions, AGENTS.md files, skills and prompt templates. | — |
| [pi.providers](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/providers) | The model provider interface and its kinds, and where a login comes from. | pi.secrets, pi.auth |
| [pi.public-address](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/public-address) | The host names this Pi answers on besides localhost, such as the one a reverse proxy or tunnel forwards to it. | — |
| [pi.radius](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/radius) | The Pi's sign-in to Radius: its models, its MCP server, its machines and remote access through Radius. | pi.auth, pi.secrets, pi.sign-in |
| [pi.runner](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/runner) | Runs each session's worker as a process of its own. | — |
| [pi.search](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/search) | Search over the sessions' transcripts, from an index kept beside the Pi's data. | — |
| [pi.secrets](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/secrets) | Encrypted values, recovery keys and migration between file, macOS Keychain and plugin vaults. | — |
| [pi.sessions](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/sessions) | The session workspace kind and its agent. | pi.commands, pi.environments, pi.files, pi.harness, pi.mentions, pi.providers |
| [pi.shell-env](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/shell-env) | The login shell's environment on the server's machine, followed as its startup files change. | — |
| [pi.sign-in](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/sign-in) | Sign-ins by token, the owner's link and the invite page. | — |
| [pi.ssh](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/ssh) | SSH hosts as machines: their connections, keys and the owners' ssh aliases. | pi.secrets |
| [pi.subagents](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/subagents) | Subagents a session's agent starts, their cards in the transcript and switching to one. | pi.sessions |
| [pi.terminals](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/terminals) | A session's terminals, kept running by the machine's daemon, with the agents' terminal tools. | pi.environments, pi.files, pi.sign-in |
| [pi.things](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/things) | The things layer's pages: Settings, Share, the add, invite, manage and move dialogs, people and groups. | pi.sign-in, pi.chrome |
| [pi.tools](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/tools) | The coding tools read, write, edit and bash, and their cards in the transcript. | — |
| [pi.transcript](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/transcript) | A conversation's transcript and the composer, with its buttons, completions and attachments. | pi.sessions, pi.mentions |
| [pi.translations](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/translations) | The built-in plugins' texts in other languages than English. | — |
| [pi.vcs](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/vcs) | A session's changes as a review: the stack from the base branch to the working copy, diffs, and comments between people and the agent. Backends (git) come from other plugins. | pi.environments, pi.harness, pi.sign-in |
