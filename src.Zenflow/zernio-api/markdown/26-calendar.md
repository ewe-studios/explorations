# Version 1 · Calendar

The Calendar group contains 10 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Calendar operation"]
```


```mermaid
flowchart TD
    N0_0["listCalendars"] --> N0_1["Success 200"]
    N1_0["Other responses for listCalendars"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listCalendars

```text
GET /v1/calendar/calendars
Security  bearerAuth
List calendars
The account must have been connected with `scopes=calendar` (412 `account_scope_missing` otherwise).
Source  zernio-python/openapi.yaml:80706
query accountId  string
200  application/json {data?: array of Calendar}  Calendars
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCalendarEvents

```text
GET /v1/calendar/events
Security  bearerAuth
List events in a window
Recurring series are expanded into their occurrences inside the window by default. `expandRecurring=false` lists the masters instead, including series that started before `from` and still recur in the window.
Source  zernio-python/openapi.yaml:80732
query accountId  string
query calendarId?  string
query from  string format="date-time"
query to  string format="date-time"
query title?  string
query location?  string
query showCancelled?  boolean default=false
query expandRecurring?  boolean default=true
query icalUid?  string
query sortOrder?  string enum=["asc", "desc"] default="asc"
query cursor?  string
query limit?  integer default=50 minimum=1 maximum=200
query timezone?  string
200  application/json {data?: array of CalendarEvent, pagination?: CursorPagination, stale?: boolean, asOf?: string format="date-time", partial?: boolean, coveredFrom?: string format="date-time", coveredTo?: string format="date-time"}  Events
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## createCalendarEvent

```text
POST /v1/calendar/events
Security  bearerAuth
Create an event
Creates a calendar event. Conferencing and recurrence behave differently on Microsoft and Google accounts.
Source  zernio-python/openapi.yaml:80788
body  application/json CreateCalendarEventRequest
201  application/json {data?: CalendarEvent}  The created event
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCalendarEvent

```text
GET /v1/calendar/events/{eventId}
Security  bearerAuth
Get an event
Source  zernio-python/openapi.yaml:80859
path eventId  string
query accountId  string
query calendarId?  string
query timezone?  string
200  application/json {data?: CalendarEvent}  The event
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateCalendarEvent

```text
PATCH /v1/calendar/events/{eventId}
Security  bearerAuth
Update an event
Source  zernio-python/openapi.yaml:80887
path eventId  string
body  application/json allOf({accountId: string, calendarId?: string}, CalendarEventFields)
200  application/json {data?: CalendarEvent}  The updated event
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteCalendarEvent

```text
DELETE /v1/calendar/events/{eventId}
Security  bearerAuth
Delete an event
Source  zernio-python/openapi.yaml:80924
path eventId  string
query accountId  string
query calendarId?  string
query notifyParticipants?  string enum=["all", "external", "none"] default="all"
200  application/json {data?: {id?: string, deleted?: boolean}}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCalendarEventInstances

```text
GET /v1/calendar/events/{eventId}/instances
Security  bearerAuth
List the occurrences of a recurring event
Lists the occurrences and exceptions of a series between `from` and `to`. Each one has its own `id` to read, update or delete just that occurrence, and `originalStart` for its place in the pattern.
Source  zernio-python/openapi.yaml:80957
path eventId  string
query accountId  string
query calendarId?  string
query from  string format="date-time"
query to  string format="date-time"
query timezone?  string
query cursor?  string
query limit?  integer default=50 minimum=1 maximum=200
200  application/json {data?: array of CalendarEvent, pagination?: {hasMore?: boolean, nextCursor?: ['string', 'null']}}  Occurrences in the window
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## rsvpCalendarEvent

```text
POST /v1/calendar/events/{eventId}/rsvp
Security  bearerAuth
Respond to an invitation
Accepts, declines or tentatively accepts on behalf of the mailbox and notifies the organizer, unless `sendResponse` is false.
Source  zernio-python/openapi.yaml:80996
path eventId  string
body  application/json {accountId: string, calendarId?: string, status: string enum=["accepted", "declined", "tentative"], comment?: string maxLength=1000, sendResponse?: boolean default=true}
200  application/json {data?: CalendarEvent}  The event after the response
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## calendarFreeBusy

```text
POST /v1/calendar/free-busy
Security  bearerAuth
Busy blocks for one or more accounts
Reads busy time for up to 10 connected accounts, Google and Microsoft mixed, in parallel.
Source  zernio-python/openapi.yaml:81036
body  application/json {accountIds?: array of string minItems=1 maxItems=10, accounts?: array of {accountId: string, calendarIds?: array of string minItems=1 maxItems=50, emails?: array of string format="email" maxItems=20} minItems=1 maxItems=10, from: string format="date-time", to: string format="date-time"}
200  application/json {data?: array of {accountId?: string, from?: string format="date-time", to?: string format="date-time", busy?: array of BusyBlock, calendars?: array of {id?: string, busy?: array of BusyBlock, error?: FreeBusyError}, people?: array of {email?: string, busy?: array of BusyBlock, error?: FreeBusyError}, error?: FreeBusyError}}  One entry per account, busy blocks in UTC
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## calendarAvailability

```text
POST /v1/calendar/availability
Security  bearerAuth
Find meeting slots across accounts
Slots of `durationMinutes` every `intervalMinutes` between `from` and `to` that are free for every participant (`collective`) or for at least one (`max_availability`). Buffers pad the participants' existing meetings. Open hours are evaluated in each participant's own timezone; `defaultOpenHours` applies to participants without their own.
Source  zernio-python/openapi.yaml:81115
body  application/json {participants: array of {accountId: string, openHours?: OpenHours} minItems=1 maxItems=10, from: string format="date-time", to: string format="date-time", durationMinutes: integer minimum=5 maximum=480, intervalMinutes?: integer default=30 minimum=5 maximum=240, roundTo?: integer minimum=5 maximum=60, buffer?: {before?: integer default=0 minimum=0 maximum=240, after?: integer default=0 minimum=0 maximum=240}, defaultOpenHours?: OpenHours, method?: string enum=["collective", "max_availability"] default="collective"}
200  application/json {data?: {timeSlots?: array of {from?: string format="date-time", to?: string format="date-time", accountIds?: array of string}}}  Candidate slots
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · CRM](25-crm.md)

Next · [Version 1 · Calls](27-calls.md)
