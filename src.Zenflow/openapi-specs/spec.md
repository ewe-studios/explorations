# openapi-specs exploration record

These OpenAPI files describe individual social platforms. Use them to understand which resources a provider exposes. The Zernio client addresses a different server.

## Source

- Location · `/Volumes/MacSSD/GitSources/src.Zernio/openapi-specs`
- Maintainer namespace · zernio-dev
- Revision · `eb2afd5feea4627026068be4cd46e5abe1462c14`
- Version or commit · eb2afd5feea4
- Language · YAML
- License · MIT License

## Reader outcomes

1. Distinguish platform contracts from Zernio operations.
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
