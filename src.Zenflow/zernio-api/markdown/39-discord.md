# Version 1 · Discord

The Discord group contains 24 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Discord operation"]
```


```mermaid
flowchart TD
    N0_0["getDiscordSettings"] --> N0_1["Success 200"]
    N1_0["Other responses for getDiscordSettings"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getDiscordSettings

```text
GET /v1/accounts/{accountId}/discord-settings
Security  bearerAuth
Get Discord account settings
Returns the current Discord account settings including webhook identity (display name and avatar), connected channel, and guild information.
Source  zernio-python/openapi.yaml:76136
path accountId  string
200  application/json {account?: {_id?: string, platform?: string, username?: string, displayName?: string, profilePicture?: string, channelId?: string, channelName?: string, channelType?: string, guildId?: string, webhookUsername?: ['string', 'null'], webhookAvatarUrl?: ['string', 'null']}}  Discord account settings
400    Not a Discord account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateDiscordSettings

```text
PATCH /v1/accounts/{accountId}/discord-settings
Security  bearerAuth
Update Discord settings
Update Discord account settings. Supports two operations (can be combined):
Source  zernio-python/openapi.yaml:76190
path accountId  string
body  application/json {webhookUsername?: string, webhookAvatarUrl?: string, channelId?: string}
200  application/json {message?: string, account?: {_id?: string, platform?: string, username?: string, displayName?: string, profilePicture?: string, channelId?: string, channelName?: string, channelType?: string, guildId?: string, webhookUsername?: ['string', 'null'], webhookAvatarUrl?: ['string', 'null']}}  Settings updated
400    Invalid request (no changes, invalid channel type, or bot cannot access channel)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Discord account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getDiscordChannels

```text
GET /v1/accounts/{accountId}/discord-channels
Security  bearerAuth
List Discord guild channels
Returns the text, announcement, and forum channels in the connected Discord guild. Use this to discover available channels when switching the connected channel via PATCH /v1/accounts/{accountId}/discord-settings.
Source  zernio-python/openapi.yaml:76265
path accountId  string
200  application/json {channels?: array of {id?: string, name?: string, type?: integer}}  Channel list
400    Not a Discord account or missing guild info
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendDiscordDirectMessage

```text
POST /v1/discord/dms
Security  bearerAuth
Send a Discord Direct Message
Send a 1:1 Direct Message from the bot to a Discord user (by snowflake ID). Supports the same payload shape as channel posts: content, embeds, media attachments, and TTS.
Source  zernio-python/openapi.yaml:76366
body  application/json {accountId: string, userId: string, content?: string maxLength=2000, embeds?: array of object maxItems=10, attachments?: array of {type: string enum=["image", "video", "gif", "document"], url: string format="uri", filename?: string, mimeType?: string, size?: integer} maxItems=10, tts?: boolean}
200  application/json {messageId?: string, channelId?: string, url?: string, timestamp?: string format="date-time", recipient?: {userId?: string, platform?: string}, account?: {id?: string, username?: string, displayName?: string}}  DM sent successfully.
400    Validation error (missing required fields, content > 2000 chars, malformed snowflake, or all of content/embeds/attachments missing).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found or not accessible to this user.
403    Discord refused the message (most commonly: bot doesn't share a guild with the recipient, OR the recipient has DMs disabled). Error body contains Discord's response.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## listDiscordGuildRoles

```text
GET /v1/discord/guilds/{guildId}/roles
Security  bearerAuth
List Discord guild roles
Returns all roles in a Discord guild. Useful for building role-mention
pickers, role-permission UIs, or finding the role ID before calling
the role-assign endpoint.
Source  zernio-python/openapi.yaml:76478
path guildId  string
query accountId  string
200  application/json {data?: array of {id?: string, name?: string, color?: integer, position?: integer, permissions?: string, managed?: boolean, mentionable?: boolean, hoist?: boolean}}  List of guild roles.
400    Invalid accountId or guildId format.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found, not accessible, or not bound to this guild.
403    Discord refused the request (bot lacks View Channels permission in the guild).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## createDiscordGuildRole

```text
POST /v1/discord/guilds/{guildId}/roles
Security  bearerAuth
Create a Discord guild role
Creates a new role in the guild.
Source  zernio-python/openapi.yaml:76526
path guildId  string
query accountId  string
body  application/json {name: string minLength=1 maxLength=100, color?: integer minimum=0 maximum=16777215, hoist?: boolean, mentionable?: boolean, permissions?: string}
201  application/json {data?: DiscordRole}  Role created.
400    Invalid accountId, guildId, or role body.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found, not accessible, or not bound to this guild.
403    Discord refused the action (bot lacks Manage Roles, or the new role would sit at or above the bot's highest role).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## editDiscordGuildRole

```text
PATCH /v1/discord/guilds/{guildId}/roles/{roleId}
Security  bearerAuth
Edit a Discord guild role
Updates a role's name, color, hoist, mentionable flag, or permission bitfield.
At least one field must be supplied. Omitted fields are left unchanged.
Source  zernio-python/openapi.yaml:76582
path guildId  string
path roleId  string
query accountId  string
body  application/json {name?: string minLength=1 maxLength=100, color?: integer minimum=0 maximum=16777215, hoist?: boolean, mentionable?: boolean, permissions?: string}
200  application/json {data?: DiscordRole}  Role updated.
400    Invalid ids, or no fields supplied to edit.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found, not accessible, or not bound to this guild.
403    Discord refused the action (bot lacks Manage Roles, or the target role sits at or above the bot's highest role).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## deleteDiscordGuildRole

```text
DELETE /v1/discord/guilds/{guildId}/roles/{roleId}
Security  bearerAuth
Delete a Discord guild role
Permanently deletes a role from the guild and removes it from every member.
This cannot be undone.
Source  zernio-python/openapi.yaml:76631
path guildId  string
path roleId  string
query accountId  string
200  application/json {success?: boolean}  Role deleted.
400    Invalid accountId, guildId, or roleId format.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found, not accessible, or not bound to this guild.
403    Discord refused the action (bot lacks Manage Roles, or the target role sits at or above the bot's highest role).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## listDiscordGuildMembers

```text
GET /v1/discord/guilds/{guildId}/members
Security  bearerAuth
List Discord guild members
Cursor-paginated list of guild members. Returns Discord's raw member
objects so callers can build community-ops automation (e.g. "add role
to all members joined in the last 7 days") on the actual platform shape.
Source  zernio-python/openapi.yaml:76667
path guildId  string
query accountId  string
query limit?  integer default=100 minimum=1 maximum=1000
query after?  string
200  application/json {data?: array of DiscordGuildMember, pagination?: {nextCursor?: ['string', 'null'], hasMore?: boolean}}  List of guild members.
400    Invalid query params.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Discord denied access to the guild members (the bot is no longer in the guild).
404    Discord account not found or not in this guild.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## searchDiscordGuildMembers

```text
GET /v1/discord/guilds/{guildId}/members/search
Security  bearerAuth
Search Discord guild members
Search guild members whose username or nickname **starts with** the
query (Discord matches prefixes only, not substrings).
Source  zernio-python/openapi.yaml:76711
path guildId  string
query accountId  string
query query  string minLength=1 maxLength=100
query limit?  integer default=25 minimum=1 maximum=1000
200  application/json {data?: array of DiscordGuildMember}  Matching guild members.
400    Invalid query params.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Discord account not found or not in this guild.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getDiscordGuildMember

```text
GET /v1/discord/guilds/{guildId}/members/{userId}
Security  bearerAuth
Get a Discord guild member
Fetch a single guild member by Discord user id.
Source  zernio-python/openapi.yaml:76748
path guildId  string
path userId  string
query accountId  string
200  application/json {data?: DiscordGuildMember}  The guild member.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Discord account not found, or the user is not a member of this guild.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addDiscordMemberRole

```text
PUT /v1/discord/guilds/{guildId}/members/{userId}/roles/{roleId}
Security  bearerAuth
Assign a role to a guild member
Assign one role to one member. Idempotent on Discord's side: re-running
on a member who already has the role is a 204 no-op.
Source  zernio-python/openapi.yaml:76781
path guildId  string
path userId  string
path roleId  string
query accountId  string
200  application/json {success?: boolean, operation?: string enum=["role_assigned"], guildId?: string, userId?: string, roleId?: string}  Role assigned (or already present, idempotent).
400    Validation error (malformed snowflake) or @everyone manipulation attempt.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found or not in this guild.
403    Discord refused the request: bot lacks MANAGE_ROLES, or target role is at or above the bot's highest role.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## removeDiscordMemberRole

```text
DELETE /v1/discord/guilds/{guildId}/members/{userId}/roles/{roleId}
Security  bearerAuth
Remove a role from a guild member
Remove one role from one member. Idempotent: removing a role the
member doesn't have returns 204 no-op.
Source  zernio-python/openapi.yaml:76824
path guildId  string
path userId  string
path roleId  string
query accountId  string
200  application/json {success?: boolean, operation?: string enum=["role_removed"], guildId?: string, userId?: string, roleId?: string}  Role removed (or was already absent, idempotent).
400    Validation error.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found or not in this guild.
403    Discord refused the request (permission or hierarchy issue).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## deleteDiscordMessage

```text
DELETE /v1/discord/channels/{channelId}/messages/{messageId}
Security  bearerAuth
Delete a Discord channel message
Deletes a message from a channel, for moderation and cleanup. This cannot be undone.
Source  zernio-python/openapi.yaml:76863
path channelId  string
path messageId  string
query accountId  string
200  application/json {success?: boolean}  Message deleted.
400    Invalid accountId, channelId, or messageId format.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found, not accessible, or not bound to this channel's guild.
403    Discord refused the action (bot lacks Manage Messages).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## crosspostDiscordMessage

```text
POST /v1/discord/channels/{channelId}/messages/{messageId}/crosspost
Security  bearerAuth
Crosspost Discord message
Publishes a message from an announcement channel so it propagates to every server
following that channel.
Source  zernio-python/openapi.yaml:76902
path channelId  string
path messageId  string
query accountId  string
200  application/json {data?: object}  Message crossposted.
400    Invalid ids, or the channel is not an announcement channel.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found, not accessible, or not bound to this channel's guild.
403    Discord refused the action (bot lacks the required permission).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## createDiscordThread

```text
POST /v1/discord/channels/{channelId}/threads
Security  bearerAuth
Create a Discord public thread
Creates a public thread in a channel. Pass `messageId` to start the thread from an
existing message, or omit it to create a standalone thread.
Source  zernio-python/openapi.yaml:76940
path channelId  string
query accountId  string
body  application/json {name: string minLength=1 maxLength=100, messageId?: string, autoArchiveDuration?: integer enum=[60, 1440, 4320, 10080]}
200  application/json {data?: {id?: string, name?: string}}  Thread created.
400    Invalid accountId, channelId, messageId, name, or autoArchiveDuration.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Discord account not found, not accessible, or not bound to this channel's guild.
403    Discord refused the action (bot lacks Create Public Threads).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## listDiscordPinnedMessages

```text
GET /v1/discord/channels/{channelId}/pins
Security  bearerAuth
List pinned messages
Returns the channel's pinned messages, sorted most-recently-pinned
first. Discord caps a channel at 50 pinned messages and returns the
full list unpaginated.
Source  zernio-python/openapi.yaml:76999
path channelId  string
query accountId  string
200  application/json {data?: array of {id?: string, channel_id?: string, content?: string, timestamp?: string format="date-time", author?: object, attachments?: array of object, embeds?: array of object}}  Pinned messages.
400    Invalid channelId or accountId format.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Discord account not found or not accessible.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Bot lacks access to the channel.
```

## pinDiscordMessage

```text
PUT /v1/discord/channels/{channelId}/pins/{messageId}
Security  bearerAuth
Pin a Discord message
Pin a specific message in a channel. Path shape mirrors Discord's own
API (`PUT /channels/{cid}/pins/{mid}`).
Source  zernio-python/openapi.yaml:77046
path channelId  string
path messageId  string
query accountId  string
200  application/json {success?: boolean, operation?: string enum=["message_pinned"], channelId?: string, messageId?: string}  Message pinned (or was already pinned, idempotent).
400    Validation error or pin cap (50) reached.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Discord account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Bot lacks MANAGE_MESSAGES in the channel.
```

## unpinDiscordMessage

```text
DELETE /v1/discord/channels/{channelId}/pins/{messageId}
Security  bearerAuth
Unpin a Discord message
Unpin a message. Same MANAGE_MESSAGES permission requirement as pin.
Idempotent: unpinning a non-pinned message is a 204 no-op.
Source  zernio-python/openapi.yaml:77087
path channelId  string
path messageId  string
query accountId  string
200  application/json {success?: boolean, operation?: string enum=["message_unpinned"], channelId?: string, messageId?: string}  Message unpinned (or was not pinned, idempotent).
400    Validation error.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Discord account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Bot lacks MANAGE_MESSAGES in the channel.
```

## listDiscordScheduledEvents

```text
GET /v1/discord/guilds/{guildId}/events
Security  bearerAuth
List Discord scheduled events
Return all scheduled events in the guild. Events are distinct from
messages: they appear in the server's Events panel and Discord
auto-notifies interested members ahead of start time.
Source  zernio-python/openapi.yaml:77122
path guildId  string
query accountId  string
query withUserCount?  boolean
200  application/json {data?: array of DiscordScheduledEvent}  List of scheduled events.
400    Invalid params.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Discord account not found or not in this guild.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Bot lacks access to the guild's events.
```

## createDiscordScheduledEvent

```text
POST /v1/discord/guilds/{guildId}/events
Security  bearerAuth
Create a Discord scheduled event
Create a guild scheduled event. Three event types, selected via the
discriminator on `entity.type`:
Source  zernio-python/openapi.yaml:77160
path guildId  string
body  application/json {accountId: string, name: string minLength=1 maxLength=100, description?: string maxLength=1000, startsAt: string format="date-time", entity: oneOf({type: string enum=["external"], location: string minLength=1 maxLength=100, endsAt: string format="date-time"}, {type: string enum=["voice"], channelId: string, endsAt?: string format="date-time"}, {type: string enum=["stage"], channelId: string, endsAt?: string format="date-time"}), imageDataUri?: string}
200  application/json {data?: DiscordScheduledEvent}  Event created.
400    Validation error (missing required fields for the chosen entity type, malformed snowflake, past startsAt, etc.).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Discord account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Bot lacks MANAGE_EVENTS in the guild.
```

## getDiscordScheduledEvent

```text
GET /v1/discord/guilds/{guildId}/events/{eventId}
Security  bearerAuth
Get a Discord scheduled event
Source  zernio-python/openapi.yaml:77250
path guildId  string
path eventId  string
query accountId  string
200  application/json {data?: DiscordScheduledEvent}  Event.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Event or Discord account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateDiscordScheduledEvent

```text
PATCH /v1/discord/guilds/{guildId}/events/{eventId}
Security  bearerAuth
Update a Discord scheduled event
Patch any subset of fields. Passing `status: 'cancelled'` is how you
cancel an event. Discord doesn't have a dedicated cancel endpoint,
it's a status transition.
Source  zernio-python/openapi.yaml:77276
path guildId  string
path eventId  string
body  application/json {accountId: string, name?: string minLength=1 maxLength=100, description?: string maxLength=1000, startsAt?: string format="date-time", endsAt?: string format="date-time", location?: string minLength=1 maxLength=100, status?: string enum=["scheduled", "active", "completed", "cancelled"], imageDataUri?: string}
200  application/json {data?: DiscordScheduledEvent}  Event updated.
400    Validation error, no updatable fields beyond accountId provided, or Discord rejected the update (invalid status transition).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Discord refused the update (bot permissions).
404    Event or Discord account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Discord was unreachable or returned an unclassified error.
```

## deleteDiscordScheduledEvent

```text
DELETE /v1/discord/guilds/{guildId}/events/{eventId}
Security  bearerAuth
Delete a Discord scheduled event
Hard-delete an event. Use PATCH with `status: 'cancelled'` instead
if you want the event preserved in the guild's history.
Source  zernio-python/openapi.yaml:77329
path guildId  string
path eventId  string
query accountId  string
200  application/json {success?: boolean, deleted?: string}  Event deleted.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Event or Discord account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Bot lacks MANAGE_EVENTS in the guild.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Custom Fields](38-custom-fields.md)

Next · [Version 1 · Email](40-email.md)
