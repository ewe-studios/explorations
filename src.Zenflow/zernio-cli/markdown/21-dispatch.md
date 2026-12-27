# Resolve command versions, flags and credentials

The terminal command parser chooses the route before it builds a request. The version 2 commands use generated records. Version 1 also has hand-written handlers. The manifest selects @zernio/node 0.3.5. ZernFlow locks 0.2.519, and the sibling client checkout declares 0.4.498.

```mermaid
flowchart TD
    A[Command name] --> B[Explicit v1 group]
    A --> C[Unqualified command]
    C --> D[Matching version 2 command wins]
    C --> E[Legacy name without collision]
    E --> F[Warning and original handler]
    B --> G[Original handler including hidden names]
```

## Resolve the implementation

Start with `zernio v1 inbox:send R8 --accountId A7 --message price` as a request shape. This would send a real message with real identifiers. The hand-written handler demands both flags. The older name at the top level can still execute its original handler. A replacement in the alias map is a recommendation. It does not rewrite the request to version 2.


`zernio-cli/src/v1/register.ts:72`

```ts
function isOnlyInV1(name: string): boolean {
  const legacy = legacyCommands[name];
  return !!legacy && !legacy.v2 && !legacy.dropped;
}
```



`zernio-cli/src/v1/register.ts:83`

```ts
export function registerV1Group(yargs: Argv): Argv {
  return yargs.command(
    'v1',
    'API v1 commands for the routes not in v2 yet (every other v1 command also runs here, hidden)',
    (y) =>
      registerAll(
        rewritingCommands(y, ({ name, describe, handler }) => ({ describe: isOnlyInV1(name) ? describe : false, handler })),
      ).demandCommand(1, 'Run "zernio v1 --help" for the v1 commands.'),
  );
}

export function registerLegacyAliases(yargs: Argv, v2CommandNames: Set<string>): Argv {
  registerAll(
    rewritingCommands(yargs, ({ name, handler }) => {
      if (v2CommandNames.has(name)) return null;
      return {
        describe: false,
        handler: (argv) => {
          process.stderr.write(`${JSON.stringify({ warning: deprecationNotice(name) })}\n`);
          return handler(argv);
        },
      };
    }),
  );
  return yargs;
}
```



`zernio-cli/src/v1/inbox.ts:100`

```ts
    .command(
      'inbox:send <conversationId>',
      'Send a DM in a conversation',
      (y) =>
        y
          .positional('conversationId', { type: 'string', describe: 'Conversation ID', demandOption: true })
          .option('accountId', { type: 'string', describe: 'Account ID', demandOption: true })
          .option('message', { type: 'string', describe: 'Message text', demandOption: true })
          .option('attachment-url', { type: 'string', describe: 'Publicly accessible attachment URL (image, video, audio, or file)' })
```



`zernio-cli/src/v1/inbox.ts:141`

```ts

          const { data } = await late.messages.sendInboxMessage({
            path: { conversationId: argv.conversationId! },
            body: body as any,
          });
          output(data, argv.pretty as boolean);
        } catch (err) {
```

## Configure a client

Use auth:login for browser authorization. The optional --device-name defaults to the hostname. auth:set stores --key and optional --url and --v2-url settings. auth:check uses version 2. The client reads ~/.zernio/config.json and falls back to ~/.late/config.json when the first file has no key.

ZERNIO_API_KEY precedes LATE_API_KEY and the file. ZERNIO_API_URL precedes LATE_API_URL and the stored version 1 address. Version 2 uses ZERNIO_API_V2_URL or the stored version 2 address. Missing credentials cause requireApiKey to exit with code 1. Global --pretty defaults to false. Use --help or -h for usage and --version or -v for version.


`zernio-cli/src/utils/config.ts:61`

```ts
export function getConfig(): ZernioConfig {
  const file = readConfigFile();

  return {
    apiKey: process.env.ZERNIO_API_KEY || process.env.LATE_API_KEY || file.apiKey,
    // SDK default is https://zernio.com/api (it adds /v1/ prefix to paths internally)
    baseUrl: process.env.ZERNIO_API_URL || process.env.LATE_API_URL || file.baseUrl,
    v2BaseUrl: process.env.ZERNIO_API_V2_URL || file.v2BaseUrl,
  };
}

/** Get API key or exit with error. */
export function requireApiKey(): string {
  const { apiKey } = getConfig();
  if (!apiKey) {
    console.error(JSON.stringify({
      error: true,
      message: 'No API key configured. Run "zernio auth:set" or set ZERNIO_API_KEY env var.',
    }));
    process.exit(1);
  }
  return apiKey;
```



`zernio-cli/src/commands/auth.ts:22`

```ts
    .command(
      'auth:login',
      'Log in via browser (device authorization flow)',
      (y) =>
        y.option('device-name', {
          type: 'string',
          describe: 'Device name for the API key label',
          default: hostname(),
        }),
      async (argv) => {
```



`zernio-cli/src/commands/auth.ts:108`

```ts
    .command(
      'auth:set',
      'Save API key to ~/.zernio/config.json',
      (y) =>
        y
          .option('key', {
            type: 'string',
            describe: 'API key',
            demandOption: true,
          })
          .option('url', {
            type: 'string',
            describe: 'Custom API v1 base URL (default https://zernio.com/api)',
          })
          .option('v2-url', {
            type: 'string',
            describe: 'Custom API v2 base URL (default https://api.zernio.com/v2)',
          }),
      async (argv) => {
        const updates: Record<string, string> = { apiKey: argv.key };
        if (argv.url) updates.baseUrl = argv.url;
        if (argv['v2-url']) updates.v2BaseUrl = String(argv['v2-url']);

        writeConfig(updates);
        output({ success: true, message: 'API key saved to ~/.zernio/config.json' }, argv.pretty as boolean);
      },
    )
    .command(
      'auth:check',
      'Verify API key works',
      (y) => y,
      async (argv) => {
        try {
```

## Predict the final version 2 body

The parser builds the path from positional arguments. It parses the raw body first. A field flag replaces the matching key. For example a name flag of June overwrites a raw name of May. A string-array field splits on commas, trims each value and drops empty parts. Invalid structured input can fail locally.

**Key insight** The required label on a body field is descriptive. Only required query flags use demandOption in this options loop. A missing body field can reach the client. A generated paged command adds --all. It collects all items in memory. A job command adds --wait. The wait branch requires an identifier, recognized status and progress object.

```mermaid
flowchart TD
    A[Positional arguments] --> B[Path]
    C[Raw body] --> D[Apply field overrides]
    E[Other flags] --> F[Query and headers]
    B --> G[Invoke client]
    D --> G
    F --> G
```


`zernio-cli/src/commands/register-operations.ts:19`

```ts
function parseValue(option: OperationOption, raw: unknown): unknown {
  if (option.kind === 'string-array') return String(raw).split(',').map((s) => s.trim()).filter(Boolean);
  if (option.kind === 'json') return JSON.parse(String(raw));
  return raw;
}

function buildInput(op: OperationSpec, argv: Args): Input {
  const input: Input = {};
  if (op.positionals.length) input.path = Object.fromEntries(op.positionals.map((p) => [p, argv[p]]));
  const query: Record<string, unknown> = {};
  const headers: Record<string, string> = {};
  const body: Record<string, unknown> = op.rawBodyFlag && argv[op.rawBodyFlag] !== undefined ? JSON.parse(String(argv[op.rawBodyFlag])) : {};
  for (const option of op.options) {
    const raw = argv[option.flag];
    if (raw === undefined) continue;
    if (option.in === 'header') headers[option.name] = String(raw);
    else if (option.in === 'query') query[option.name] = parseValue(option, raw);
    else body[option.name] = parseValue(option, raw);
  }
  if (Object.keys(query).length) input.query = query;
  if (Object.keys(headers).length) input.headers = headers;
  if (op.rawBodyFlag) input.body = body;
  return input;
}
```



`zernio-cli/src/commands/register-operations.ts:44`

```ts
const JOB_STATUSES = new Set(['queued', 'running', 'succeeded', 'failed']);

function isJob(value: unknown): value is { id: string } {
  if (typeof value !== 'object' || value === null) return false;
  const candidate = value as { id?: unknown; status?: unknown; progress?: unknown };
  return (
    typeof candidate.id === 'string' &&
    typeof candidate.status === 'string' &&
    JOB_STATUSES.has(candidate.status) &&
    typeof candidate.progress === 'object' &&
    candidate.progress !== null
  );
}

async function run(op: OperationSpec, argv: Args): Promise<unknown> {
  const client = createClient();
  const input = buildInput(op, argv);
  if (op.paged && argv.all) {
    const data: unknown[] = [];
    for await (const item of v2Method<Pages>(client, op, 'All')(input)) data.push(item);
    return { data };
  }
  const result = await v2Method<Send>(client, op)(input);
  if (op.job && argv.wait && isJob(result)) return client.v2.waitForJob(result);
  return result;
}
```



`zernio-cli/src/commands/register-operations.ts:71`

```ts
function builder(op: OperationSpec) {
  return (y: Argv): Argv => {
    for (const p of op.positionals) y.positional(p, { type: 'string', describe: p, demandOption: true });
    for (const option of op.options) {
      const type = option.kind === 'boolean' ? 'boolean' : option.kind === 'number' ? 'number' : 'string';
      const note = option.kind === 'string-array' ? ' (comma-separated)' : option.kind === 'json' ? ' (JSON)' : '';
      const required = option.required && option.in === 'body' ? ' [required]' : '';
      y.option(option.flag, {
        type,
        describe: `${option.in}${note}${required} ${option.describe}`.trim(),
        demandOption: option.required && option.in === 'query',
      });
    }
    if (op.rawBodyFlag) y.option(op.rawBodyFlag, { type: 'string', describe: 'Whole request body (JSON); field flags override its keys' });
    if (op.paged) y.option('all', { type: 'boolean', describe: 'Follow pagination.nextCursor and print every row as { data: [...] }' });
    if (op.job) y.option('wait', { type: 'boolean', describe: 'When the API answers 202 with a job, wait for it and print the finished job' });
    return y.epilogue(op.route);
  };
```

## Upload a file

media:upload-file takes one file path and an optional --contentType. It reads the file into memory, requests an upload, sends the bytes to storage and calls completion. An unknown type or failed storage write stops that sequence. The storage response alone does not establish completion.


`zernio-cli/src/commands/media-upload-file.ts:22`

```ts
export function registerMediaUploadFileCommand(yargs: Argv): Argv {
  return yargs.command(
    'media:upload-file <file>',
    'Upload a local file and print its public url (media:upload, PUT to uploadUrl, media:complete-upload)',
    (y) =>
      y
        .positional('file', { type: 'string', describe: 'Path to the file', demandOption: true })
        .option('contentType', { type: 'string', describe: 'MIME type; guessed from the extension when omitted' }),
    async (argv) => {
      try {
        const filePath = String(argv.file);
        const { bytes, size } = readLocalFile(filePath);
        const filename = basename(filePath);
        const contentType = argv.contentType || getMimeType(filename);
        if (contentType === 'application/octet-stream') {
          outputError(`Unknown file type for ${filename}: pass --contentType with its MIME type`);
        }
        const client = createClient();
        const upload = await client.v2.media.createMediaUpload({
          body: { filename, contentType, size } as UploadBody,
        });
        const put = await fetch(upload.uploadUrl, { method: 'PUT', headers: { 'Content-Type': contentType }, body: new Uint8Array(bytes) });
        if (!put.ok) outputError(`Upload to storage failed: ${put.status} ${put.statusText}`, put.status);
        const completed = await client.v2.media.completeMediaUpload({ path: { uploadId: upload.id } });
        output({ ...completed, filename, contentType, size }, argv.pretty as boolean);
      } catch (err) {
        handleError(err);
      }
    },
  );
```

## Version 1 signatures and flags

Prefix each signature with `zernio v1`. The list uses literal registrations and option names. The source column gives file and line relative to `zernio-cli/src/v1/`. Hidden names remain callable. The [alias map](20-legacy.md) describes replacement names.

### account-groups.ts

```text
9  accountgroups:list
23  accountgroups:create --name --accountIds --profileId
46  accountgroups:update <id> --name --accountIds
67  accountgroups:delete <id>
```

### accounts.ts

```text
9  accounts:list --profileId --platform
30  accounts:get <id>
44  accounts:health --profileId --platform --status
67  accounts:follower-stats --accountIds --profileId --fromDate --toDate --granularity
93  accounts:update <id> --username --displayName --x-analytics --x-inbox
121  accounts:move <id> --profileId
138  accounts:delete <id>
152  accounts:tiktok-creator-info <id> --mediaType
```

### analytics.ts

```text
9  analytics:posts --profileId --accountId --platform --postId --source --from --to --sortBy --order --page --limit
49  analytics:daily --profileId --accountId --platform --source --from --to
78  analytics:best-time --profileId --accountId --platform --source
```

### api-keys.ts

```text
9  apikeys:list
23  apikeys:create --name --expiresIn --scope --permission --profileIds
48  apikeys:delete <id>
```

### automations.ts

```text
11  comment-automations:list --profileId
30  comment-automations:create --profileId --accountId --platformPostId --name --dmMessage --postId --postTitle --keywords --matchMode --buttons --commentReply
79  comment-automations:get <id>
95  comment-automations:update <id> --name --keywords --matchMode --dmMessage --buttons --commentReply --isActive
139  comment-automations:delete <id>
155  comment-automations:logs <id> --status --limit --skip
```

### broadcasts.ts

```text
11  broadcasts:list --profileId --status --platform --limit --skip
39  broadcasts:create --profileId --accountId --platform --name --description --message --templateName --templateLanguage --variableMapping --attachments --segmentFilters
117  broadcasts:get <id>
131  broadcasts:update <id> --name --description --message
158  broadcasts:delete <id>
172  broadcasts:send <id>
186  broadcasts:schedule <id> --scheduledAt
206  broadcasts:cancel <id>
220  broadcasts:recipients <id> --status --limit --skip
248  broadcasts:add-recipients <id> --contactIds --phones --useSegment
```

### contacts.ts

```text
12  contacts:list --profileId --search --tag --platform --isSubscribed --limit --skip
44  contacts:create --profileId --name --email --company --tags --isSubscribed --notes --accountId --platform --platformIdentifier --displayIdentifier
84  contacts:get <id>
98  contacts:update <id> --name --email --company --avatarUrl --tags --isSubscribed --isBlocked --notes
135  contacts:delete <id>
149  contacts:channels <id>
163  contacts:set-field <id> <slug> --value
184  contacts:clear-field <id> <slug>
203  contacts:bulk-create --profileId --accountId --platform --file
```

### custom-fields.ts

```text
12  customfields:list --profileId
28  customfields:create --profileId --name --type --slug --options
51  customfields:update <id> --name --options
72  customfields:delete <id>
```

### generated.ts

```text
11  accounts:batch-get-google-business-reviews <accountId> --locationNames --pageSize --pageToken --orderBy --body
38  accounts:delete-google-business-review-reply <accountId> <reviewId>
56  accounts:get-bluesky-settings <accountId>
73  accounts:get-gohighlevel-funnel-tracking <accountId>
90  accounts:get-gohighlevel-settings <accountId>
107  accounts:get-google-business-review <accountId> <reviewId> --locationId
128  accounts:get-google-business-reviews <accountId> --locationId --pageSize --pageToken
152  accounts:get-health <accountId>
169  accounts:get-hub-spot-settings <accountId>
186  accounts:get-instagram-follow-status <accountId> <userId> --refresh
207  accounts:get-linked-in-mentions <accountId> --url --displayName
229  accounts:get-posts <accountId> --limit --cursor
251  accounts:get-salesforce-settings <accountId>
268  accounts:get-slack-settings <accountId>
285  accounts:get-stripe-settings <accountId>
302  accounts:grant-business-partner <accountId> --businessId --permittedTasks --body
325  accounts:list-business-partners <accountId>
342  accounts:list-gohighlevel-audience-syncs <accountId>
359  accounts:list-hub-spot-contact-properties <accountId>
376  accounts:list-tik-tok-commercial-music <accountId> --countryCode
396  accounts:reply-to-google-business-review <accountId> <reviewId> --comment --body
418  accounts:revoke-business-partner <accountId> --businessId
438  accounts:search-tik-tok-locations <accountId> --query
458  accounts:send-gohighlevel-past-won-deals <accountId>
475  accounts:start-gohighlevel-audience-sync <accountId> --tag --targets --audienceName --body
500  accounts:stop-gohighlevel-audience-sync <accountId> <syncId>
518  accounts:update-bluesky-settings <accountId> --defaultLangs --body
539  accounts:update-gohighlevel-settings <accountId> --relayConversions --writeBackAttribution --reportToAds --syncContacts --logMessages --logDeliveryStatus --syncAdLeads --mirrorConversations --body
574  accounts:update-hub-spot-settings <accountId> --syncContacts --logMessages --logDeliveryStatus --contactDefaults --reportDeals --useDealsAsResults --qualifiedLeads --body
607  accounts:update-salesforce-settings <accountId> --syncContacts --logMessages --createAs --logDeliveryStatus --useOpportunitiesInResults --reportOpportunitiesToAds --body
638  accounts:update-slack-settings <accountId> --defaultUsername --defaultIconUrl --applyToWorkspace --body
663  accounts:update-stripe-settings <accountId> --forwardSales --body
684  accounts:verify-gohighlevel-funnel-tracking <accountId> --url --body
705  accountsettings:delete-instagram-ice-breakers <accountId>
722  accountsettings:delete-messenger-get-started <accountId>
739  accountsettings:delete-messenger-greeting <accountId>
756  accountsettings:delete-messenger-ice-breakers <accountId>
773  accountsettings:delete-messenger-menu <accountId>
790  accountsettings:delete-telegram-commands <accountId>
807  accountsettings:get-facebook-page-info <accountId>
824  accountsettings:get-instagram-ice-breakers <accountId>
841  accountsettings:get-messenger-get-started <accountId>
858  accountsettings:get-messenger-greeting <accountId>
875  accountsettings:get-messenger-ice-breakers <accountId>
892  accountsettings:get-messenger-menu <accountId>
909  accountsettings:get-telegram-commands <accountId>
926  accountsettings:get-wechat-server-config <accountId>
943  accountsettings:set-instagram-ice-breakers <accountId> --ice_breakers --body
964  accountsettings:set-messenger-get-started <accountId> --payload --body
985  accountsettings:set-messenger-greeting <accountId> --greeting --body
1006  accountsettings:set-messenger-ice-breakers <accountId> --ice_breakers --body
1027  accountsettings:set-messenger-menu <accountId> --persistent_menu --body
1048  accountsettings:set-telegram-commands <accountId> --commands --body
1069  accountsettings:update-facebook-page-info <accountId> --about --description --website --phone --emails --hours --body
1100  adaccounts:add-account-callouts --accountId --adAccountId --customerId --callouts --body
1125  adaccounts:add-account-sitelinks --accountId --adAccountId --customerId --sitelinks --body
1150  adaccounts:add-account-structured-snippets --accountId --adAccountId --customerId --structuredSnippets --body
1175  adaccounts:assign-ad-account-user --accountId --adAccountId --userId --tasks --body
1200  adaccounts:assign-page-user --accountId --pageId --businessId --userId --tasks --body
1227  adaccounts:attach-ad-label <labelId> --accountId --adAccountId --customerId --campaignIds --adSetIds --adIds --keywordIds --body
1260  adaccounts:create-ad-account --idempotency-key --platform --accountId --businessId --name --currency --timezoneId --endAdvertiser --mediaAgency --partner --invoice --invoiceGroupId --invoicingEmails --io --poNumber --fundingId --adAccountCreatedFromBmFlag --managerCustomerId --timeZone --validateOnly --body
1318  adaccounts:create-ad-label --accountId --adAccountId --customerId --name --backgroundColor --description --body
1347  adaccounts:create-ad-negative-keyword-list --idempotency-key --accountId --adAccountId --customerId --platform --name --keywords --body
1379  adaccounts:create-custom-conversion <accountId> --adAccountId --name --pixelId --customEventType --rule --body
1408  adaccounts:create-high-demand-period --accountId --campaignId --adSetId --budgetValue --budgetValueType --timeStart --timeEnd --recurrenceType --currency --body
1443  adaccounts:create-value-rule-set --accountId --adAccountId --name --rules --body
1468  adaccounts:delete-ad-comment <adId> <commentId> --since --until
1491  adaccounts:delete-ad-negative-keyword-list <listId> --accountId --adAccountId --customerId --platform --idempotency-key
1520  adaccounts:delete-value-rule-set <valueRuleSetId> --accountId
1540  adaccounts:detach-ad-label <labelId> --accountId --adAccountId --customerId --campaignIds --adSetIds --adIds --keywordIds
1572  adaccounts:edit-ad-negative-keyword-list-keywords <listId> --idempotency-key --accountId --adAccountId --customerId --platform --add --remove --body
1606  adaccounts:get-ad-account-billing --accountId --adAccountId
1626  adaccounts:get-ad-account-finance --accountId --adAccountId
1646  adaccounts:get-ad-account-health --accountId --adAccountId
1666  adaccounts:get-ad-account-hierarchy --accountId --adAccountId --customerId
1688  adaccounts:get-ad-account-live-entities --accountId --adAccountId --status --level --limit --after
1716  adaccounts:get-ad-comments <adId> --placement --limit --since --until --cursor
1744  adaccounts:get-ad-negative-keyword-list <listId> --accountId --adAccountId --customerId --platform
1770  adaccounts:get-ads-activity-log --accountId --adAccountId --since --until --objectId --limit --after
1800  adaccounts:get-dsa-defaults --accountId --adAccountId
1820  adaccounts:get-dsa-recommendations --accountId --adAccountId
1840  adaccounts:get-ios-fourteen-campaign-limits --accountId --adAccountId --applicationId
1862  adaccounts:get-value-rule-set <valueRuleSetId> --accountId
1882  adaccounts:hide-ad-comment <adId> <commentId> --since --until --hidden --body
1909  adaccounts:invite-ad-account-to-manager --accountId --managerCustomerId --clientCustomerId --validateOnly --body
1934  adaccounts:invite-ad-account-user --accountId --adAccountId --emailAddress --accessRole --validateOnly --body
1961  adaccounts:list-account-callouts --accountId --adAccountId --customerId
1983  adaccounts:list-account-sitelinks --accountId --adAccountId --customerId
2005  adaccounts:list-account-structured-snippets --accountId --adAccountId --customerId
2027  adaccounts:list-ad-account-user-invitation-approvals --accountId --adAccountId
2047  adaccounts:list-ad-account-user-invitations --accountId --adAccountId
2067  adaccounts:list-ad-account-users --accountId --adAccountId --businessId
2089  adaccounts:list-ad-accounts --accountId --adAccountId --limit --inScopeOnly --live
2115  adaccounts:list-ad-labels --accountId --adAccountId --customerId --limit --after
2141  adaccounts:list-ad-negative-keyword-lists --accountId --adAccountId --customerId --platform
2165  adaccounts:list-ad-studies --accountId --adAccountId --fields --limit --after
2191  adaccounts:list-ads-business-centers --accountId
2209  adaccounts:list-ads-instagram-accounts --accountId --adAccountId
2229  adaccounts:list-ads-instagram-posts --accountId --adAccountId --igUserId --limit --after
2255  adaccounts:list-advertisable-applications --accountId --adAccountId
2275  adaccounts:list-custom-conversions <accountId> --adAccountId
2295  adaccounts:list-high-demand-periods --accountId --campaignId --adSetId --limit --after
2321  adaccounts:list-meta-business-users --accountId --businessId
2341  adaccounts:list-meta-businesses --accountId --limit --after
2363  adaccounts:list-page-users --accountId --pageId --businessId
2385  adaccounts:list-tik-tok-ad-pixels --accountId --adAccountId --advertiserId --code
2409  adaccounts:list-value-rule-sets --accountId --adAccountId --limit --after
2433  adaccounts:remove-account-callout --accountId --adAccountId --customerId --assetId
2457  adaccounts:remove-account-sitelink --accountId --adAccountId --customerId --assetId
2481  adaccounts:remove-account-structured-snippet --accountId --adAccountId --customerId --assetId
2505  adaccounts:remove-ad-account-user --accountId --adAccountId --userId
2527  adaccounts:remove-ad-label <labelId> --accountId --adAccountId --customerId
2551  adaccounts:remove-page-user --accountId --pageId --userId
2573  adaccounts:replace-ad-negative-keyword-list-keywords <listId> --idempotency-key --accountId --adAccountId --customerId --platform --keywords --body
2605  adaccounts:reply-to-ad-comment <adId> <commentId> --since --until --text --body
2632  adaccounts:revoke-ad-account-user-invitation --accountId --adAccountId --invitationId
2654  adaccounts:set-up-ad-account-billing --accountId --adAccountId --paymentsAccountId --spendingLimit --budgetName --purchaseOrderNumber --validateOnly --body
2685  adaccounts:update-account-callouts --accountId --adAccountId --customerId --updates --body
2710  adaccounts:update-account-sitelinks --accountId --adAccountId --customerId --updates --body
2735  adaccounts:update-account-structured-snippets --accountId --adAccountId --customerId --updates --body
2760  adaccounts:update-ad-account --accountId --adAccountId --name --spendCap --resetAmountSpent --defaultDsaBeneficiary --defaultDsaPayor --trackingUrlTemplate --finalUrlSuffix --body
2795  adaccounts:update-ad-account-manager-link --accountId --managerCustomerId --clientCustomerId --managerLinkId --action --validateOnly --body
2824  adaccounts:update-ad-label <labelId> --accountId --adAccountId --customerId --name --backgroundColor --description --body
2855  adaccounts:update-ad-negative-keyword-list <listId> --idempotency-key --accountId --adAccountId --customerId --platform --name --body
2887  adaccounts:update-value-rule-set <valueRuleSetId> --accountId --name --rules --body
2912  adaccounts:withdraw-ad-account-user-invitation-approval --accountId --adAccountId --multiPartyAuthReviewId
2934  adaudiences:add-users-to-ad-audience <audienceId> --users --body
2955  adaudiences:create-ad-audience --accountId --adAccountId --name --description --type --matchRules --sourceType --trigger --lookbackDays --engagementSources --companies --pixelId --retentionDays --engagementSource --sourceId --event --sourceAudienceId --country --ratio --size --source --sourceIds --identityId --identityType --identityAuthorizedBcId --engagerType --engagementType --engagementDomains --campaignIds --adIds --pinIds --urlContains --rule --customerFileSource --spec --body
3042  adaudiences:delete-ad-audience <audienceId>
3059  adaudiences:get-ad-audience <audienceId>
3076  adaudiences:list-ad-audiences --accountId --adAccountId --platform --type
3100  adaudiences:remove-users-from-ad-audience <audienceId> --users --body
3121  adaudiences:replace-ad-audience-companies <audienceId> --companies --body
3142  adaudiences:update-ad-audience <audienceId> --name --description --spec --body
3167  adcampaignresults:get-campaign-result-events
3182  adcampaignresults:get-campaign-result-profit
3197  adcampaignresults:get-campaign-results-totals --fromDate --toDate --model --adAccountIds
3221  adcampaignresults:get-campaign-results-upload <uploadId>
3238  adcampaignresults:get-tag-new-ads
3253  adcampaignresults:list-campaign-result-metrics
3268  adcampaignresults:list-campaign-results --fromDate --toDate --model --campaignIds --limit --cursor
3296  adcampaignresults:set-campaign-result-events --eventNames --body
3315  adcampaignresults:set-campaign-result-metric <key> --label --kind --currency --formula --body
3342  adcampaignresults:set-campaign-result-profit --marginPercent --costPerOrder --body
3363  adcampaignresults:set-tag-new-ads --enabled --body
3382  adcampaignresults:upload-campaign-results --idempotency-key --rows --body
3404  adcampaigns:add-ad-keywords --idempotency-key --accountId --adSetId --keywords --negative --body
3432  adcampaigns:apply-google-recommendations --accountId --adAccountId --recommendations --body
3455  adcampaigns:attach-ad-group-assets <adSetId> --accountId --adAccountId --customerId --sitelinks --callouts --structuredSnippets --images --body
3488  adcampaigns:attach-campaign-assets <campaignId> --accountId --adAccountId --customerId --sitelinks --callouts --structuredSnippets --images --body
3521  adcampaigns:boost-post --idempotency-key --creativeFeatures --postId --platformPostId --accountId --adAccountId --name --campaignName --adSetName --goal --adSetId --existingCampaignId --identityId --identityType --budgetAmount --budgetType --lifetimeBudgetCap --budget --instagramAccountId --destinationType --whatsappPhoneNumber --workflowId --currency --startDate --endDate --schedule --targeting --locationTargetingType --rawTargeting --bidStrategy --bidAmount --roasAverageFloor --platformSpecificData --tracking --specialAdCategories --specialAdCategoryCountry --regionalRegulatedCategories --regionalRegulationIdentities --linkUrl --callToAction --sparkAuthCode --smartPlus --sparkPosts --promoCodes --promotedObject --dsaBeneficiary --dsaPayor --leadGenFormId --status --campaignStatus --adSetStatus --adStatus --budgetLevel --attributionSpec --bodies --retryOnServerError --rehostOnInstagramVideoRejection --smartTargeting --optimizationGoal --metaObjective --validateOnly --body
3661  adcampaigns:bulk-update-ad-campaign-status --idempotency-key --status --campaigns --body
3685  adcampaigns:create-ad-campaign --idempotency-key --accountId --adAccountId --name --goal --isSkadnetworkAttribution --promotedObject --buyingType --validateOnly --specialAdCategories --budgetAmount --budgetType --status --startDate --endDate --platformSpecificData --locationTargetingType --bidStrategy --bidAmount --roasAverageFloor --portfolioBidStrategyId --targetImpressionShare --manualCpc --networkSettings --body
3751  adcampaigns:create-ad-set --idempotency-key --accountId --platform --campaignId --name --status --maxCpc --adAccountId --customerId --budgetAmount --budgetType --startDate --endDate --targeting --promotedObject --optimizationGoal --bidStrategy --bidAmount --body
3805  adcampaigns:create-bid-strategy --accountId --adAccountId --customerId --name --type --targetCpa --targetRoas --targetImpressionShare --body
3838  adcampaigns:create-google-asset-group <campaignId> --name --finalUrls --finalMobileUrls --path1 --path2 --status --assets --listingGroupFilter --validateOnly --body
3875  adcampaigns:create-shared-budget --accountId --adAccountId --name --amount --type --body
3902  adcampaigns:create-standalone-ad --idempotency-key --accountId --adAccountId --name --campaignName --adSetName --adName --tracking --goal --smartTargeting --optimizationGoal --billingEvent --buyingType --rfPredictionId --promotion --creativeFeatures --catalogFormat --catalogIntroCards --multiAdvertiser --aiDisclosure --websiteOnly --retryOnServerError --validateOnly --budgetAmount --budgetType --status --campaignStatus --adSetStatus --adStatus --budgetLevel --currency --headline --longHeadline --body --description --bodies --headlines --descriptions --callToAction --linkUrl --leadGenFormId --imageUrl --images --video --creatives --adSetId --existingCampaignId --phoneNumber --existingCreativeId --businessName --boardId --organizationId --targeting --countries --countryGroups --cities --regions --ageMin --ageMax --interests --zips --metros --customLocations --behaviors --workPositions --workEmployers --workIndustries --incomeTier --languages --placements --savedTargetingId --rawTargeting --specialAdCategories --specialAdCategoryCountry --regionalRegulatedCategories --regionalRegulationIdentities --endDate --startDate --pageId --instagramAccountId --dynamicCreative --carouselCards --optimizeCardOrder --defaultLocale --translations --placementAssets --audienceId --campaignType --locationTargetingType --assetGroup --merchantCenter --demandGen --keywords --negativeKeywords --campaignNegativeKeywords --additionalHeadlines --additionalDescriptions --sitelinks --callouts --structuredSnippets --advantageAudience --attributionSpec --gender --bidStrategy --bidAmount --roasAverageFloor --portfolioBidStrategyId --targetImpressionShare --manualCpc --networkSettings --valueRuleSetId --valueRulesApplied --platformSpecificData --dsaBeneficiary --dsaPayor --brandIdentity --identityId --identityType --smartPlus --userOs --userDevice --isSkadnetworkAttribution --campaignAttribution --promotedObject --raw-body
4168  adcampaigns:delete-ad <adId>
4185  adcampaigns:delete-ad-campaign <campaignId> --platform --accountId --adAccountId --body
4210  adcampaigns:delete-ad-set <adSetId>
4227  adcampaigns:dismiss-ads-alert <alertId>
4244  adcampaigns:dismiss-google-recommendations --accountId --adAccountId --resourceNames --body
4267  adcampaigns:duplicate-ad <adId> --idempotency-key --adSetId --statusOption --renameStrategy --renamePrefix --renameSuffix --syncAfter --reuseSourceCreative --body
4303  adcampaigns:duplicate-ad-campaign <campaignId> --idempotency-key --platform --deepCopy --statusOption --startTime --endTime --renameStrategy --renamePrefix --renameSuffix --syncAfter --body
4343  adcampaigns:duplicate-ad-set <adSetId> --idempotency-key --platform --campaignId --deepCopy --statusOption --startTime --endTime --renameStrategy --renamePrefix --renameSuffix --syncAfter --websiteOnly --body
4387  adcampaigns:edit-campaign-negative-keyword-lists <campaignId> --idempotency-key --platform --add --remove --body
4415  adcampaigns:edit-campaign-negative-keywords <campaignId> --idempotency-key --platform --add --remove --body
4443  adcampaigns:edit-google-asset-group-assets <campaignId> <assetGroupId> --link --unlink --validateOnly --body
4469  adcampaigns:get-ad <adId> --live --accountId
4491  adcampaigns:get-ad-campaign-details <campaignId> --accountId --fields
4513  adcampaigns:get-ad-review <adId> --accountId
4533  adcampaigns:get-ad-set-details <adSetId> --accountId --fields
4555  adcampaigns:get-ad-set-targeting <adSetId> --platform
4575  adcampaigns:get-ad-tree --page --limit --source --platform --status --adAccountId --pageId --accountId --profileId --campaignId --updatedSince --search --fromDate --toDate --hasDelivery --minSpend --sort --timeIncrement --dailyLevel --compare --results --model --depth
4637  adcampaigns:get-ads-timeline --accountId --adAccountId --fromDate --toDate --platform --compare
4665  adcampaigns:get-campaign-ad-schedule <campaignId> --platform --includePerformance --windowDays --fromDate --toDate
4693  adcampaigns:get-campaign-bidding <campaignId> --accountId --platform --adAccountId --customerId
4719  adcampaigns:get-campaign-conversion-goals <campaignId>
4736  adcampaigns:get-campaign-targeting <campaignId> --platform
4756  adcampaigns:get-google-asset-group <campaignId> <assetGroupId>
4774  adcampaigns:get-tik-tok-smart-plus-ad-review <adId>
4791  adcampaigns:list-ad-campaigns --includeEmpty --page --limit --source --platform --status --adAccountId --campaignId --pageId --accountId --profileId --fromDate --toDate --hasDelivery --minSpend --live
4839  adcampaigns:list-ad-group-assets <adSetId> --accountId --adAccountId --customerId
4863  adcampaigns:list-ad-keywords --page --limit --accountId --adAccountId --profileId --campaignId --adSetId --status --matchType --negative --search
4901  adcampaigns:list-ad-sets --accountId --adAccountId --campaignId --adSetId --platform --status --page --limit --live --view
4937  adcampaigns:list-ads --page --limit --source --status --platform --accountId --adAccountId --pageId --profileId --campaignId --adSetId --platformAdId --effectiveObjectStoryId --effectiveInstagramMediaId --fromDate --toDate --view
4987  adcampaigns:list-ads-alerts --accountId --profileId --includeDismissed
5009  adcampaigns:list-ads-by-performance --accountId --adAccountId --fromDate --toDate --platform --sortBy --limit
5039  adcampaigns:list-bid-strategies --accountId --adAccountId --customerId --fromDate --toDate
5065  adcampaigns:list-campaign-assets <campaignId> --accountId --adAccountId --customerId
5089  adcampaigns:list-campaign-negative-keyword-lists <campaignId> --platform
5109  adcampaigns:list-campaign-negative-keywords <campaignId> --platform
5129  adcampaigns:list-google-asset-groups <campaignId>
5146  adcampaigns:list-google-recommendations --accountId --adAccountId --customerId --campaignId --types
5172  adcampaigns:list-shared-budgets --accountId --adAccountId
5192  adcampaigns:list-tik-tok-smart-plus-reviews --accountId --adAccountId --includeDeleted --maxAgeSeconds --page --pageSize
5220  adcampaigns:remove-ad-group-assets <adSetId> --accountId --adAccountId --customerId --assetResourceNames --adGroupAssetResourceNames
5248  adcampaigns:remove-ad-keyword <keywordId> --idempotency-key
5268  adcampaigns:remove-campaign-assets <campaignId> --accountId --adAccountId --customerId --assetResourceNames --campaignAssetResourceNames
5296  adcampaigns:remove-google-asset-group <campaignId> <assetGroupId> --validateOnly
5317  adcampaigns:replace-campaign-negative-keyword-lists <campaignId> --idempotency-key --platform --listIds --body
5343  adcampaigns:replace-campaign-negative-keywords <campaignId> --idempotency-key --platform --keywords --body
5369  adcampaigns:replace-google-listing-group-filters <campaignId> <assetGroupId> --tree --validateOnly --body
5393  adcampaigns:update-ad <adId> --idempotency-key --headlines --descriptions --finalUrls --path1 --path2 --assetGroup --demandGen --status --budget --targeting --creative --name --body
5439  adcampaigns:update-ad-campaign <campaignId> --idempotency-key --platform --accountId --bidStrategy --bidAmount --roasAverageFloor --portfolioBidStrategyId --allowSharedBudgetUpdate --targetImpressionShare --manualCpc --networkSettings --trackingUrlTemplate --finalUrlSuffix --sharedBudgetId --budget --name --platformSpecificData --body
5493  adcampaigns:update-ad-campaign-status <campaignId> --idempotency-key --status --platform --body
5519  adcampaigns:update-ad-group-assets <adSetId> --accountId --adAccountId --customerId --updates --body
5546  adcampaigns:update-ad-keyword <keywordId> --idempotency-key --status --cpcBid --body
5572  adcampaigns:update-ad-set <adSetId> --idempotency-key --platform --budget --status --name --bidStrategy --dsaBeneficiary --dsaPayor --regionalRegulatedCategories --regionalRegulationIdentities --smartTargeting --placements --startDate --endDate --targeting --bidAmount --roasAverageFloor --valueRuleSetId --valueRulesApplied --platformSpecificData --body
5632  adcampaigns:update-ad-set-status <adSetId> --idempotency-key --status --platform --body
5658  adcampaigns:update-ad-status <adId> --idempotency-key --status --body
5682  adcampaigns:update-bid-strategy <strategyId> --accountId --adAccountId --customerId --name --type --targetCpa --targetRoas --targetImpressionShare --body
5717  adcampaigns:update-campaign-ad-schedule <campaignId> --schedule --body
5738  adcampaigns:update-campaign-assets <campaignId> --accountId --adAccountId --customerId --updates --body
5765  adcampaigns:update-campaign-conversion-goals <campaignId> --goals --goalConfigLevel --customConversionGoalId --body
5790  adcampaigns:update-campaign-targeting <campaignId> --platform --targeting --body
5813  adcampaigns:update-google-asset-group <campaignId> <assetGroupId> --name --status --finalUrls --finalMobileUrls --path1 --path2 --validateOnly --body
5847  adcreatives:create-ad-creative --accountId --adAccountId --headline --body --description --callToAction --linkUrl --imageUrl --imageHash --carouselCards --instagramAccountId --optimizeCardOrder --urlTags --promotion --creativeFeatures --multiAdvertiser --aiDisclosure --raw-body
5898  adcreatives:delete-ad-creative <creativeId> --accountId
5918  adcreatives:delete-ad-video <videoId> --accountId --adAccountId
5940  adcreatives:generate-ad-previews --accountId --adAccountId --formats --existingCreativeId --creativeSpec --body
5967  adcreatives:get-ad-creative <creativeId> --accountId --fields --thumbnailWidth --thumbnailHeight
5993  adcreatives:get-ad-media <adId> --accountId
6013  adcreatives:get-ad-previews <adId> --accountId --formats
6035  adcreatives:get-ad-video-status <videoId> --accountId --adAccountId
6057  adcreatives:list-ad-creatives --accountId --adAccountId --fields --limit --after
6083  adcreatives:list-ad-images --accountId --adAccountId --fields --limit --after
6109  adcreatives:list-ad-videos --accountId --adAccountId --fields --limit --after
6135  adcreatives:list-ads-tik-tok-identities --accountId --adAccountId
6155  adcreatives:list-partnership-ad-content --accountId --creatorUsername --postUrl --onlyAllowlisted
6179  adcreatives:list-partnership-ad-permissions --accountId --creatorUsername
6199  adcreatives:set-partnership-ad-permission --accountId --creatorUsername --revoke --body
6222  adcreatives:update-ad-creative <creativeId> --accountId --name --body
6245  adcreatives:upload-ad-image --accountId --adAccountId --imageBase64 --filename --body
6270  adcreatives:upload-ad-video --accountId --adAccountId --videoUrl --videoBase64 --filename --name --async --body
6301  adinsights:create-ad-insights-report --accountId --objectId --level --fields --breakdowns --actionBreakdowns --actionAttributionWindows --actionReportTime --useUnifiedAttributionSetting --filtering --datePreset --fromDate --toDate --timeIncrement --body
6346  adinsights:generate-keyword-historical-metrics --accountId --adAccountId --customerId --keywords --countries --languageConstantId --network --includeAdultKeywords --includeAverageCpc --body
6381  adinsights:generate-keyword-ideas --accountId --adAccountId --customerId --seedKeywords --seedUrl --countries --languageConstantId --network --includeAdultKeywords --pageSize --pageToken --body
6420  adinsights:get-ad-analytics <adId> --fromDate --toDate --breakdowns
6444  adinsights:get-ad-insights-report <reportRunId> --accountId --limit --after
6468  adinsights:get-ads-search-terms --accountId --adAccountId --customerId --fromDate --toDate --campaignId --adSetId --adGroupId --pageToken
6502  adinsights:get-campaign-analytics <campaignId> --platform --fromDate --toDate --breakdowns
6528  adinsights:get-tik-tok-smart-plus-material-report --accountId --adAccountId --startDate --endDate --level --smartPlusAdIds --adGroupIds --page --pageSize
6562  adinsights:list-local-services-lead-conversations <leadId> --accountId --adAccountId --customerId --pageToken
6588  adinsights:list-local-services-leads --accountId --adAccountId --customerId --fromDate --toDate --leadType --leadStatus --chargedOnly --pageToken
6622  adinsights:query-ad-insights --accountId --objectId --query --adAccountId --reportType --dataLevel --dimensions --metrics --page --pageSize --customerId --pageToken --level --fields --breakdowns --actionBreakdowns --actionAttributionWindows --actionReportTime --useUnifiedAttributionSetting --filtering --datePreset --fromDate --toDate --timeIncrement --limit --after
6690  adlibrary:search-ad-library --platform --accountId --q --pageIds --advertiser --countries --adType --status --platforms --mediaType --languages --since --until --searchType --fields --includeMedia --limit --after
6742  adrules:create-ad-rule --name --accountId --adAccountId --level --campaignIds --filters --groups --lifecycle --conditions --actions --schedule --cooldownMinutes --enabled --body
6785  adrules:delete-ad-rule <ruleId>
6802  adrules:get-ad-rule <ruleId>
6819  adrules:get-ad-rule-hourly-windows --accountId --adAccountId
6839  adrules:list-ad-account-rule-alerts --accountId --adAccountId --limit --cursor
6863  adrules:list-ad-rule-activity --ruleId --accountId --type --from --to --limit --cursor
6893  adrules:list-ad-rule-alerts <ruleId> --state --limit --cursor
6917  adrules:list-ad-rule-runs <ruleId> --limit --skip
6939  adrules:list-ad-rule-templates
6954  adrules:list-ad-rules --accountId --adAccountId --limit --skip
6978  adrules:preview-ad-rule <ruleId>
6995  adrules:undo-ad-rule-activity <activityId>
7012  adrules:update-ad-rule <ruleId> --name --level --campaignIds --filters --groups --lifecycle --conditions --actions --schedule --cooldownMinutes --enabled --body
7053  adtargeting:browse-ad-targeting --accountId --adAccountId --type --parentNodeId --selectable
7079  adtargeting:estimate-ad-reach --accountId --adAccountId --spec --rawTargeting --optimizationGoal --body
7106  adtargeting:get-linked-in-bid-pricing --accountId --adAccountId --spec --campaignType --bidType --matchType --currency --objectiveType --optimizationTargetType --dailyBudget --body
7143  adtargeting:get-linked-in-supply-forecast --accountId --adAccountId --spec --campaignType --timeRangeStart --timeRangeEnd --objectiveType --optimizationTarget --dailyBudget --totalBudget --currency --competingBid --enableAudienceNetwork --enableAudienceExpansion --connectedTelevisionOnly --body
7190  adtargeting:search-ad-interests --q --accountId
7210  adtargeting:search-ad-targeting --accountId --q --dimension --geoType --countryCode --adAccountId --locale --limit
7242  analytics:cancel-tracking-window <windowId>
7259  analytics:get-content-decay --platform --profileId --accountId --source
7283  analytics:get-dashboard --profileId --platform --fromDate --toDate --compare --topPosts --recentPosts
7313  analytics:get-delta --cursor --limit --platform --profileId
7337  analytics:get-facebook-demographics --accountId --breakdown
7357  analytics:get-facebook-page-insights --accountId --metrics --fromDate --toDate --since --until --metricType
7387  analytics:get-facebook-post-earnings --accountId --postId --metrics
7409  analytics:get-facebook-post-reactions <accountId> --postId
7429  analytics:get-google-business-performance --accountId --metrics --fromDate --toDate --startDate --endDate
7457  analytics:get-google-business-search-keywords --accountId --startMonth --endMonth --pageToken
7481  analytics:get-google-metadata --accountId
7499  analytics:get-instagram-account-insights --accountId --metrics --fromDate --toDate --since --until --metricType --breakdown
7531  analytics:get-instagram-demographics --accountId --metric --breakdown --timeframe
7555  analytics:get-instagram-follower-history --accountId --metrics --fromDate --toDate --since --until --metricType
7585  analytics:get-instagram-online-followers --accountId
7603  analytics:get-linked-in-aggregate <accountId> --aggregation --fromDate --toDate --startDate --endDate --metrics
7633  analytics:get-linked-in-demographics --accountId --breakdown
7653  analytics:get-linked-in-org-aggregate --accountId --metrics --fromDate --toDate --since --until --metricType
7683  analytics:get-linked-in-post <accountId> --urn
7703  analytics:get-linked-in-post-reactions <accountId> --urn --limit --cursor
7727  analytics:get-pinterest-account-insights --accountId --metrics --fromDate --toDate --since --until --metricType
7757  analytics:get-post-authenticity <postId>
7774  analytics:get-post-samples --postId --fromDate --toDate --limit
7798  analytics:get-post-timeline --postId --fromDate --toDate
7820  analytics:get-posting-frequency --platform --profileId --accountId --source
7844  analytics:get-tik-tok-account-insights --accountId --metrics --fromDate --toDate --since --until --metricType
7874  analytics:get-tik-tok-demographics --accountId --breakdown
7894  analytics:get-tracking-window <windowId>
7911  analytics:get-you-tube-channel-insights --accountId --metrics --fromDate --toDate --since --until --metricType
7941  analytics:get-you-tube-daily-views --videoId --accountId --fromDate --toDate --startDate --endDate
7969  analytics:get-you-tube-demographics --accountId --videoId --breakdown --fromDate --toDate --startDate --endDate
7999  analytics:get-you-tube-video-retention --videoId --accountId --fromDate --toDate --startDate --endDate
8027  analytics:inspect-google-search-console-url --accountId --inspectionUrl --languageCode --body
8050  analytics:list-facebook-tagged-posts <accountId> --limit --cursor
8072  analytics:list-facebook-visitor-posts <accountId> --limit --cursor
8094  analytics:list-google-search-console-sitemaps --accountId
8112  analytics:list-post-authenticity --accountId --minScore --maxScore --from --to --limit --skip
8142  analytics:list-tracking-windows --accountId --status --limit --skip
8166  analytics:open-tracking-window --postId --accountId --url --trackingDays --requestedBy --body
8193  analytics:query-google-search-console-search --accountId --fromDate --toDate --dimensions --type --dimensionFilterGroups --aggregationType --rowLimit --startRow --dataState --body
8230  analytics:run-google-realtime-report --accountId --dimensions --metrics --dimensionFilter --metricFilter --orderBys --limit --minuteRanges --body
8263  analytics:run-google-report --accountId --dimensions --metrics --dimensionFilter --metricFilter --orderBys --limit --dateRanges --offset --keepEmptyRows --currencyCode --body
8302  analytics:sync-external-posts --accountId --url --postId --body
8325  apikeys:verify-credential
8340  automations:activate <automationId>
8357  automations:approve-approval <automationId> <approvalId> --token --body
8379  automations:backtest <automationId> --days
8399  automations:backtest-draft --days --name --status --trigger --subjects --conditions --alert --steps --limits --filter --description --orTriggers --graph --body
8443  automations:create --idempotency-key --name --status --trigger --subjects --conditions --alert --steps --limits --filter --description --orTriggers --graph --body
8487  automations:create-template --idempotency-key --name --description --from --automations --body
8515  automations:delete <automationId>
8532  automations:delete-template <templateId>
8549  automations:get <automationId>
8566  automations:get-approval <automationId> <approvalId>
8584  automations:get-catalog
8599  automations:get-controls
8614  automations:get-shared-template <shareToken>
8631  automations:get-template <templateId>
8648  automations:get-zernio-template <templateId>
8665  automations:install-shared-template <shareToken> --idempotency-key --inputs --targets --status --body
8693  automations:install-template <templateId> --idempotency-key --inputs --targets --status --body
8721  automations:install-zernio-template <templateId> --idempotency-key --inputs --targets --status --body
8749  automations:list --accountId --adAccountId --q --kind --limit --cursor
8777  automations:list-actions --automationId --accountId --type --from --to --limit --cursor
8807  automations:list-approvals <automationId> --status --limit
8829  automations:list-checks <automationId> --limit --cursor
8851  automations:list-templates --scope
8869  automations:pause <automationId>
8886  automations:preview <automationId> --limit
8906  automations:preview-draft --limit --name --status --trigger --subjects --conditions --alert --steps --limits --filter --description --orTriggers --graph --body
8950  automations:reject-approval <automationId> <approvalId> --token --body
8972  automations:take-over <automationId>
8989  automations:update <automationId> --if-match --name --description --status --trigger --orTriggers --graph --subjects --filter --conditions --alert --steps --limits --body
9035  automations:update-ad-account-controls --accountId --adAccountId --paused --dailyRaiseLimit --body
9060  automations:update-controls --paused --body
9079  automations:update-template <templateId> --name --description --visibility --from --automations --body
9108  blogs:create <accountId> --title --handle --body
9131  blogs:create-article <accountId> <blogId> --idempotency-key --title --bodyHtml --handle --tags --author --excerpt --image --seo --isPublished --publishDate --fieldData --body
9176  blogs:delete <accountId> <blogId>
9194  blogs:delete-article <accountId> <blogId> <articleId>
9213  blogs:get <accountId> <blogId>
9231  blogs:get-article <accountId> <blogId> <articleId>
9250  blogs:list <accountId> --limit --cursor
9272  blogs:list-articles <accountId> <blogId> --limit --cursor --handle
9297  blogs:update <accountId> <blogId> --title --handle --body
9321  blogs:update-article <accountId> <blogId> <articleId> --title --bodyHtml --handle --tags --author --excerpt --image --seo --isPublished --publishDate --fieldData --body
9364  brandedcalling:attach-branded-calling-numbers <id> --phoneNumberIds --signature --body
9387  brandedcalling:confirm-branded-calling-authorizer-email <id> --code --body
9408  brandedcalling:create-branded-calling-enterprise --idempotency-key --legalName --doingBusinessAs --organizationType --organizationLegalType --countryCode --jurisdictionOfIncorporation --website --fein --industry --numberOfEmployees --organizationContact --billingContact --physicalAddress --billingAddress --body
9456  brandedcalling:create-branded-calling-identity --idempotency-key --enterpriseId --displayName --callReasons --logoUrl --authorizer --references --body
9488  brandedcalling:delete-branded-calling-enterprise <id>
9505  brandedcalling:delete-branded-calling-identity <id>
9522  brandedcalling:detach-branded-calling-numbers <id> --phoneNumbers --body
9543  brandedcalling:get-branded-calling-enterprise <id>
9560  brandedcalling:get-branded-calling-identity <id>
9577  brandedcalling:list-branded-calling-call-reasons
9592  brandedcalling:list-branded-calling-enterprises
9607  brandedcalling:list-branded-calling-identities
9622  brandedcalling:list-branded-calling-identity-numbers <id>
9639  brandedcalling:preflight-branded-calling-identity --enterpriseId --displayName --callReasons --logoUrl --authorizer --references --body
9668  brandedcalling:resend-branded-calling-authorizer-code <id>
9685  brandedcalling:share-branded-calling-identity-form --enterpriseId --identityId --body
9706  brandedcalling:update-branded-calling-identity <id> --displayName --callReasons --logoUrl --authorizer --references --reviewAnswers --reviewNote --body
9739  businessagent:add-business-agent-allowlist-entry <accountId> --consumer_phone_number --body
9760  businessagent:add-business-agent-website <accountId> --url --included_sub_domains --included_url_patterns --excluded_sub_domains --excluded_url_patterns --single_urls --body
9791  businessagent:create-business-agent-connector <accountId> --name --description --base_url --connector_protocol --auth_type --auth_config --user_auth_injection_config --requires_certificate --body
9826  businessagent:create-business-agent-connector-tool <accountId> <connectorId> --name --description --request_definition --user_auth_required --user_auth_action_config --transformation_spec --body
9858  businessagent:create-business-agent-faq <accountId> --question --answer --metadata --body
9883  businessagent:create-business-agent-skill <accountId> --title --description --skill --body
9908  businessagent:create-business-agent-ui-skill <accountId> --title --component_type --status --instruction --flow_id --body
9937  businessagent:delete-business-agent-connector <accountId> <connectorId>
9955  businessagent:delete-business-agent-connector-tool <accountId> <connectorId> <toolId>
9974  businessagent:delete-business-agent-faq <accountId> <faqId>
9992  businessagent:delete-business-agent-file <accountId> <fileId>
10010  businessagent:delete-business-agent-skill <accountId> <skillId>
10028  businessagent:delete-business-agent-ui-skill <accountId> <uiSkillId>
10046  businessagent:delete-business-agent-website <accountId> <websiteId>
10064  businessagent:get-business-agent-budget <accountId>
10081  businessagent:get-business-agent-business-information <accountId>
10098  businessagent:get-business-agent-connector <accountId> <connectorId>
10116  businessagent:get-business-agent-connector-logs <accountId> <connectorId> --startTime --endTime --limit --toolId --includeStats --summaryOnly --topN
10149  businessagent:get-business-agent-connector-tool <accountId> <connectorId> <toolId>
10168  businessagent:get-business-agent-event <accountId> <eventId>
10186  businessagent:get-business-agent-faq <accountId> <faqId>
10204  businessagent:get-business-agent-file <accountId> <fileId>
10222  businessagent:get-business-agent-skill <accountId> <skillId>
10240  businessagent:get-business-agent-status <accountId>
10257  businessagent:get-business-agent-ui-skill <accountId> <uiSkillId>
10275  businessagent:get-business-agent-website <accountId> <websiteId>
10293  businessagent:list-business-agent-allowlist <accountId>
10310  businessagent:list-business-agent-connector-tools <accountId> <connectorId>
10328  businessagent:list-business-agent-connectors <accountId>
10345  businessagent:list-business-agent-faqs <accountId>
10362  businessagent:list-business-agent-files <accountId>
10379  businessagent:list-business-agent-settings <accountId> --agentId
10399  businessagent:list-business-agent-skills <accountId>
10416  businessagent:list-business-agent-ui-skills <accountId> --before --after --limit
10440  businessagent:list-business-agent-websites <accountId>
10457  businessagent:onboard-business-agent <accountId>
10474  businessagent:read-business-agent-evals <accountId> --jobId --summaryIds --evalIds
10498  businessagent:refresh-business-agent-connector-tools <accountId> <connectorId>
10516  businessagent:remove-business-agent-allowlist-entry <accountId> <entryId>
10534  businessagent:replace-business-agent-budget <accountId> --budgets --body
10555  businessagent:replace-business-agent-business-information <accountId> --payment_method --return_policy --purchase_info --delivery_and_shipping --business_description --contact_info --body
10586  businessagent:reset-business-agent-business-information <accountId>
10603  businessagent:run-business-agent-connector-tool <accountId> <connectorId> <toolId> --input --body
10626  businessagent:send-business-agent-event <accountId> --to --type --description --payload --body
10653  businessagent:send-business-agent-test-message <accountId> --message --conversationId --body
10676  businessagent:set-business-agent-connector-credentials <accountId> <connectorId> --kind --api_key_config --oauth_config --client_certificate --client_key --ca_certificate --body
10708  businessagent:start-business-agent-eval-run <accountId> --evalCaseIds --body
10729  businessagent:update-business-agent-connector <accountId> <connectorId> --name --description --base_url --connector_protocol --auth_type --auth_config --user_auth_injection_config --requires_certificate --body
10765  businessagent:update-business-agent-connector-tool <accountId> <connectorId> <toolId> --name --description --request_definition --user_auth_required --user_auth_action_config --transformation_spec --body
10798  businessagent:update-business-agent-faq <accountId> <faqId> --question --answer --metadata --body
10824  businessagent:update-business-agent-settings <accountId> --agentId --rollout --handoff --followup --ai_audience --never_say_phrases --body
10856  businessagent:update-business-agent-skill <accountId> <skillId> --title --description --skill --body
10882  businessagent:update-business-agent-ui-skill <accountId> <uiSkillId> --title --component_type --status --instruction --flow_id --body
10912  businessagent:update-business-agent-website <accountId> <websiteId> --url --included_sub_domains --included_url_patterns --excluded_sub_domains --excluded_url_patterns --single_urls --body
10944  businessagent:upload-business-agent-file <accountId> --url --fileName --body
10967  calendar:availability --participants --from --to --durationMinutes --intervalMinutes --roundTo --buffer --defaultOpenHours --method --body
11002  calendar:create-event --accountId --calendarId --title --description --location --start --end --allDay --timezone --participants --recurrence --reminders --conferencing --busy --visibility --metadata --notifyParticipants --body
11053  calendar:delete-event <eventId> --accountId --calendarId --notifyParticipants
11077  calendar:free-busy --accountIds --accounts --from --to --body
11102  calendar:get-event <eventId> --accountId --calendarId --timezone
11126  calendar:list-calendars --accountId
11144  calendar:list-event-instances <eventId> --accountId --calendarId --from --to --timezone --cursor --limit
11176  calendar:list-events --accountId --calendarId --from --to --title --location --showCancelled --expandRecurring --icalUid --sortOrder --cursor --limit --timezone
11218  calendar:rsvp-event <eventId> --accountId --calendarId --status --comment --sendResponse --body
11247  calendar:update-event <eventId> --accountId --calendarId --title --description --location --start --end --allDay --timezone --participants --recurrence --reminders --conferencing --busy --visibility --metadata --notifyParticipants --body
11300  calls:get <id>
11317  calls:get-recording <id> --as
11337  calls:list --channel --status --direction --number --search --before --limit
11367  changelog:list --type --impact --platform --before --cursor --limit
11395  comments:edit-inbox <postId> <commentId> --accountId --platform --content --body
11421  comments:like-post <postId> --accountId --reactionType --cid --body
11446  comments:pin-inbox <postId> <commentId> --accountId --body
11468  comments:set-moderation <postId> <commentId> --accountId --platform --moderationStatus --banAuthor --body
11496  comments:unlike-post <postId> --accountId --likeUri
11518  comments:unpin-inbox <postId> <commentId> --accountId
11539  commerce:add-discount-codes <discountId> --accountId --codes --body
11562  commerce:add-marketing-engagement <remoteId> --accountId --date --impressions --views --clicks --shares --likes --comments --adSpend --body
11599  commerce:add-product-images <productId> --accountId --images --body
11622  commerce:cancel-order <orderId> --accountId --reason --refund --restock --notifyCustomer --staffNote --body
11653  commerce:change-collection-channels <collectionId> --accountId --publish --unpublish --body
11678  commerce:change-collection-products <collectionId> --accountId --add --remove --body
11703  commerce:change-inventory <productId> --accountId --mode --changes --body
11728  commerce:change-product-channels <productId> --accountId --publish --unpublish --body
11753  commerce:change-product-state --accountId --productIds --action --body
11776  commerce:change-product-tags --accountId --productIds --add --remove --body
11801  commerce:create-catalog-sync --accountId --catalogAccountId --catalogId --body
11824  commerce:create-collection --accountId --title --descriptionHtml --handle --sortOrder --seo --image --productIds --body
11857  commerce:create-discount --accountId --title --method --type --code --percentage --amount --appliesOnEachItem --minimumSubtotal --minimumQuantity --usageLimit --oncePerCustomer --startsAt --endsAt --productIds --collectionIds --customerIds --body
11908  commerce:create-draft-order --idempotency-key --accountId --customerId --email --lineItems --discount --shipping --shippingAddress --note --tags --body
11946  commerce:create-menu --accountId --title --handle --items --body
11971  commerce:create-metaobject --accountId --type --handle --fields --body
11996  commerce:create-order-edit <orderId> --idempotency-key --accountId --add --quantities --notifyCustomer --staffNote --validateOnly --body
12030  commerce:create-page --accountId --title --handle --bodyHtml --isPublished --body
12057  commerce:create-product --accountId --title --descriptionHtml --handle --vendor --productType --tags --seo --status --images --options --variants --body
12098  commerce:create-product-options <productId> --accountId --options --createVariants --body
12123  commerce:create-product-variants <productId> --accountId --variants --body
12146  commerce:create-redirect --accountId --path --target --body
12169  commerce:create-refund <orderId> --idempotency-key --accountId --lineItems --shipping --amount --currency --note --notifyCustomer --validateOnly --body
12207  commerce:delete-catalog-sync <syncId>
12224  commerce:delete-collection <collectionId> --accountId
12244  commerce:delete-collection-metafields <collectionId> --accountId --keys
12266  commerce:delete-discount <discountId> --accountId
12286  commerce:delete-marketing-activity <remoteId> --accountId
12306  commerce:delete-menu <menuId> --accountId
12326  commerce:delete-metaobject <metaobjectId> --accountId
12346  commerce:delete-page <pageId> --accountId
12366  commerce:delete-price-list-prices <priceListId> --accountId --variantIds
12388  commerce:delete-product-metafields <productId> --accountId --keys
12410  commerce:delete-product-options <productId> --accountId --names
12432  commerce:delete-product-variants <productId> --accountId --variantIds
12454  commerce:delete-redirect <redirectId> --accountId
12474  commerce:duplicate-product <productId> --accountId --title --status --includeImages --body
12501  commerce:get-catalog-sync <syncId>
12518  commerce:get-collection <collectionId> --accountId
12538  commerce:get-customer <customerId> --accountId
12558  commerce:get-discount <discountId> --accountId
12578  commerce:get-draft-order <draftOrderId> --accountId
12598  commerce:get-menu <menuId> --accountId
12618  commerce:get-metaobject <metaobjectId> --accountId
12638  commerce:get-order <orderId> --accountId
12658  commerce:get-page <pageId> --accountId
12678  commerce:get-product <productId> --accountId
12698  commerce:get-store --accountId
12716  commerce:list-catalog-syncs --accountId
12734  commerce:list-channels --accountId
12752  commerce:list-collection-metafields <collectionId> --accountId
12772  commerce:list-collections --accountId --limit --cursor --query
12796  commerce:list-customers --accountId --limit --cursor --email --phone --search
12824  commerce:list-discounts --accountId --limit --cursor --query
12848  commerce:list-inventory --accountId --productId
12868  commerce:list-locations --accountId
12886  commerce:list-markets --accountId
12904  commerce:list-menus --accountId
12922  commerce:list-metaobject-definitions --accountId
12940  commerce:list-metaobjects --accountId --type --limit --cursor
12964  commerce:list-orders --accountId --limit --cursor --createdAfter --createdBefore --updatedAfter --customerId --email --number
12998  commerce:list-pages --accountId --limit --cursor --query
13022  commerce:list-price-lists --accountId
13040  commerce:list-product-metafields <productId> --accountId
13060  commerce:list-products --accountId --limit --cursor --status --query --collectionId
13088  commerce:list-redirects --accountId --limit --cursor --query
13112  commerce:remove-product-images <productId> --accountId --imageIds
13134  commerce:reorder-collection-products <collectionId> --accountId --moves --body
13157  commerce:reorder-product-images <productId> --accountId --imageIds --body
13180  commerce:run-catalog-sync <syncId>
13197  commerce:send-draft-order-invoice <draftOrderId> --accountId --to --subject --customMessage --body
13224  commerce:set-collection-metafields <collectionId> --accountId --metafields --body
13247  commerce:set-discount-active <discountId> --accountId --active --body
13270  commerce:set-price-list-prices <priceListId> --accountId --prices --body
13293  commerce:set-product-metafields <productId> --accountId --metafields --body
13316  commerce:update-collection <collectionId> --accountId --title --descriptionHtml --handle --sortOrder --seo --image --body
13349  commerce:update-discount <discountId> --accountId --title --code --percentage --amount --appliesOnEachItem --minimumSubtotal --minimumQuantity --usageLimit --oncePerCustomer --startsAt --endsAt --body
13392  commerce:update-menu <menuId> --accountId --title --handle --items --body
13419  commerce:update-metaobject <metaobjectId> --accountId --handle --fields --body
13444  commerce:update-order <orderId> --accountId --shippingAddress --body
13467  commerce:update-page <pageId> --accountId --title --handle --bodyHtml --isPublished --body
13496  commerce:update-product <productId> --accountId --title --descriptionHtml --handle --vendor --productType --tags --seo --body
13531  commerce:update-product-prices <productId> --accountId --variants --body
13554  commerce:update-redirect <redirectId> --accountId --path --target --body
13579  commerce:upsert-marketing-activity --accountId --remoteId --title --url --previewImageUrl --utm --tactic --channel --status --budget --adSpend --startedAt --endedAt --body
13622  connect:add-org-connection-mailbox <orgConnectionId> --email --name --body
13645  connect:ads <platform> --identityProvider --loginMode --permissionLevel --pageId --profileId --accountId --redirect_url --headless --force --adAccountId --adAccountIds --welcome --brandName --logoUrl --primaryColor --welcomeTheme
13695  connect:app-lovin-ads-credentials --apiKey --eventKey --reportKey --name --profileId --state --redirect_url --body
13726  connect:assign-google-business-location <accountId> --profileId --selectedLocationId --googleAccountId --body
13751  connect:attentive-credentials --apiKey --name --profileId --state --redirect_url --body
13778  connect:awin-credentials --apiKey --advertiserId --name --profileId --state --redirect_url --body
13807  connect:complete-meta-ads-business-login --state --code --error
13829  connect:complete-whats-app-phone-selection --x-connect-token --x-temp-token --profileId --phoneNumberId --wabaId --tempToken --connectFlow --userProfile --redirect_url --body
13865  connect:configure-tik-tok-ads-brand-identity --accountId --displayName --imageUrl --body
13888  connect:create-google-business-location <accountId> --idempotency-key --title --languageCode --primaryCategory --additionalCategories --storefrontAddress --serviceArea --phone --websiteUri --description --regularHours --validateOnly --body
13932  connect:create-google-org-connection --profileId --domain --scopes --adminEmail --allowedEmails --body
13959  connect:create-microsoft-org-connection --profileId --scopes --allowedEmails --redirectUrl --body
13984  connect:create-o-auth-app --platform --label --clientId --clientSecret --metaAppId --metaAppSecret --slackSigningSecret --scopeAreas --body
14017  connect:create-pinterest-board <accountId> --name --description --privacy --body
14042  connect:create-platform-invite --profileId --platform --accountId --loginMethod --expiresInDays --body
14069  connect:create-youtube-playlist <accountId> --title --description --privacy --body
14094  connect:delete-o-auth-app <appId> --confirm
14114  connect:delete-org-connection <orgConnectionId>
14131  connect:discord-channel --guildId --channelId --channelIds --profileId --redirect_url --body
14158  connect:get-amazon-ads-url --profileId --redirect_url --reconnectAccountId --region
14182  connect:get-campaign-manager-url --profileId --redirect_url --reconnectAccountId
14204  connect:get-email-url --profileId --redirect_url --email --name --reconnectAccountId
14230  connect:get-facebook-pages <accountId> --refresh
14250  connect:get-gmb-locations <accountId> --search --filter --limit
14274  connect:get-gohighlevel-url --profileId --redirect_url
14294  connect:get-google-analytics-url --profileId --redirect_url --reconnectAccountId --welcome --brandName --logoUrl --primaryColor --welcomeTheme
14326  connect:get-google-search-console-url --profileId --redirect_url --reconnectAccountId --welcome --brandName --logoUrl --primaryColor --welcomeTheme
14358  connect:get-handoff <handoffId>
14375  connect:get-hub-spot-url --profileId --redirect_url
14395  connect:get-linked-in-organizations <accountId>
14412  connect:get-o-auth-app <appId>
14429  connect:get-org-connection <orgConnectionId>
14446  connect:get-page-webhook-subscription <accountId>
14463  connect:get-pending-o-auth-data --token
14481  connect:get-pinterest-boards <accountId>
14498  connect:get-reddit-flairs <accountId> --subreddit
14518  connect:get-reddit-subreddits <accountId>
14535  connect:get-salesforce-url --profileId --environment --redirect_url
14557  connect:get-shopify-url --profileId --shop --redirect_url
14579  connect:get-stripe-url --profileId --redirect_url --reconnectAccountId
14601  connect:get-subreddit-rules <accountId> <subreddit>
14619  connect:get-url <platform> --profileId --reconnectAccountId --oauthAppId --purpose --expectedPlatformUserId --expectedUsername --expectedPhoneNumber --forceReauth --allowNoLocation --redirect_url --scopes --loginHint --headless --loginMethod --onboarding --signup --brandName --primaryColor --welcome --welcomeTheme --logoUrl --language --handoff
14683  connect:get-webflow-url --profileId --redirect_url
14703  connect:get-wechat-ip-whitelist
14718  connect:get-welcome-screen
14733  connect:get-whats-app-sdk-config --x-connect-token
14751  connect:get-wix-url --profileId --redirect_url
14771  connect:get-word-press-auth-url --profileId --redirect_url
14791  connect:get-youtube-captions <accountId> --videoId --language --format --refresh
14817  connect:get-youtube-playlists <accountId>
14834  connect:handle-o-auth-callback <platform> --code --state --profileId --body
14859  connect:impact-credentials --accountSid --authToken --programId --eventTypeId --name --profileId --state --redirect_url --body
14892  connect:klaviyo-credentials --apiKey --name --profileId --state --redirect_url --body
14919  connect:line-credentials --channelId --channelSecret --state --redirect_url --body
14944  connect:list-campaign-manager-profiles --pendingDataToken
14962  connect:list-google-analytics-properties --pendingDataToken
14980  connect:list-google-business-categories <accountId> --regionCode --languageCode --query --pageToken
15006  connect:list-google-search-console-sites --pendingDataToken
15024  connect:list-instagram-pages --profileId --tempToken --connectFlow --x-temp-token
15049  connect:list-o-auth-apps --limit --cursor
15069  connect:list-org-connection-users <orgConnectionId> --cursor
15089  connect:list-org-connections --profileId
15107  connect:list-slack-channels --profileId --pendingDataToken --accountId --redirect_url --scopes --purpose
15135  connect:list-whats-app-phone-numbers --profileId --tempToken --connectFlow --x-temp-token --x-connect-token
15162  connect:open-ai-ads-credentials --apiKey --profileId --state --redirect_url --redirectUri --body
15189  connect:resync-page-webhook-subscription <accountId>
15206  connect:search-google-business-locations <accountId> --query --location --pageSize --body
15231  connect:select-campaign-manager-profile --pendingDataToken --cmProfileId --body
15252  connect:select-google-analytics-property --pendingDataToken --propertyId --body
15273  connect:select-google-search-console-site --pendingDataToken --siteUrl --body
15294  connect:select-instagram-account --profileId --pageId --pageIds --tempToken --connectFlow --scopes --redirect_url --body
15325  connect:set-reddit-post-flair <accountId> --subreddit --postId --flairTemplateId --text --body
15352  connect:shopify-with-token --profileId --shop --accessToken --body
15375  connect:slack-channel --profileId --channelId --channelIds --redirect_url --pendingDataToken --accountId --body
15404  connect:snapchat-ads-credentials --accessToken --pixelId --name --profileId --state --redirect_url --body
15433  connect:start-microsoft-admin-consent --accountId --redirectUrl
15453  connect:taboola-ads-credentials --taboolaAccountId --name --profileId --state --redirect_url --body
15480  connect:test-o-auth-app <appId>
15497  connect:trade-desk-ads-credentials --advertiserId --trackerId --name --profileId --state --redirect_url --body
15526  connect:update-facebook-page <accountId> --selectedPageId --body
15547  connect:update-gmb-location <accountId> --selectedLocationId --googleAccountId --body
15570  connect:update-linked-in-organization <accountId> --accountType --selectedOrganization --body
15593  connect:update-o-auth-app <appId> --label --clientSecret --metaAppId --metaAppSecret --slackSigningSecret --scopeAreas --body
15624  connect:update-org-connection <orgConnectionId> --allowedEmails --adminEmail --body
15647  connect:update-pinterest-boards <accountId> --defaultBoardId --defaultBoardName --body
15670  connect:update-reddit-subreddits <accountId> --defaultSubreddit --body
15691  connect:update-welcome-screen --showByDefault --brandName --logoUrl --theme --body
15716  connect:update-youtube-default-playlist <accountId> --defaultPlaylistId --defaultPlaylistName --body
15739  connect:verify-org-connection <orgConnectionId> --email --body
15760  connect:vote-reddit-thing <accountId> --thingId --direction --body
15783  connect:webflow-with-site-token --profileId --siteToken --body
15804  connect:wechat-credentials --appId --appSecret --state --displayName --redirect_url --body
15831  connect:whats-app-credentials --profileId --accessToken --wabaId --phoneNumberId --pin --oauthAppId --body
15860  connect:whats-app-embedded-signup --x-connect-token --code --profileId --wabaId --phoneNumberId --isCoexistence --expectedPhoneNumber --redirect_url --echoConnectToken --body
15896  connect:whop-ads-credentials --apiKey --profileId --state --redirect_url --body
15921  connect:word-press-with-application-password --profileId --siteUrl --username --applicationPassword --body
15946  connectedapps:list-connected-apps
15961  connectedapps:revoke-connected-app <clientId>
15978  contacts:autocomplete --accountId --q --limit
16000  contacts:list-groups --accountId
16018  contentretention:get-content-retention
16033  contentretention:update-content-retention --mode --body
16052  conversionaudit:audit-conversion-tracking --url
16070  conversionaudit:create-conversion-audit-monitor --url --body
16089  conversionaudit:delete-conversion-audit-monitor <monitorId>
16106  conversionaudit:get-latest-conversion-audit --host
16124  conversionaudit:get-meta-conversion-audit --accountId --adAccountId --pixelId
16146  conversionaudit:list-conversion-audit-monitors
16161  conversions:add-ad-associations <destinationId> --accountId --adAccountId --campaignIds --body
16186  conversions:add-associations <accountId> <destinationId> --adAccountId --campaignIds --body
16210  conversions:adjust --accountId --destinationId --adjustments --body
16233  conversions:check-tracking-site-proxy <siteId>
16250  conversions:create-action --accountId --adAccountId --customerId --name --type --defaultValue --alwaysUseDefaultValue --category --countingType --defaultCurrency --clickThroughLookbackWindowDays --viewThroughLookbackWindowDays --primaryForGoal --body
16293  conversions:create-ad-custom --accountId --adAccountId --name --pixelId --customEventType --rule --body
16322  conversions:create-ad-destination --accountId --adAccountId --name --type --attributionType --postClickAttributionWindowSize --viewThroughAttributionWindowSize --valueType --value --autoAssociationType --countingType --primaryForGoal --body
16363  conversions:create-custom-goal --accountId --adAccountId --customerId --name --conversionActionIds --body
16390  conversions:create-destination <accountId> --adAccountId --name --type --attributionType --postClickAttributionWindowSize --viewThroughAttributionWindowSize --valueType --value --autoAssociationType --countingType --primaryForGoal --body
16431  conversions:create-event-destination --profileId --accountId --destinationId --eventNames --body
16456  conversions:create-forwarding-rule --profileId --accountId --destinationId --eventNames --sources --eventNameMap --valueOverride --valueCondition --apiSecret --body
16491  conversions:create-tracking-site --idempotency-key --profileId --storeAccountId --url --body
16517  conversions:delete-ad-destination <destinationId> --accountId --adAccountId
16539  conversions:delete-destination <accountId> <destinationId> --adAccountId
16560  conversions:delete-event-destination <destinationId>
16577  conversions:delete-forwarding-rule <ruleId>
16594  conversions:delete-tracking-site <siteId>
16611  conversions:get-ad-destination <destinationId> --accountId --adAccountId
16633  conversions:get-ad-metrics <destinationId> --accountId --adAccountId --startDate --endDate --granularity
16661  conversions:get-destination <accountId> <destinationId> --adAccountId
16682  conversions:get-event <eventId> --profileId
16702  conversions:get-events-accuracy --profileId --period
16722  conversions:get-events-overview --profileId
16740  conversions:get-events-overview-daily --profileId --period --eventName --sources --platform
16766  conversions:get-ltv-cohorts --profileId --fromMonth --toMonth
16788  conversions:get-metrics <accountId> <destinationId> --adAccountId --startDate --endDate --granularity
16815  conversions:get-paths --profileId --fromDate --toDate --limit
16839  conversions:get-quality --accountId --destinationId
16859  conversions:get-survey-answers --profileId --fromDate --toDate
16881  conversions:get-tracking-site <siteId>
16898  conversions:list-actions --accountId --adAccountId --customerId --type
16922  conversions:list-ad-associations <destinationId> --accountId --adAccountId
16944  conversions:list-ad-custom --accountId --adAccountId
16964  conversions:list-ad-destinations --accountId
16982  conversions:list-ad-goals --accountId --adAccountId --customerId
17004  conversions:list-associations <accountId> <destinationId> --adAccountId
17025  conversions:list-custom-goals --accountId --adAccountId --customerId
17047  conversions:list-destinations <accountId>
17064  conversions:list-event-destinations --profileId
17082  conversions:list-event-names --profileId
17100  conversions:list-events --profileId --limit --from --to --eventName --source --platform --deliveryStatus --fromAd --campaignId --cursor
17138  conversions:list-forwarding-rules --profileId
17156  conversions:list-tracking-sites --profileId --limit --cursor
17178  conversions:remove-ad-associations <destinationId> --accountId --adAccountId --campaignIds
17202  conversions:remove-associations <accountId> <destinationId> --adAccountId --campaignIds
17225  conversions:remove-custom-goal <goalId> --accountId --adAccountId --customerId
17249  conversions:restate-event <eventId> --profileId --value --currency --body
17274  conversions:retract-event <eventId> --profileId
17294  conversions:rotate-tracking-site-key <siteId> --idempotency-key
17314  conversions:send --accountId --destinationId --events --testCode --consent --body
17341  conversions:send-events --idempotency-key --profileId --events --destinations --consent --testCode --mode --body
17373  conversions:update-action <actionId> --accountId --adAccountId --customerId --name --status --defaultValue --alwaysUseDefaultValue --category --countingType --defaultCurrency --clickThroughLookbackWindowDays --viewThroughLookbackWindowDays --primaryForGoal --body
17418  conversions:update-ad-destination <destinationId> --accountId --adAccountId --name --enabled --attributionType --postClickAttributionWindowSize --viewThroughAttributionWindowSize --valueType --value --body
17455  conversions:update-ad-goals --accountId --adAccountId --customerId --goals --body
17480  conversions:update-custom-goal <goalId> --accountId --adAccountId --customerId --name --conversionActionIds --body
17509  conversions:update-destination <accountId> <destinationId> --adAccountId --name --enabled --attributionType --postClickAttributionWindowSize --viewThroughAttributionWindowSize --valueType --value --body
17545  conversions:update-forwarding-rule <ruleId> --apiSecret --eventNameMap --valueOverride --valueCondition --body
17572  conversions:update-tracking-site <siteId> --name --pixels --consentModeBridge --domains --consentMode --customHostname --proxyPath --googleTagIds --body
17607  creatorcampaigns:activate-creator-campaign <campaignId>
17624  creatorcampaigns:approve-campaign-draft <campaignId> <draftId> --idempotency-key
17645  creatorcampaigns:approve-campaign-participant <campaignId> <participantId> --idempotency-key
17666  creatorcampaigns:approve-campaign-sample <campaignId> <sampleId> --idempotency-key
17687  creatorcampaigns:approve-campaign-submission <campaignId> <submissionId> --idempotency-key
17708  creatorcampaigns:close-creator-campaign <campaignId>
17725  creatorcampaigns:create-campaign-adjustment <campaignId> --idempotency-key --participantId --amountCents --cause --body
17753  creatorcampaigns:create-campaign-invite-link <campaignId>
17770  creatorcampaigns:create-campaign-participant <campaignId> --idempotency-key --displayName --email --body
17796  creatorcampaigns:create-campaign-payout-batch <campaignId> --idempotency-key --participantIds --excludeParticipantIds --paymentMethodId --body
17824  creatorcampaigns:create-creator-campaign --idempotency-key --profileId --name --brandName --economics --caps --platforms --contentRules --startsAt --endsAt --trackingDays --holdDays --maxPostAgeMinutes --settlement --branding --landingUrl --codeDiscountPercent --autoPayout --joinApproval --requireDraftApproval --storeAccountId --sampleProductIds --sampleContentDueDays --body
17888  creatorcampaigns:decline-campaign-sample <campaignId> <sampleId> --idempotency-key --reason --body
17913  creatorcampaigns:deny-campaign-participant <campaignId> <participantId> --idempotency-key
17934  creatorcampaigns:get-campaign-ad-results <campaignId> --rankBy --from --to
17958  creatorcampaigns:get-campaign-draft <campaignId> <draftId>
17976  creatorcampaigns:get-campaign-participant <campaignId> <participantId>
17994  creatorcampaigns:get-campaign-report <campaignId>
18011  creatorcampaigns:get-campaign-submission <campaignId> <submissionId>
18029  creatorcampaigns:get-creator-campaign <campaignId>
18046  creatorcampaigns:launch-campaign-ads <campaignId> --idempotency-key --submissionIds --network --accountId --adAccountId --adSetId --existingCampaignId --dailyBudget --identity --body --headline --callToAction --linkUrl --status --raw-body
18094  creatorcampaigns:list-campaign-drafts <campaignId> --status --participantId --limit --skip
18120  creatorcampaigns:list-campaign-ledger <campaignId> --participantId --kind --limit --skip
18146  creatorcampaigns:list-campaign-orders <campaignId> --participantId --status --limit --skip
18172  creatorcampaigns:list-campaign-participants <campaignId> --status --limit --skip
18196  creatorcampaigns:list-campaign-payables <campaignId>
18213  creatorcampaigns:list-campaign-payout-batches <campaignId> --limit --skip
18235  creatorcampaigns:list-campaign-samples <campaignId> --status --participantId --limit --skip
18261  creatorcampaigns:list-campaign-submissions <campaignId> --status --participantId --flag --platform --minScore --maxScore --q --sort --order --limit --skip
18301  creatorcampaigns:list-creator-campaigns --status --profileId --q --limit --skip
18327  creatorcampaigns:move-campaign-participant <campaignId> <participantId> --targetCampaignId --body
18349  creatorcampaigns:pause-creator-campaign <campaignId>
18366  creatorcampaigns:preview-campaign-payout-batch <campaignId> --participantIds --excludeParticipantIds --body
18389  creatorcampaigns:raise-creator-campaign-budget <campaignId> --idempotency-key --budgetCents --body
18413  creatorcampaigns:reinstate-campaign-participant <campaignId> <participantId>
18431  creatorcampaigns:reject-campaign-draft <campaignId> <draftId> --idempotency-key --reason --body
18456  creatorcampaigns:reject-campaign-submission <campaignId> <submissionId> --idempotency-key --reason --body
18481  creatorcampaigns:remove-campaign-participant <campaignId> <participantId>
18499  creatorcampaigns:reopen-campaign-submission <campaignId> <submissionId> --idempotency-key
18520  creatorcampaigns:request-campaign-draft-revision <campaignId> <draftId> --idempotency-key --note --comments --body
18547  creatorcampaigns:resend-campaign-participant-invite <campaignId> <participantId> --idempotency-key
18568  creatorcampaigns:settle-campaign-participant <campaignId> <participantId> --idempotency-key --amountCents --externalReference --recordOnly --body
18597  creatorcampaigns:ship-campaign-sample <campaignId> <sampleId> --idempotency-key --trackingUrl --body
18622  creatorcampaigns:suspend-campaign-participant <campaignId> <participantId>
18640  creatorcampaigns:update-creator-campaign <campaignId> --name --brandName --platforms --contentRules --startsAt --endsAt --trackingDays --holdDays --maxPostAgeMinutes --settlement --economics --caps --branding --landingUrl --codeDiscountPercent --autoPayout --joinApproval --requireDraftApproval --storeAccountId --sampleProductIds --sampleContentDueDays --body
18701  creatorportal:create-creator-payout-login <token>
18718  creatorportal:get-creator-payout-statement <token> <transferId>
18736  creatorportal:get-creator-payouts <token> --limit --skip
18758  creatorportal:get-creator-portal <token>
18775  creatorportal:join-creator-campaign <token> --displayName --email --body
18798  creatorportal:presign-creator-draft-upload <token> --filename --contentType --size --body
18823  creatorportal:recover-creator-portal-links --email --campaignId --body
18844  creatorportal:remove-creator-account <token> <accountId>
18862  creatorportal:request-creator-sample <token> --productId --variantId --shippingAddress --note --body
18889  creatorportal:set-creator-spark-code <token> <submissionId> --sparkAuthCode --body
18911  creatorportal:start-creator-connect <token> --platform --windowUrl --body
18934  creatorportal:start-creator-payouts <token> --action --country --body
18957  creatorportal:submit-creator-draft <token> --mediaUrl --mediaType --caption --revisionOf --body
18984  creatorportal:submit-creator-post <token> --url --draftId --body
19007  crm:create-activity <accountId> <contactId> --body --subject --channel --direction --occurredAt --raw-body
19037  crm:create-contact <accountId> --firstName --lastName --email --phone --company --ownerId --properties --createAs --body
19072  crm:get-contact <accountId> <contactId> --properties --includeRaw
19095  crm:get-deal <accountId> <dealId> --properties --includeRaw
19118  crm:list-deals <accountId> --stage --updatedSince --properties --includeRaw --limit --cursor
19148  crm:list-owners <accountId> --includeRaw --limit --cursor
19172  crm:search-contacts <accountId> --q --email --phone --properties --includeRaw --limit --cursor
19204  crm:update-contact <accountId> <contactId> --firstName --lastName --email --phone --company --ownerId --properties --body
19238  crm:update-deal <accountId> <dealId> --name --stage --amount --currency --closeDate --ownerId --properties --body
19272  discord:add-member-role <guildId> <userId> <roleId> --accountId
19294  discord:create-guild-role <guildId> --accountId --name --color --hoist --mentionable --permissions --body
19326  discord:create-scheduled-event <guildId> --accountId --name --description --startsAt --entity --imageDataUri --body
19357  discord:create-thread <channelId> --accountId --name --messageId --autoArchiveDuration --body
19385  discord:crosspost-message <channelId> <messageId> --accountId
19406  discord:delete-guild-role <guildId> <roleId> --accountId
19427  discord:delete-message <channelId> <messageId> --accountId
19448  discord:delete-scheduled-event <guildId> <eventId> --accountId
19469  discord:edit-guild-role <guildId> <roleId> --accountId --name --color --hoist --mentionable --permissions --body
19502  discord:get-channels <accountId>
19519  discord:get-guild-member <guildId> <userId> --accountId
19540  discord:get-scheduled-event <guildId> <eventId> --accountId
19561  discord:get-settings <accountId>
19578  discord:list-guild-members <guildId> --accountId --limit --after
19602  discord:list-guild-roles <guildId> --accountId
19622  discord:list-pinned-messages <channelId> --accountId
19642  discord:list-scheduled-events <guildId> --accountId --withUserCount
19664  discord:pin-message <channelId> <messageId> --accountId
19685  discord:remove-member-role <guildId> <userId> <roleId> --accountId
19707  discord:search-guild-members <guildId> --accountId --query --limit
19731  discord:send-direct-message --accountId --userId --content --embeds --attachments --tts --body
19760  discord:unpin-message <channelId> <messageId> --accountId
19781  discord:update-scheduled-event <guildId> <eventId> --accountId --name --description --startsAt --endsAt --location --status --imageDataUri --body
19817  discord:update-settings <accountId> --webhookUsername --webhookAvatarUrl --channelId --body
19842  email:add-shared-mailbox --accountId --address --displayName --body
19865  email:cancel-scheduled <scheduleId> --accountId
19885  email:create-draft --idempotency-key --accountId --to --cc --bcc --replyTo --fromName --from --appendSignature --signatureId --subject --text --html --attachments --headers --metadata --inReplyTo --replyAll --forwardOf --includeAttachments --excludeAttachmentIds --trackOpens --trackLinks --trackReplies --body
19951  email:create-imap-account --profileId --email --name --password --imap --smtp --identities --dryRun --allowSelfSignedCertificate --reconnectAccountId --body
19988  email:create-label --accountId --name --color --body
20011  email:create-signature --accountId --name --html --text --defaultFor --body
20038  email:declare-send-as --accountId --email --name --body
20061  email:delete-draft <draftId> --accountId
20081  email:delete-label <labelId> --accountId
20101  email:delete-send-as <email> --accountId
20121  email:delete-signature <signatureId>
20138  email:discover-imap-settings --email --body
20157  email:download-attachment <attachmentId> --accountId --messageId
20179  email:forward-message <messageId> --idempotency-key --accountId --to --cc --bcc --replyTo --fromName --from --appendSignature --signatureId --subject --text --html --attachments --includeAttachments --excludeAttachmentIds --metadata --trackOpens --trackLinks --trackReplies --body
20239  email:get-draft <draftId> --accountId
20259  email:get-message <messageId> --accountId --includeHeaders --raw --clean
20285  email:get-scheduled <scheduleId> --accountId
20305  email:get-signature <signatureId>
20322  email:get-thread <threadId> --accountId --clean
20344  email:import-signatures --accountId
20362  email:list-drafts --accountId --limit --cursor
20384  email:list-folders --accountId
20402  email:list-labels --accountId
20420  email:list-messages --accountId --folder --unread --starred --hasAttachment --subject --from --to --cc --bcc --anyEmail --after --before --searchQueryNative --sortOrder --cursor --limit
20470  email:list-scheduled-emails --accountId --status --cursor --limit
20494  email:list-send-as --accountId
20512  email:list-shared-mailboxes --accountId
20530  email:list-signatures --accountId
20548  email:list-threads --accountId --folder --unread --starred --hasAttachment --subject --from --to --cc --bcc --anyEmail --after --before --searchQueryNative --sortOrder --cursor --limit
20598  email:reply-message <messageId> --idempotency-key --accountId --to --cc --bcc --replyTo --fromName --from --appendSignature --signatureId --subject --text --html --attachments --headers --metadata --scheduledFor --holdAsDraft --trackOpens --trackLinks --trackReplies --mode --body
20662  email:send-draft <draftId> --if-match --idempotency-key --accountId --sendAt --body
20690  email:send-message --idempotency-key --accountId --to --cc --bcc --replyTo --fromName --from --appendSignature --signatureId --subject --text --html --attachments --headers --metadata --scheduledFor --holdAsDraft --trackOpens --trackLinks --trackReplies --body
20750  email:trash-message <messageId> --accountId
20770  email:update-draft <draftId> --if-match --accountId --to --cc --bcc --replyTo --subject --text --html --attachments --signatureId --body
20812  email:update-message <messageId> --accountId --unread --starred --folder --addLabels --removeLabels --body
20843  email:update-signature <signatureId> --name --html --text --defaultFor --body
20870  email:update-thread <threadId> --accountId --unread --starred --folder --addLabels --removeLabels --body
20901  feedback:submit --type --summary --details --endpoint --requestId --expected --actual --agent --body
20934  files:create-folder --accountId --name --parentId --body
20957  files:create-picker-session --accountId --redirectUrl --fileIds --mimeTypes --multiselect --body
20984  files:download <fileId> --accountId
21004  files:get <fileId> --accountId
21024  files:get-share-link <fileId> --accountId
21044  files:list --accountId --folderId --q --cursor --limit
21070  files:trash <fileId> --accountId
21090  files:update <fileId> --accountId --name --parentId --body
21115  files:upload --accountId --name --contentType --parentId --url --convertTo --body
21144  gmbattributes:get-gmb-attribute-metadata <accountId> --locationId --categoryName --regionCode --languageCode --pageSize --pageToken
21174  gmbattributes:get-google-business-attributes <accountId> --locationId
21194  gmbattributes:update-google-business-attributes <accountId> --locationId --attributes --attributeMask --body
21220  gmbfoodmenus:get-google-business-food-menus <accountId> --locationId
21240  gmbfoodmenus:update-google-business-food-menus <accountId> --locationId --menus --updateMask --body
21266  gmblocationdetails:get-google-business-location-details <accountId> --locationId --readMask
21288  gmblocationdetails:update-google-business-location-details <accountId> --locationId --updateMask --regularHours --specialHours --profile --websiteUri --phoneNumbers --categories --serviceItems --title --storeCode --labels --storefrontAddress --serviceArea --openInfo --moreHours --latlng --adWordsLocationExtensions --body
21344  gmbmedia:create-google-business-media <accountId> --locationId --sourceUrl --mediaFormat --description --category --body
21374  gmbmedia:delete-google-business-media <accountId> --locationId --mediaId
21396  gmbmedia:list-google-business-media <accountId> --locationId --pageSize --pageToken
21420  gmbplaceactions:create-google-business-place-action <accountId> --locationId --uri --placeActionType --body
21446  gmbplaceactions:delete-google-business-place-action <accountId> --locationId --name
21468  gmbplaceactions:list-google-business-place-actions <accountId> --locationId --pageSize --pageToken
21492  gmbplaceactions:update-google-business-place-action <accountId> --locationId --name --uri --placeActionType --body
21520  gmbservices:get-google-business-services <accountId> --locationId
21540  gmbservices:update-google-business-services <accountId> --locationId --serviceItems --body
21564  gmbverifications:complete-google-business-verification <accountId> <verificationId> --locationId --pin --body
21589  gmbverifications:fetch-google-business-verification-options <accountId> --locationId --languageCode --context --body
21615  gmbverifications:get-google-business-verifications <accountId> --locationId
21635  gmbverifications:start-google-business-verification <accountId> --locationId --method --languageCode --phoneNumber --emailAddress --mailerContact --context --body
21669  imessage:add-group-participant <conversationId> --accountId --contact --body
21692  imessage:add-sandbox-contact --handle --body
21711  imessage:cancel-sender <senderId>
21728  imessage:create-group --accountId --contacts --text --name --channel --body
21755  imessage:create-opt-in-link <senderId> --body --parameters --optInCode --raw-body
21780  imessage:get-group <conversationId> --accountId
21800  imessage:get-sender <senderId>
21817  imessage:list-audience --accountId --status --search --limit --skip
21843  imessage:list-available-numbers --region
21861  imessage:list-sandbox-contacts
21876  imessage:list-sender-orders --includeCanceled
21894  imessage:list-senders
21909  imessage:order-sender --profileId --kind --region --availableNumberId --zipCode --emailName --emailDomain --displayName --purchaseIntentId --contact --body
21946  imessage:register-sender --profileId --sender --displayName --provider --body
21971  imessage:remove-group-participant <conversationId> --accountId --contact
21993  imessage:remove-sandbox-contact <contactId>
22010  imessage:reserve-available-number <numberId>
22027  imessage:set-subscription --accountId --conversationId --subscribed --body
22050  imessage:update-group <conversationId> --accountId --name --photoUrl --body
22075  imessage:update-sender <senderId> --displayName --contact --body
22098  inboxanalytics:get-inbox-conversation-analytics <conversationId> --fromDate --toDate
22120  inboxanalytics:get-inbox-heatmap --fromDate --toDate --profileId --platform --accountId --source --action
22150  inboxanalytics:get-inbox-response-time --fromDate --toDate --profileId --platform --accountId
22176  inboxanalytics:get-inbox-source-breakdown --fromDate --toDate --profileId --platform --accountId
22202  inboxanalytics:get-inbox-top-accounts --fromDate --toDate --profileId --platform --source --limit
22230  inboxanalytics:get-inbox-volume --fromDate --toDate --profileId --platform --accountId --source
22258  inboxanalytics:list-inbox-conversation-analytics --fromDate --toDate --profileId --platform --accountId --source --limit --page --sortBy --order
22294  instagram:get-audio <accountId> <audioId>
22312  instagram:get-business-discovery <accountId> --username --limit
22334  instagram:get-mentioned-comment <accountId> <commentId>
22352  instagram:get-mentioned-media <accountId> <mediaId>
22370  instagram:get-publishing-limit <accountId>
22387  instagram:get-story-insights <accountId> <storyId>
22405  instagram:list-live-media <accountId>
22422  instagram:list-media-collaborators <accountId> <mediaId>
22440  instagram:list-stories <accountId> --includeExpired --limit
22462  instagram:list-tagged-media <accountId> --limit --cursor
22484  instagram:search-audio <accountId> --audioType --q
22506  invites:create-token --scope --profileIds --role --disabledResourceGroups --readOnly --body
22533  leadgen:archive-lead-form <formId> --accountId
22553  leadgen:count-leads --accountId --campaignId
22573  leadgen:create-lead --profileId --email --phone --fields --formId --formName --leadId --submittedAt --sourceUrl --visitorId --clickIds --utm --body
22614  leadgen:create-lead-form --accountId --name --questions --privacyPolicyUrl --privacyPolicyLinkText --followUpActionUrl --locale --thankYouTitle --thankYouBody --thankYouButtonText --thankYouButtonType --thankYouWebsiteUrl --isOptimizedForQuality --platformSpecificData --body
22659  leadgen:create-test-lead <formId> --accountId --fieldData --body
22682  leadgen:delete-test-lead <formId> --accountId --leadId
22704  leadgen:get-lead-form <formId> --accountId --fields
22726  leadgen:list-form-leads <formId> --accountId --limit --cursor --since
22752  leadgen:list-lead-forms --accountId --adAccountId --limit --cursor
22776  leadgen:list-leads --formId --accountId --accountIds --status --campaignId --platform --q --adAccountId --limit --since --cursor
22814  leadgen:update-lead <id> --status --value --currency --accountId --body
22841  ledger:get-balances --scopeType --scopeId --currency
22863  ledger:list-entries --scopeType --scopeId --kind --referenceType --referenceId --limit --skip
22893  media:prepare --url --target --body
22914  mentions:list-inbox --accountId --profileId --sortOrder --limit --cursor
22940  mentions:reply-to --accountId --mediaId --commentId --message --body
22965  messages:accept-conversation-request <conversationId> --accountId --message --body
22988  messages:add-conversation-label <conversationId> --accountId --labelId --body
23011  messages:create-inbox-label --accountId --name --body
23032  messages:delete-inbox-conversation <conversationId> --accountId
23052  messages:delete-inbox-label <labelId> --accountId
23072  messages:get-attachment <conversationId> <messageId> <index> --accountId --format
23096  messages:list-conversation-labels <conversationId> --accountId
23116  messages:list-inbox-labels --accountId
23134  messages:remove-conversation-label <conversationId> <labelId> --accountId
23155  messages:search-inbox-conversations --query --direction --profileId --platform --accountId --limit --cursor
23185  messages:set-conversation-thread-control <conversationId> --accountId --action --target --targetAppId --metadata --body
23214  messages:upload-media-direct
23229  messagingads:create-call-ad --idempotency-key --retryOnServerError --creativeFeatures --tracking --accountId --adAccountId --name --campaignName --adSetName --platformPostId --existingPostId --objectStoryId --pageId --whatsappPhoneNumber --headline --body --description --imageUrl --video --welcomeMessage --carouselCards --optimizeCardOrder --creatives --adSetId --existingCampaignId --budgetLevel --budgetAmount --budgetType --currency --startDate --endDate --countries --cities --regions --zips --metros --countryGroups --customLocations --ageMin --ageMax --interests --audienceId --placements --gender --languages --places --neighborhoods --excludedLocations --behaviors --workPositions --workEmployers --workIndustries --incomeTier --userOs --userDevice --audienceInclude --audienceExclude --savedTargetingId --targeting --rawTargeting --specialAdCategories --specialAdCategoryCountry --advantageAudience --objective --status --campaignStatus --adSetStatus --adStatus --bidStrategy --bidAmount --roasAverageFloor --dsaBeneficiary --dsaPayor --regionalRegulatedCategories --regionalRegulationIdentities --phoneNumber --linkUrl --raw-body
23401  messagingads:create-ctwa-ad --idempotency-key --retryOnServerError --creativeFeatures --tracking --accountId --adAccountId --name --campaignName --adSetName --platformPostId --existingPostId --objectStoryId --pageId --whatsappPhoneNumber --headline --body --description --imageUrl --video --welcomeMessage --carouselCards --optimizeCardOrder --creatives --adSetId --existingCampaignId --budgetLevel --budgetAmount --budgetType --currency --startDate --endDate --countries --cities --regions --zips --metros --countryGroups --customLocations --ageMin --ageMax --interests --audienceId --placements --gender --languages --places --neighborhoods --excludedLocations --behaviors --workPositions --workEmployers --workIndustries --incomeTier --userOs --userDevice --audienceInclude --audienceExclude --savedTargetingId --targeting --rawTargeting --specialAdCategories --specialAdCategoryCountry --advantageAudience --objective --status --campaignStatus --adSetStatus --adStatus --bidStrategy --bidAmount --roasAverageFloor --dsaBeneficiary --dsaPayor --regionalRegulatedCategories --regionalRegulationIdentities --raw-body
23569  messagingads:create-messaging-ad --idempotency-key --retryOnServerError --creativeFeatures --tracking --accountId --adAccountId --name --campaignName --adSetName --platformPostId --existingPostId --objectStoryId --pageId --whatsappPhoneNumber --headline --body --description --imageUrl --video --welcomeMessage --carouselCards --optimizeCardOrder --creatives --adSetId --existingCampaignId --budgetLevel --budgetAmount --budgetType --currency --startDate --endDate --countries --cities --regions --zips --metros --countryGroups --customLocations --ageMin --ageMax --interests --audienceId --placements --gender --languages --places --neighborhoods --excludedLocations --behaviors --workPositions --workEmployers --workIndustries --incomeTier --userOs --userDevice --audienceInclude --audienceExclude --savedTargetingId --targeting --rawTargeting --specialAdCategories --specialAdCategoryCountry --advantageAudience --objective --status --campaignStatus --adSetStatus --adStatus --bidStrategy --bidAmount --roasAverageFloor --dsaBeneficiary --dsaPayor --regionalRegulatedCategories --regionalRegulationIdentities --destination --destinations --placementAssets --workflowId --validateOnly --raw-body
23747  metrics:get-account --accountId --profileId --metrics --groupBy --fromDate --toDate --platform --granularity --attribution --limit --cursor
23785  metrics:get-ad --adId --granularity --fromDate --toDate --breakdowns --attributionWindows
23813  metrics:get-ad-account --fromDate --toDate --adAccountId
23835  metrics:get-campaign --limit --cursor --fromDate --toDate --campaignId
23861  metrics:get-catalog --entity --platform
23881  metrics:get-inbox --conversationId --accountId --profileId --metrics --groupBy --fromDate --toDate --platform --source --granularity --sort --include --limit --cursor
23925  metrics:get-insight --accountId --metrics --platformPostId --granularity --groupBy --breakdown --timeframe --cursor --limit --include --fromDate --toDate
23965  metrics:get-post --postId --platformPostId --accountId --profileId --metrics --groupBy --fromDate --toDate --platform --granularity --origin --sort --include --changedSince --limit --cursor
24013  metrics:query-google-ads --accountId --adAccountId --query --cursor --body
24038  metrics:query-google-analytics --reportType --accountId --dimensions --metrics --dimensionFilter --metricFilter --orderBys --limit --dateRanges --keepEmptyRows --currencyCode --cursor --minuteRanges --body
24081  metrics:query-meta-ads --accountId --adAccountId --level --fields --breakdowns --actionBreakdowns --actionAttributionWindows --actionReportTime --useUnifiedAttributionSetting --filtering --datePreset --fromDate --toDate --timeIncrement --limit --cursor --body
24130  metrics:query-tik-tok-ads --accountId --adAccountId --reportType --dataLevel --dimensions --metrics --filtering --fromDate --toDate --pageSize --cursor --body
24169  phonenumbers:cancel-phone-number-port-in <id>
24186  phonenumbers:check-phone-number-availability --country --numberType --sms
24208  phonenumbers:check-phone-number-portability --phoneNumbers --claimLinks --body
24229  phonenumbers:create-phone-number-kyc-link --profileId --country --areaCode --purchaseIntentId --language --branding --redirect_url --body
24260  phonenumbers:create-phone-number-port-in --phoneNumbers --endUser --loaDocumentId --invoiceDocumentId --focDatetimeRequested --customerReference --portType --requirements --body
24293  phonenumbers:create-phone-number-stock-watch --country --numberType --areaCode --body
24316  phonenumbers:delete-phone-number-stock-watch <id>
24333  phonenumbers:get-phone-number <id>
24350  phonenumbers:get-phone-number-claim <claimId>
24367  phonenumbers:get-phone-number-kyc-form --country --numberType --profileId
24389  phonenumbers:get-phone-number-port-claim <claimId>
24406  phonenumbers:get-phone-number-port-in-order-requirements <id>
24423  phonenumbers:get-phone-number-port-in-requirements --country --numberType
24443  phonenumbers:get-phone-number-remediation <id>
24460  phonenumbers:list-phone-number-countries
24475  phonenumbers:list-phone-number-port-ins
24490  phonenumbers:list-phone-number-stock-watches
24505  phonenumbers:list-phone-numbers --status --profileId
24525  phonenumbers:purchase-phone-number --profileId --country --numberType --areaCode --claimId --phoneNumber --connectWhatsapp --wantsSms --wantsWhatsapp --purchaseIntentId --allowMultiple --body
24564  phonenumbers:release-phone-number <id>
24581  phonenumbers:remediate-phone-number <id> --values --documents --address --body
24606  phonenumbers:reply-to-phone-number-reviewer <id> --text --attachments --body
24629  phonenumbers:request-phone-number-whats-app-code <id> --method --body
24650  phonenumbers:respond-to-phone-number-reviewer <id> --message --documents --address --entityType --attachments --body
24679  phonenumbers:review-phone-number-kyc-packet --country --numberType --values --address --docs --body
24706  phonenumbers:search-available-phone-numbers --country --numberType --areaCode --type --prefix --locality --contains --sms --limit --masked
24742  phonenumbers:submit-phone-number-kyc --profileId --country --submissionId --quantity --reuse --reuseOptionId --reuseFrom --areaCode --purchaseIntentId --phoneNumber --preOrder --endUserFirstName --endUserLastName --values --documents --address --body
24791  phonenumbers:upload-phone-number-kyc-document --x-filename
24809  phonenumbers:upload-phone-number-port-in-document
24824  phonenumbers:validate-phone-number-kyc-address --country --street_address --extended_address --locality --administrative_area --postal_code --body
24853  phonenumbers:view-phone-number-kyc-document <documentId>
24870  posts:pin <postId> --platform --accountId --body
24893  posts:review <postId> --decision --body
24914  posts:unpin <postId> --platform --accountId --body
24937  productcatalogs:batch-ad-catalog-products <catalogId> --accountId --catalogAccountId --requests --body
24962  productcatalogs:create-ad-catalog --accountId --catalogAccountId --adAccountId --businessId --name --vertical --body
24991  productcatalogs:create-ad-catalog-feed <catalogId> --accountId --catalogAccountId --name --schedule --body
25018  productcatalogs:create-ad-catalog-feed-upload <catalogId> <feedId> --accountId --catalogAccountId --url --body
25044  productcatalogs:create-ad-catalog-product <catalogId> --accountId --catalogAccountId --product --body
25069  productcatalogs:create-ad-catalog-product-set <catalogId> --accountId --catalogAccountId --name --filter --body
25096  productcatalogs:delete-ad-catalog <catalogId> --accountId --catalogAccountId
25118  productcatalogs:delete-ad-catalog-product <catalogId> <productId> --accountId --catalogAccountId
25141  productcatalogs:delete-ad-catalog-product-set <catalogId> <productSetId> --accountId --catalogAccountId
25164  productcatalogs:get-ad-catalog <catalogId> --accountId --catalogAccountId
25186  productcatalogs:get-ad-catalog-batch <catalogId> <handle> --accountId --catalogAccountId
25209  productcatalogs:get-ad-catalog-product <catalogId> <productId> --accountId --catalogAccountId
25232  productcatalogs:list-ad-catalog-feed-uploads <catalogId> <feedId> --accountId --catalogAccountId
25255  productcatalogs:list-ad-catalog-feeds <catalogId> --accountId --catalogAccountId
25277  productcatalogs:list-ad-catalog-product-sets <catalogId> --accountId --catalogAccountId
25299  productcatalogs:list-ad-catalog-products <catalogId> --accountId --catalogAccountId --limit --after --retailerId
25327  productcatalogs:list-ad-catalogs --accountId --catalogAccountId --adAccountId --businessId
25351  productcatalogs:update-ad-catalog-product <catalogId> <productId> --accountId --catalogAccountId --product --body
25377  productcatalogs:update-ad-catalog-product-set <catalogId> <productSetId> --accountId --catalogAccountId --name --filter --body
25405  products:get <accountId> <productId>
25423  products:list <accountId> --limit --cursor --status --query
25449  products:update <accountId> <productId> --title --descriptionHtml --handle --vendor --productType --tags --status --seo --variants --body
25487  profiles:get-limits <profileId>
25504  queue:create-slot --profileId --name --timezone --slots --active --body
25531  queue:delete-slot --profileId --queueId
25551  queue:get-next-slot --profileId --queueId
25571  queue:list-slots --profileId --queueId --all
25593  queue:preview --profileId --queueId --count
25615  queue:update-slot --profileId --queueId --name --timezone --slots --active --setAsDefault --reshuffleExisting --body
25648  rcs:add-test-device <agentId> --phoneNumber --body
25669  rcs:create-agent --idempotency-key --profileId --brandId --brand --displayName --useCase --profile --smsFallbackFrom --body
25703  rcs:deactivate-agent <agentId>
25720  rcs:get-agent <agentId>
25737  rcs:get-capabilities --agentId --numbers
25757  rcs:list-agents --includeClosed
25775  rcs:list-brands
25790  rcs:list-test-devices <agentId>
25807  rcs:remove-test-device <agentId> <testDeviceId>
25825  rcs:request-agent-launch <agentId> --companyOverview --agentOverview --interactions --messageExamples --consent --testVideoUrl --additionalInformation --body
25858  rcs:send-message --idempotency-key --agentId --to --text --content --fallbackText --ttlSeconds --body
25890  rcs:update-agent <agentId> --displayName --useCase --profile --brand --smsFallbackFrom --body
25919  rcs:upload-asset
25934  reachandfrequency:cancel-rf-reservation <predictionId> --accountId --adAccountId
25956  reachandfrequency:create-rf-prediction --accountId --adAccountId --budgetAmount --reach --startDate --endDate --frequencyCap --targeting --placements --body
25991  reachandfrequency:get-rf-prediction <predictionId> --accountId --adAccountId
26013  reachandfrequency:reserve-rf-prediction <predictionId> --accountId --adAccountId --body
26036  reddit:get-feed --accountId --subreddit --sort --limit --after --t
26064  reddit:get-post-comments <postId> --accountId --sort --limit --commentId
26090  reddit:search --accountId --subreddit --q --restrict_sr --sort --limit --after
26120  slack:list-members <accountId> --query --limit
26142  sms:appeal-registration <id> --appealReason --messageFlow --sample1 --sample2 --body
26169  sms:create-opt-out --accountId --phone --body
26190  sms:create-sender-id --senderId --body
26209  sms:deactivate-registration <id>
26226  sms:delete-opt-out --accountId --phone --body
26247  sms:delete-sender-id <id>
26264  sms:disable-on-number <id>
26281  sms:enable-on-number <id>
26298  sms:get-registration <id>
26315  sms:list-opt-outs --format --limit
26335  sms:list-registrations --includeDeactivated
26353  sms:list-sender-ids
26368  sms:lookup-number --number
26386  sms:preflight-registration --registrationType --phoneNumbers --brand --campaign --messagingBrandName --body
26413  sms:request-sender-id-limit-increase --requestedCap --reason --body
26434  sms:resend-registration-otp <id>
26451  sms:respond-to-registration-review <id> --note --files --requestId --answers --body
26478  sms:reuse-registration-for-number <id>
26495  sms:send --idempotency-key --from --to --text --mediaUrls --sendAt --body
26525  sms:share-registration --numberId --body
26544  sms:start-registration --registrationType --phoneNumbers --brand --campaign --messagingBrandName --wizardValues --resubmitRequestId --tollFree --body
26577  sms:upload-opt-in-proof <id>
26594  sms:upload-opt-in-proof-file
26609  sms:verify-registration-otp <id> --otpPin --body
26630  supportassistant:ask-support-question --idempotency-key --message --threadId --context --maxCostUsd --body
26658  supportassistant:get-support-answer <runId>
26675  supportassistant:list-support-answers --threadId --limit --cursor
26697  trackinglinks:create-tracking-link --idempotency-key --siteId --name --destinations --campaign --body
26725  trackinglinks:delete-tracking-link <linkId>
26742  trackinglinks:get-tracking-link <linkId>
26759  trackinglinks:get-tracking-link-stats <linkId> --fromDate --toDate
26781  trackinglinks:list-tracking-links --profileId --siteId --limit --cursor
26805  trackinglinks:rotate-tracking-link-postback-token <linkId> --idempotency-key
26825  trackinglinks:update-tracking-link <linkId> --name --destinations --campaign --status --body
26852  trackingtags:assign-tracking-tag-user <accountId> <tagId> --userId --tasks --body
26876  trackingtags:create-tracking-tag-event <accountId> <tagId> --adAccountId --name --type --siteEvent --enabled --defaultValue --currency --clickWindowDays --viewWindowDays --urlContains --body
26916  trackingtags:delete-tracking-tag-event <accountId> <tagId> <eventId> --adAccountId
26938  trackingtags:get-ad-tracking-tags <adId>
26955  trackingtags:get-tracking-tag-diagnostics <accountId> <tagId>
26973  trackingtags:get-tracking-tag-store-install <accountId> <tagId> --storeAccountId --adAccountId
26996  trackingtags:install-tracking-tag-on-store <accountId> <tagId> --storeAccountId --adAccountId --sidebarId --verifyHomepage --body
27024  trackingtags:list-tracking-tag-events <accountId> <tagId> --adAccountId
27045  trackingtags:list-tracking-tag-partners <accountId> <tagId>
27063  trackingtags:list-tracking-tag-users <accountId> <tagId>
27081  trackingtags:remove-tracking-tag-from-store <accountId> <tagId> --storeAccountId --adAccountId
27104  trackingtags:remove-tracking-tag-user <accountId> <tagId> <userId>
27123  trackingtags:update-ad-tracking-tags <adId> --urlTags --creative --trackingUrlTemplate --finalUrlSuffix --dynamicValueParameters --customValueParameters --body
27154  trackingtags:update-tracking-tag-event <accountId> <tagId> <eventId> --adAccountId --name --type --siteEvent --enabled --defaultValue --currency --clickWindowDays --viewWindowDays --urlContains --body
27195  treasury:cancel-payout-batch <batchId>
27212  treasury:cancel-topup <topupId>
27229  treasury:confirm-payout-batch <batchId>
27246  treasury:confirm-topup <topupId>
27263  treasury:create-payee-onboarding-link <payeeId>
27280  treasury:create-topup --idempotency-key --amountCents --method --paymentMethodId --body
27306  treasury:create-transfer --idempotency-key --payeeId --amountCents --reference --body
27332  treasury:get-auto-recharge
27347  treasury:get-balance
27362  treasury:get-payout-batch <batchId>
27379  treasury:get-topup-invoice <topupId>
27396  treasury:get-topup-receipt <topupId> --download
27416  treasury:get-topup-statement <topupId>
27433  treasury:get-transfer <transferId>
27450  treasury:list-payees
27465  treasury:list-topups --limit --skip
27485  treasury:list-transfers --limit --skip
27505  treasury:preview-topup --amountCents --body
27524  treasury:update-auto-recharge --enabled --belowCents --toCents --monthlyLimitCents --alertBelowCents --consentWording --body
27553  twitterengagement:bookmark-post --accountId --tweetId --body
27574  twitterengagement:follow-user --accountId --targetUserId --body
27595  twitterengagement:get-tweet --accountId --tweetId --id
27617  twitterengagement:remove-bookmark --accountId --tweetId
27637  twitterengagement:retweet-post --accountId --tweetId --body
27658  twitterengagement:search-tweets --accountId --query --limit --sinceId --untilId --startTime --endTime --cursor --sortOrder
27692  twitterengagement:undo-retweet --accountId --tweetId
27712  twitterengagement:unfollow-user --accountId --targetUserId
27732  usage:get --reconcile --range --from --to --granularity --groupBy --profileId --externalId --accountId
27766  usage:get-billing
27781  usage:get-calls --since --until --channel --number --groupBy --profileId --externalId
27811  usage:get-sms --since --until --number --groupBy --profileId --externalId
27839  users:get <userId>
27856  users:get-current
27871  users:remove <userId>
27888  verify:check-verification <verificationId> --code --body
27909  verify:create-verification --channel --to --from --brandName --codeLength --ttlMinutes --body
27938  verify:get-verification <verificationId>
27955  voice:attach-number-to-sip-trunk <id> --trunkId --body
27976  voice:create-call --idempotency-key --to --fromNumber --forwardTo --greeting --recordOverride --transcribeOverride --transcriptionLanguage --amd --voicemailDropMessage --ringTimeoutSeconds --body
28016  voice:create-sip-trunk --label --sipHost --sipPort --transport --body
28041  voice:create-web-inbound-session
28056  voice:create-web-session
28071  voice:delete-sip-trunk <id>
28088  voice:detach-number-from-sip-trunk <id>
28105  voice:dial-web-call --to --credentialId --fromNumber --recordOverride --ringTimeoutSeconds --body
28132  voice:disable-on-number <id>
28149  voice:enable-on-number <id> --forwardTo --ringInBrowser --recordingEnabled --transcriptionEnabled --transcriptionLanguage --voicemailEnabled --voicemailGreeting --businessHoursEnabled --businessHoursTimezone --businessHours --blockedCallers --forwardCallerId --ivrEnabled --ivrPrompt --ivrOptions --body
28198  voice:end-call <id>
28215  voice:get-call <id>
28232  voice:get-call-estimate --to --from --fromNumberId --trunkId --via --forwardTo --minutes --recording --transcription
28266  voice:get-call-recording <id> --as
28286  voice:get-sip-trunk <id>
28303  voice:list-calls --status --direction --number --before --limit --profileId --externalId
28333  voice:list-sip-trunks
28348  voice:rotate-sip-trunk-credentials <id>
28365  voice:transfer-call <id> --to --body
28386  webhooks:create-settings --name --url --secret --events --isActive --customHeaders --disabledResourceGroups --profileIds --accountIds --body
28421  webhooks:delete-settings --webhookId --id
28441  webhooks:get-logs --limit --skip --status --event --webhookId --eventId
28469  webhooks:get-settings
28484  webhooks:redeliver-event --webhookId --eventId --body
28505  webhooks:test --webhookId --event --body
28526  webhooks:update-settings --webhookId --_id --name --url --secret --events --isActive --customHeaders --disabledResourceGroups --profileIds --accountIds --body
28565  whatsapp:add-whats-app-group-participants <groupId> --accountId --phoneNumbers --body
28589  whatsapp:approve-whats-app-group-join-requests <groupId> --accountId --phoneNumbers --body
28613  whatsapp:block-whats-app-users --accountId --users --body
28634  whatsapp:create-whats-app-dataset --accountId --body
28653  whatsapp:create-whats-app-group-chat --accountId --subject --description --joinApprovalMode --body
28678  whatsapp:create-whats-app-group-invite-link <groupId> --accountId
28698  whatsapp:create-whats-app-template --accountId --name --category --language --parameter_format --components --library_template_name --library_template_body_inputs --library_template_button_inputs --message_send_ttl_seconds --body
28735  whatsapp:delete-business-username --accountId --body
28754  whatsapp:delete-whats-app-conversational-automation --accountId
28772  whatsapp:delete-whats-app-group-chat <groupId> --accountId
28792  whatsapp:delete-whats-app-template <templateName> --accountId --language
28814  whatsapp:delete-whats-app-template-by-id <templateId> --accountId
28834  whatsapp:get-business-username --accountId
28852  whatsapp:get-business-username-suggestions --accountId
28870  whatsapp:get-whats-app-block-status --accountId --user
28890  whatsapp:get-whats-app-blocked-users --accountId --limit --after
28912  whatsapp:get-whats-app-business-profile --accountId
28930  whatsapp:get-whats-app-commerce-settings --accountId --catalogAccountId
28950  whatsapp:get-whats-app-conversational-automation --accountId
28968  whatsapp:get-whats-app-dataset --accountId
28986  whatsapp:get-whats-app-display-name --accountId
29004  whatsapp:get-whats-app-group-chat <groupId> --accountId
29024  whatsapp:get-whats-app-media <mediaId> --accountId
29044  whatsapp:get-whats-app-template <templateName> --accountId --language
29066  whatsapp:get-whats-app-template-by-id <templateId> --accountId
29086  whatsapp:get-whats-app-templates --accountId --name --language --status
29110  whatsapp:link-whats-app-catalog --accountId --catalogAccountId --catalogId --body
29133  whatsapp:list-whats-app-account-events --accountId --limit
29153  whatsapp:list-whats-app-catalogs --accountId --catalogAccountId
29173  whatsapp:list-whats-app-conversions --accountId --limit
29193  whatsapp:list-whats-app-group-chats --accountId --limit --after
29215  whatsapp:list-whats-app-group-join-requests <groupId> --accountId
29235  whatsapp:register-whats-app-number <accountId> --pin --body
29256  whatsapp:reject-whats-app-group-join-requests <groupId> --accountId --phoneNumbers --body
29280  whatsapp:remove-whats-app-group-participants <groupId> --accountId --phoneNumbers --body
29304  whatsapp:request-whats-app-verification-code <accountId> --method --language --body
29327  whatsapp:send-whats-app-conversion --accountId --eventName --eventTime --eventId --conversationId --phoneE164 --value --currency --contentIds --email --externalId --testCode --body
29368  whatsapp:set-business-username --accountId --username --transferAction --body
29391  whatsapp:set-whats-app-conversational-automation --accountId --enable_welcome_message --prompts --commands --body
29416  whatsapp:unblock-whats-app-users --accountId --users --body
29437  whatsapp:unlink-whats-app-catalog --accountId --catalogAccountId --catalogId
29459  whatsapp:update-whats-app-business-profile --accountId --about --address --description --email --websites --vertical --profilePictureHandle --body
29492  whatsapp:update-whats-app-commerce-settings --accountId --catalogAccountId --isCartEnabled --isCatalogVisible --body
29517  whatsapp:update-whats-app-display-name --accountId --displayName --body
29538  whatsapp:update-whats-app-group-chat <groupId> --accountId --subject --description --joinApprovalMode --body
29566  whatsapp:update-whats-app-template <templateName> --accountId --language --components --message_send_ttl_seconds --body
29593  whatsapp:update-whats-app-template-by-id <templateId> --accountId --components --message_send_ttl_seconds --body
29618  whatsapp:upload-whats-app-profile-photo --accountId --url --body
29639  whatsapp:verify-whats-app-number <accountId> --code --body
29660  whatsappcalling:disable-whats-app-calling <id> --accountId
29680  whatsappcalling:disable-whats-app-calling-legacy <id> --accountId
29700  whatsappcalling:enable-whats-app-calling <id> --accountId --forwardTo --sipAuthUsername --sipAuthPassword --recordingEnabled --callIconCountries --maxCallDurationSeconds --forwardCallerId --body
29735  whatsappcalling:enable-whats-app-calling-legacy <id> --accountId --forwardTo --sipAuthUsername --sipAuthPassword --recordingEnabled --callIconCountries --maxCallDurationSeconds --forwardCallerId --body
29770  whatsappcalling:get-whats-app-call <id> --accountId
29790  whatsappcalling:get-whats-app-call-estimate --accountId --to --minutes --recording
29814  whatsappcalling:get-whats-app-call-permissions --accountId --to
29834  whatsappcalling:get-whats-app-call-recording <id> --accountId --as
29856  whatsappcalling:get-whats-app-calling <id>
29873  whatsappcalling:get-whats-app-calling-config --accountId
29891  whatsappcalling:initiate-whats-app-call --idempotency-key --accountId --to --action --bodyText --forwardTo --recordOverride --biz_opaque_callback_data --body
29925  whatsappcalling:list-whats-app-calls --accountId --status --direction --since --until --before --limit
29955  whatsappcalling:start-whats-app-caller-id-verification <id> --method --body
29976  whatsappcalling:update-whats-app-calling <id> --accountId --forwardTo --sipAuthUsername --sipAuthPassword --recordingEnabled --callIconCountries --maxCallDurationSeconds --forwardCallerId --body
30011  whatsappcalling:update-whats-app-calling-legacy <id> --accountId --forwardTo --sipAuthUsername --sipAuthPassword --recordingEnabled --callIconCountries --maxCallDurationSeconds --forwardCallerId --body
30046  whatsappcalling:verify-whats-app-caller-id <id> --code --body
30067  whatsappflows:create-whats-app-flow --accountId --name --categories --cloneFlowId --asVersion --endpointUri --body
30096  whatsappflows:delete-whats-app-flow <flowId> --accountId
30116  whatsappflows:deprecate-whats-app-flow <flowId> --accountId --body
30137  whatsappflows:get-whats-app-flow <flowId> --accountId --fields
30159  whatsappflows:get-whats-app-flow-json <flowId> --accountId
30179  whatsappflows:get-whats-app-flow-preview <flowId> --accountId --invalidate
30201  whatsappflows:get-whats-app-flows-encryption-key --accountId
30219  whatsappflows:list-whats-app-flow-responses --accountId --flowId --limit
30241  whatsappflows:list-whats-app-flow-versions <flowId> --accountId
30261  whatsappflows:list-whats-app-flows --accountId
30279  whatsappflows:publish-whats-app-flow <flowId> --accountId --body
30300  whatsappflows:send-whats-app-flow-message --accountId --to --flow_id --flow_cta --flow_action --flow_token --flow_action_payload --body --header --footer --draft --raw-body
30339  whatsappflows:set-whats-app-flows-encryption-key --accountId --businessPublicKey --body
30360  whatsappflows:update-whats-app-flow <flowId> --accountId --name --categories --endpointUri --body
30387  whatsappflows:upload-whats-app-flow-json <flowId> --accountId --flow_json --body
30410  whatsappphonenumbers:check-whats-app-number-availability --country --numberType --sms
30432  whatsappphonenumbers:create-whats-app-number-kyc-link --profileId --country --areaCode --purchaseIntentId --language --branding --redirect_url --body
30463  whatsappphonenumbers:get-whats-app-number-info --accountId
30481  whatsappphonenumbers:get-whats-app-number-kyc-form --country --profileId
30501  whatsappphonenumbers:get-whats-app-number-remediation <id>
30518  whatsappphonenumbers:get-whats-app-phone-number <phoneNumberId>
30535  whatsappphonenumbers:get-whats-app-phone-numbers --status --profileId
30555  whatsappphonenumbers:get-whats-app-pricing-analytics --accountId --start --end --granularity --dimensions --metricTypes --pricingTypes --pricingCategories --countryCodes
30589  whatsappphonenumbers:list-whats-app-number-countries
30604  whatsappphonenumbers:move-whats-app-number-to-profile <id> --profileId --body
30625  whatsappphonenumbers:purchase-whats-app-phone-number --profileId --country --phoneNumber --purchaseIntentId --allowMultiple --body
30652  whatsappphonenumbers:release-whats-app-phone-number <phoneNumberId>
30669  whatsappphonenumbers:remediate-whats-app-number <id> --values --documents --address --body
30694  whatsappphonenumbers:search-available-whats-app-numbers --country --numberType --areaCode --type --prefix --locality --contains --limit
30726  whatsappphonenumbers:submit-whats-app-number-kyc --profileId --country --submissionId --quantity --reuse --reuseOptionId --reuseFrom --areaCode --purchaseIntentId --phoneNumber --preOrder --endUserFirstName --endUserLastName --values --documents --address --body
30775  whatsappphonenumbers:upload-whats-app-number-kyc-document --x-filename
30793  whatsappphonenumbers:validate-whats-app-number-kyc-address --country --street_address --extended_address --locality --administrative_area --postal_code --body
30822  whatsappsandbox:create-whats-app-sandbox-session --phone --body
30841  whatsappsandbox:delete-whats-app-sandbox-session <sessionId>
30858  whatsappsandbox:list-whats-app-sandbox-sessions
30873  whatsapptemplates:get-whats-app-library-template --accountId --name --language
30895  workflows:activate <workflowId>
30912  workflows:create --profileId --accountId --platform --name --description --nodes --edges --entryNodeId --body
30945  workflows:delete <workflowId>
30962  workflows:duplicate <workflowId>
30979  workflows:get <workflowId>
30996  workflows:get-version <workflowId> <version>
31014  workflows:list --profileId --status --limit --skip
31038  workflows:list-execution-events <workflowId> <executionId>
31056  workflows:list-executions <workflowId> --status --limit --skip --cursor
31082  workflows:list-versions <workflowId>
31099  workflows:pause <workflowId>
31116  workflows:restore-version <workflowId> <version>
31134  workflows:take-over <workflowId>
31151  workflows:trigger <workflowId> --to --conversationId --text --body
31176  workflows:trigger-api-call <workflowId> --conversationId --contactId --to --variables --body
31203  workflows:update <workflowId> --name --description --nodes --edges --entryNodeId --accountId --body
31234  workspaces:create --name --apiKey --body
31255  workspaces:create-api-key <workspaceId> --name --permission --expiresIn --disabledResourceGroups --body
31282  workspaces:delete <workspaceId> --moveBalanceTo --forfeitBalance
31304  workspaces:get <workspaceId>
31321  workspaces:list --limit --skip
31341  workspaces:update <workspaceId> --name --body
```

### inbox.ts

```text
21  inbox:conversations --profileId --accountId --platform --status --sortOrder --limit --cursor
52  inbox:conversation <id> --accountId
72  inbox:messages <conversationId> --accountId --cursor --limit --sortOrder
100  inbox:send <conversationId> --accountId --message --attachment-url --attachment-type --mediaUrl --buttons --quick-replies --template --interactive --reply-markup --messaging-type --message-tag --reply-to
152  inbox:comments --profileId --accountId --platform --since --minComments --sortBy --sortOrder --limit --cursor
187  inbox:post-comments <postId> --accountId --cursor --limit --commentId --subreddit
217  inbox:reply <postId> --accountId --message --commentId --parentCid --rootUri --rootCid
251  inbox:reviews --profileId --accountId --platform --hasReply --minRating --maxRating --sortBy --sortOrder --limit --cursor
288  inbox:review-reply <reviewId> --accountId --message
309  inbox:review-reply-delete <reviewId> --accountId
326  inbox:create-conversation --accountId --participantId --participantUsername --message --skipDmCheck
351  inbox:update-conversation <conversationId> --accountId --status
369  inbox:edit-message <conversationId> <messageId> --accountId --text --reply-markup
392  inbox:delete-message <conversationId> <messageId> --accountId
410  inbox:typing <conversationId> --accountId
427  inbox:mark-read <conversationId> --accountId
444  inbox:react <conversationId> <messageId> --accountId --emoji
463  inbox:unreact <conversationId> <messageId> --accountId
481  inbox:delete-comment <postId> --accountId --commentId
499  inbox:hide-comment <postId> <commentId> --accountId
517  inbox:unhide-comment <postId> <commentId> --accountId
535  inbox:like-comment <postId> <commentId> --accountId
553  inbox:unlike-comment <postId> <commentId> --accountId
571  inbox:private-reply <postId> <commentId> --accountId --message --buttons --quick-replies
```

### logs.ts

```text
8  logs:list --type --status --platform --action --search --days --limit --skip
```

### media.ts

```text
11  media:upload <file>
```

### posts.ts

```text
65  posts:create --text --accounts --scheduledAt --draft --media --title --tags --hashtags --timezone --quoteTweetId --replyToTweetId --replySettings --threadItems --thread-file --paidPartnership --sensitiveMedia --aiGenerated --platform-data --media-json --queuedFromProfile --queueId --recycling --crosspostingEnabled --mentions --metadata
232  posts:list --profileId --status --platform --from --to --page --limit
264  posts:get <id>
278  posts:delete <id>
292  posts:retry <id>
306  posts:update <id> --content --title --scheduledAt --publishNow --draft --timezone --visibility --tags --hashtags --recycling --tiktokSettings --facebookSettings
347  posts:edit <id> --platform --content
365  posts:unpublish <id> --platform
382  posts:update-metadata <id> --platform --title --description --tags --categoryId --privacyStatus --thumbnailUrl --playlistId --videoId --accountId --madeForKids --containsSyntheticMedia
417  posts:bulk-upload --file --dryRun
```

### profiles.ts

```text
9  profiles:list
23  profiles:create --name --description --color
45  profiles:get <id>
59  profiles:update <id> --name --description --color --isDefault
88  profiles:delete <id>
```

### sequences.ts

```text
11  sequences:list --profileId --status --limit --skip
37  sequences:create --profileId --accountId --platform --name --description --stepsFile --exitOnReply --exitOnUnsubscribe
77  sequences:get <id>
91  sequences:update <id> --name --description --stepsFile --exitOnReply --exitOnUnsubscribe
128  sequences:delete <id>
142  sequences:activate <id>
156  sequences:pause <id>
170  sequences:enroll <id> --contactIds --channelIds
198  sequences:unenroll <id> <contactId>
217  sequences:enrollments <id> --status --limit --skip
```

### tracking-tags.ts

```text
13  trackingtags:list <accountId> --adAccountId
32  trackingtags:create <accountId> --adAccountId --name
53  trackingtags:get <accountId> <tagId>
70  trackingtags:update <accountId> <tagId> --name --enableAutomaticMatching --automaticMatchingFields --firstPartyCookieStatus --dataUseSetting
98  trackingtags:shared-accounts <accountId> <tagId>
115  trackingtags:add-shared <accountId> <tagId> --adAccountId
133  trackingtags:remove-shared <accountId> <tagId> --adAccountId
153  trackingtags:stats <accountId> <tagId> --aggregation --startTime --endTime
```

### usage.ts

```text
9  usage:stats --reconcile
25  usage:x-pricing
```

### validate.ts

```text
9  validate:post-length --text
23  validate:post --platforms --content --media --platform-data
82  validate:media --url
96  validate:subreddit --name --accountId
```

## Continue reading

[Repository index](README.md) · [Overview](00-overview.md) · [Collection](../../README.md)
