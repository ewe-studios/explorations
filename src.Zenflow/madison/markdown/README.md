# madison · Follow an advertising query through Madison

Madison manages advertising work in its own applications. It reads Zernio data through a client in packages/core. The scheduler starts after the database migration command succeeds.

[All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

## Reading order

- [Follow an advertising query through Madison](00-overview.md)
- [Install the local application](01-cli.md)
- [Build the public pages](02-landing.md)
- [Route an unsigned visitor](03-web.md)
- [Place the agent service](04-server.md)
- [Start the timed worker](05-scheduler.md)
- [Share a tool definition](06-chat-tools.md)
- [Select settings by application](07-config.md)
- [Keep business logic portable](08-core.md)
- [Translate failures for an operator](09-errors.md)
- [Construct a job prompt](10-jobs.md)

## Source snapshot

`12a4c389f0564110c7577801f8dfa3b903dbbb5e` · TypeScript · Apache License

The source contains 2,581 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/madison`.


```text
apps                             1405
packages                          733
infra                             106
e2e                                85
.github                            81
docs                               47
scripts                            39
defaults                           38
examples                           24
Root files                         22
.claude                             1
```

## Declared scripts and runtime dependencies


```text
start    MADISON_MIGRATE_ON_START=1 pnpm migrate && exec pnpm --filter @madison/scheduler start
rotate-keys    pnpm --filter @madison/scheduler rotate-keys
sync-rules    pnpm --filter @madison/scheduler sync-rules
migrate    node packages/core/db/migrate.ts
test    pnpm --recursive --filter '!@madison/e2e' --if-present test
typecheck    pnpm --recursive --if-present typecheck
lint    oxlint --deny-warnings .
lint:fix    oxlint --fix .
knip    knip
fmt    oxfmt
fmt:check    oxfmt --check
```

## Test entry points

Examples of tracked test files and fixtures follow. These paths describe the source snapshot. No application tests were run for this documentation.


```text
apps/cli/test/agent.test.mjs
apps/cli/test/archive.test.mjs
apps/cli/test/args.test.mjs
apps/cli/test/command.test.mjs
apps/cli/test/docker.test.mjs
apps/cli/test/helpers.mjs
apps/cli/test/main.test.mjs
apps/cli/test/page.test.mjs
apps/landing/test/stars.test.mjs
apps/scheduler/src/ask-before-rewrite.test.ts
apps/scheduler/src/backfill-meta-changes.test.ts
apps/scheduler/src/chat-list.test.ts
apps/scheduler/src/cloud-adopt.test.ts
apps/scheduler/src/cloud-setup.test.ts
```
