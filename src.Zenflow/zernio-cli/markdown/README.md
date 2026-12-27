# zernio-cli · Locate the command that owns a request

The command-line interface (CLI) registers generated version 2 operations alongside authentication, media upload and older commands. It builds a Node client from local configuration.

[All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

## Reading order

- [Locate the command that owns a request](00-overview.md)
- [Commands · account-groups:create to ads:delete](01-commands.md)
- [Commands · ads:delete-account-video to ads:update](02-commands.md)
- [Commands · ads:update-audience to blogs:get-article](03-commands.md)
- [Commands · blogs:list to business-agent:list-websites](04-commands.md)
- [Commands · business-agent:test-message to commerce:edit-store-order](05-commands.md)
- [Commands · commerce:get-collection to connections:list-organization-users](06-commands.md)
- [Commands · connections:list-organizations to creators:list-campaign-submissions](07-commands.md)
- [Commands · creators:list-campaigns to email:update-signature](08-commands.md)
- [Commands · email:update-thread to metrics:get-tracking](09-commands.md)
- [Commands · metrics:query-google-ads to queues:delete-queue](10-commands.md)
- [Commands · queues:delete-queues to tracking:get-tag-diagnostics](11-commands.md)
- [Commands · tracking:get-tag-install to whatsapp:get-group](12-commands.md)
- [Commands · whatsapp:get-library-template to x:unfollow-user](13-commands.md)
- [Compare older commands with current operations](20-legacy.md)

## Parser behavior and older commands

- [Resolve command versions, flags and credentials](21-dispatch.md)

## Source snapshot

`e1e55c644548fd5092ee30c6e0db54d1815119dd` · TypeScript · MIT License

The source contains 47 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-cli`.


```text
src                                33
Root files                          8
scripts                             4
.github                             2
```

## Declared scripts and runtime dependencies


```text
build    tsup
dev    tsup --watch
prepublishOnly    npm run build
gen    node scripts/generate-v2-commands.mjs
gen:v1    node scripts/generate-v1-commands.mjs
typecheck    node --stack-size=60000 node_modules/typescript/lib/tsc.js --noEmit
@zernio/node    0.3.5
open    ^10.1.0
yargs    ^17.7.2
```

## Verification

Review the cited excerpts against this revision. The exploration describes static behavior. No live service calls were made.
