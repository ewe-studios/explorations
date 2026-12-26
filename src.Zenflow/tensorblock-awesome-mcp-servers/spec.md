# tensorblock-awesome-mcp-servers exploration record

This project builds a catalog of Model Context Protocol (MCP) servers from Markdown and metadata. Its builder tracks the source locations of entries.

## Source

- Location · `/Volumes/MacSSD/GitSources/src.Zernio/tensorblock-awesome-mcp-servers`
- Maintainer namespace · zernio-dev
- Revision · `b10887f98a1a7de0ffbc181900f13da6aa001566`
- Version or commit · b10887f98a1a
- Language · TypeScript and Markdown
- License · MIT License

## Reader outcomes

1. Resolve duplicate server listings.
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
markdown/01-catalog-builder.md  →  html/01-catalog-builder.html
markdown/02-config-generator.md  →  html/02-config-generator.html
markdown/03-profile-renderer.md  →  html/03-profile-renderer.html
markdown/04-registry-api.md  →  html/04-registry-api.html
markdown/05-registry-mcp.md  →  html/05-registry-mcp.html
```

## Quality and review scope

Follow the [documentation directive](../../markdown_engineering/documentation_directive.md). Trace claims to the local snapshot. Keep example identifiers separate from observed values. Review actual branches and error handling. Check relative links, diagrams and navigation.

This is a source exploration. Coverage of a repository does not imply a review of every dependency, archive, generated accessor or unrelated marketplace listing.

## Resume

Compare the recorded revision with the checkout. Recheck changed sources and update excerpts. Run `python3 build.py` from src.Zenflow.
