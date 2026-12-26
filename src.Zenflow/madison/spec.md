# madison exploration record

Madison manages advertising work in its own applications. It reads Zernio data through a client in packages/core. The scheduler starts after the database migration command succeeds.

## Source

- Location · `/Volumes/MacSSD/GitSources/src.Zernio/madison`
- Maintainer namespace · zernio-dev
- Revision · `12a4c389f0564110c7577801f8dfa3b903dbbb5e`
- Version or commit · 12a4c389f056
- Language · TypeScript
- License · Apache License

## Reader outcomes

1. Follow an advertising query through Madison.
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
markdown/01-cli.md  →  html/01-cli.html
markdown/02-landing.md  →  html/02-landing.html
markdown/03-web.md  →  html/03-web.html
markdown/04-server.md  →  html/04-server.html
markdown/05-scheduler.md  →  html/05-scheduler.html
markdown/06-chat-tools.md  →  html/06-chat-tools.html
markdown/07-config.md  →  html/07-config.html
markdown/08-core.md  →  html/08-core.html
markdown/09-errors.md  →  html/09-errors.html
markdown/10-jobs.md  →  html/10-jobs.html
```

## Quality and review scope

Follow the [documentation directive](../../markdown_engineering/documentation_directive.md). Trace claims to the local snapshot. Keep example identifiers separate from observed values. Review actual branches and error handling. Check relative links, diagrams and navigation.

This is a source exploration. Coverage of a repository does not imply a review of every dependency, archive, generated accessor or unrelated marketplace listing.

## Resume

Compare the recorded revision with the checkout. Recheck changed sources and update excerpts. Run `python3 build.py` from src.Zenflow.
