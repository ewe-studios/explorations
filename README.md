# Documentation

Codebase documentation and reference docs. Organized by project.

## Documented Projects

| Project | What It Is | Docs |
|---------|-----------|------|
| [Pi](./src.pi/pi/exploration.md) | Terminal agent, Pi Durable and Roam | [Deployment](./src.pi/pi/markdown/16-deployment.md), [Chord](./src.pi/pi/markdown/12-chord.md), [Session internals](./src.pi/pi/markdown/07-durable-internals.md), [Views](./src.pi/pi/markdown/08-views.md), [Sharing](./src.pi/pi/markdown/09-sharing.md), [Access](./src.pi/pi/markdown/10-access.md) |
| [Hermes](./hermes/markdown/) | Self-improving AI agent (Python, 40+ tools, 10+ platforms) | [Overview](./hermes/markdown/00-overview.md), [Architecture](./hermes/markdown/01-architecture.md), [Data Flow](./hermes/markdown/11-data-flow.md) |
| [markdown.engineering](./markdown_engineering/) | Site analysis + build-your-own guide | [Overview](./markdown_engineering/00-overview.md), [Build Guide](./markdown_engineering/build-your-own/00-architecture.md) |
| [Durable Streams, Electric, and Resonate](./src.durable-streams/index.md) | Stream protocol laws, sync engines, durable promise laws, and TanStack DB | [Index](./src.durable-streams/index.md), [Laws of Durable Streams](./src.durable-streams/src.electric/html/durable-streams/11-laws-entities-and-models.html), [Laws of Durable Promises](./src.durable-streams/src.resonate/html/18-laws-of-durable-promises.html) |

## Rendered HTML

Each project has a `html/` directory with browser-ready HTML generated from markdown:

- [Pi HTML](./src.pi/html/index.html) — one guide to the CLI, Durable and Roam
- [Hermes HTML](./hermes/html/index.html) -- 14 pages with Mermaid diagrams, dark/light theme
- [Durable Streams, Electric, and Resonate HTML](./src.durable-streams/index.html) -- the consolidated exploration with Mermaid diagrams and dark/light theme

## Build System

A shared Python script converts all markdown to HTML with zero dependencies:

```bash
# Build all projects
python3 build.py

# Build a specific project
python3 build.py pi
python3 build.py hermes
```

The build script:
- Converts markdown to HTML (tables, code blocks, headings, lists, links, blockquotes)
- Embeds Mermaid client-side rendering (CDN, only loads when diagrams exist)
- Embeds dark/light theme toggle with localStorage persistence
- Generates index pages with document navigation
- Generates prev/next navigation between pages
- Uses only Python stdlib -- no pip install needed

## Other Docs

| File | Topic |
|------|-------|
| [aws-lc-sys-linker-fix.md](./aws-lc-sys-linker-fix.md) | AWS-LC linker fix for OpenSSL migration |
| [mtls-fundamentals.md](./mtls-fundamentals.md) | mTLS fundamentals and implementation |
| [fuzz-testing-rust/markdown/00-overview.md](./fuzz-testing-rust/markdown/00-overview.md) | Fuzz testing in Rust — from setup to advanced techniques |
| [property-based-testing-rust/markdown/00-overview.md](./property-based-testing-rust/markdown/00-overview.md) | Property-based testing in Rust — from setup to advanced techniques |
