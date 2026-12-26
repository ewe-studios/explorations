# docker-mcp-registry exploration record

This registry describes servers for the Model Context Protocol (MCP). Its build tasks delegate to Go commands. Registration supplies discovery metadata.

## Source

- Location · `/Volumes/MacSSD/GitSources/src.Zernio/docker-mcp-registry`
- Maintainer namespace · zernio-dev
- Revision · `7acac061940d9b3d6bbfc7dd26b1e9c2ee17b15c`
- Version or commit · 7acac061940d
- Language · Go and YAML
- License · MIT License

## Reader outcomes

1. Separate server registration from execution.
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
