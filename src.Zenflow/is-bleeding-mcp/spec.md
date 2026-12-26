# is-bleeding-mcp exploration record

The Model Context Protocol (MCP) relay connects a client using standard input and output to the hosted is-bleeding service. It has no ZernFlow trigger or workspace lookup.

## Source

- Location · `/Volumes/MacSSD/GitSources/src.Zernio/is-bleeding-mcp`
- Maintainer namespace · zernio-dev
- Revision · `cfe30109501421833d1ce00df41adc66b9bf152a`
- Version or commit · 1.0.0
- Language · JavaScript
- License · MIT License

## Reader outcomes

1. Trace the local relay to its hosted service.
2. Distinguish the repository's responsibilities from those of the hosted service.
3. Locate the source evidence and compare it with the adjacent projects.

## Tasks and files

- DONE · Inventory the checkout and record its revision.
- DONE · Write the repository guide and link the relevant chapters.
- DONE · Include the guide in the shared HTML build.



```text
exploration.md
spec.md
markdown/README.md
html/index.html
markdown/00-overview.md  →  html/00-overview.html
```

## Quality and review scope

Follow the [documentation directive](../../markdown_engineering/documentation_directive.md). Trace claims to the local snapshot. Keep example identifiers separate from observed values. Review actual branches and error handling. Check relative links, diagrams and navigation.

This is a source exploration. Coverage of a repository does not imply a review of every dependency, archive, generated accessor or unrelated marketplace listing.

## Resume

Compare the recorded revision with the checkout. Recheck changed sources and update excerpts. Run `python3 build.py` from src.Zenflow.
