# Who can see, send, execute and share?

Suppose Mina receives a Participant invitation to the Review session. She opens its transcript, sends a message and sees the agent run tests. She cannot type into the machine's terminal or open an owner-only product URL. All four outcomes can be correct. The session, machine and product have separate checks, and the session's agent acts as its own party.

## Start with the identity

| Identity or credential | What it establishes | What it does not decide |
| --- | --- | --- |
| OS account operating the local Pi | Access to the local command channel and ability to request an owner link | Whether another browser has signed in |
| Sign-in ID and secret | One revocable sign-in for one person | The person's current role at every workspace |
| Person ID | Identity shared across that person's sign-ins | Which browser or device should be signed out |
| Worker principal | A particular session acting as its agents | The privileges of the person who typed a prompt |
| Radius identity or admission | Who reached the Pi through the relay | Which local Chord methods that caller may invoke |
| Model or MCP credential | Access to an external service | Membership of a Roam workspace |

All paths below are relative to `apps/roam`. The server assigns a `PiRoamPrincipal` for a person, a worker or the server itself. `src/app.ts` derives a caller key from the principal. An ID in a request selects a resource. It is never sufficient evidence of who sent the request.

## Browser sign-in from first click to revocation

```mermaid
sequenceDiagram
    participant C as CLI
    participant S as Pi server
    participant B as Browser
    participant A as SignIns
    participant T as Things layer
    C->>S: Request one-time owner link locally
    S-->>C: Link with short-lived secret
    B->>S: Load sign-in page
    B->>S: Redeem fragment by POST
    S->>T: Resolve person
    S->>A: Issue sign-in for that person
    A-->>B: Return sign-in token through provider
    B->>S: Open Chord link with sign-in token
    S->>A: Validate and associate link
    B->>S: Hold AgentConversation
    S->>T: Resolve current SessionAccess
    T-->>S: Allowed ticks or denial
    A->>S: Revoke sign-in and close its links
```

**Bootstrap.** `plugins/sign-in/owner.ts` issues a single-use link valid for ten minutes. A new one invalidates the previous one. Redemption resolves the machine's owner from the things store. The local command socket assumes trust in processes of the same OS user. Distinct Roam roles are not an OS isolation mechanism. On Windows `src/local-pipe.ts` also implements proof by the named pipe holder.

**Exchange.** A direct link carries its temporary secret in the fragment. The plain HTML in `link-page.ts` removes it from the visible URL and posts it. The browser stores the returned sign-in token in origin-scoped local storage. The page tracks the sign-in it started with so signing out an old tab does not accidentally end a different later sign-in. A one-use device link signs another browser in as the same person. It has the same ten-minute lifetime and is issued per person. Treat it as giving access to that identity.

**Authenticate.** [sign-ins.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/sign-in/sign-ins.ts) issues an opaque ID and random secret. The server keeps a sign-in row and a hash of the secret. It resolves an incoming token by keyed lookup and checks the secret and inactivity. Ordinary HTTP can present a bearer token. `src/web/page.tsx` offers the Chord link protocol and a second token-bearing WebSocket subprotocol. The server answers with the first. Roam's normal page sign-in does not depend on cookies. A separate Radius or product origin may use cookies of its own.

**Load a resource.** A frame navigation cannot set the page's usual authorization header. SignIns can issue a temporary URL token for a particular sign-in and path. A widget uses the default single-use, 60-second form. Other consumers can request hour or day lifetimes for ranged media. These URL tokens reside in memory and reference a live sign-in.

**Revoke.** The server updates last use at most once per minute. A sign-in unused for 400 days expires. Revoking deletes its row and closes the live links associated with it. The server records a link before checking that its sign-in still exists, covering a revocation racing a connection. Signing out one device leaves the person's role rows intact. An owner can end a non-owner's sign-ins. Removing a person and revoking one invitation have different scopes.

## Invitations and remote identity

`plugins/sign-in/invite.ts` asks the things layer to redeem the grant. A recognized existing person can gain the role while keeping their sign-in. For a newcomer, creation and membership happen together. A one-use invitation is spent after issuance of the new sign-in. If issuance fails, the pending redemption remembers the person. If two completions race, only the winner keeps its sign-in. Revocation can optionally remove people who joined through the invitation. Merely copying a destination grants no role.

For a relayed request, `plugins/radius/remote-mark.ts` discards browser-supplied relay markings and attaches verified provenance on the loopback hop. `remote-identities.ts` maps the account owner, a roster user, a guest admission or a principal still joining. The sign-in provider checks that a token belongs to the identity represented by the relay. A join-only identity reaches the invite path first. The relay's ability to route a request does not waive local membership checks.

## How roles are resolved

Roam implements hierarchical role-based access control with per-kind operation grants. A **party** can be a person, a group or a session's agents. A **role row** assigns a rung and optional plugin roles at one place or thing. A **tick** is a named permission a kind defines, such as Send, Stop or Work. The kind specifies which audience gets it and which members it gives. Administrators can inspect the deciding row in Share.

| Rung | Typical intent | Concrete example |
| --- | --- | --- |
| Viewer | Read and observe | Watch the transcript |
| Participant | Use and change content | Send a question or stop a run |
| Editor | Create and configure | Change a session's model or location |
| Admin | Share and administer within scope | Assign a role at that place |

A `none` row explicitly excludes a party within the ordinary inheritance rules. Removing a row instead lets an inherited role apply again. Owner is a separate person flag with live owner-only admission in `src/things/owner-access.ts`. Setting it also installs an Admin row at Pi. Admin on a project does not confer owner-only controls. The machine's owner remains an owner.

### The actual precedence algorithm

[role-at.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/src/things/role-at.ts) walks from the requested place up to Pi.

1. Search the whole path for Admin or a live elevation, for both the caller's own party and its groups. **Admin crosses Private and None.** This pass returns immediately.
2. Limit ordinary inheritance to the first Private place, including that place. Find the nearest direct row inside that range. A direct None ends the lookup with no ordinary role.
3. If a direct row exists, only group rows strictly nearer than that row can contribute. Otherwise inspect groups over the full ordinary range. For each group use its nearest row. A None for that group removes its contribution.
4. Among contributing groups take the nearest level, using the highest rung at that level and combining its extras. A nearer group can raise the direct rung. It cannot lower it. Plugin roles of the applicable direct and group answers combine.

For a session inside a project, consider these independent cases. Assume no other grants.

| Direct row | Group row | Result at session | Reason |
| --- | --- | --- | --- |
| Project Viewer | Session Editor | Editor | Nearer group raises direct role |
| Session Viewer | Session Editor | Viewer | Group at same level cannot override the direct row |
| Project Editor | Session Viewer | Editor | Nearer group cannot lower the direct role |
| Project None | Session Editor | None | Direct denial wins after the Admin pass |
| Project None | Pi Admin | Admin | Admin pass precedes ordinary exclusion |
| Project Editor | No group, session Private | None | Ordinary walk stops at the session |

**Things brought down from above.** `thing-rung.ts` computes both the thing's home side and the place through which it is opened. A role gained only through a descendant normally contributes at most Participant on that inherited thing. A stronger home grant survives. A direct exclusion on the thing can block the other side. Kinds can also declare `here` ticks evaluated at the current place. This is how machine Use can depend on the project role without giving the holder configuration rights over the global machine.

**Availability comes first.** A thing must be available there under the placement, inheritance, override and disable rules. `rules.ts` and `access-rules.ts` combine availability, party roles and the kind's rung table. Plugin roles supplement particular grants. Look at the resulting ticks for the correct audience before predicting a method call from a title such as Editor.

## From role to a worker call

```mermaid
flowchart TD
    Link[Authenticated principal] --> Key[Server derives caller key]
    Key --> World[World and stored roles]
    World --> Answer[Answer for thing at workspace]
    Answer --> Route[SessionAccess on server]
    Route -->|no access| Deny[Unavailable]
    Route -->|permitted| Hold[Worker contract admission]
    Hold --> Method[Tick grants method]
    Method --> Check[Operation specific checks]
    Check --> Write[Checked write or submission]
    World -->|role change| Route
```

`plugins/sessions/session-access.ts` answers from the server's World and records without waking a worker. Archived or removed sessions return no access. `admitRoute` follows the answer live. The worker uses `admitBySessionAccess` to grant contract members. Compare the agent thing and `AgentConversation` in [sessions/contract.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/sessions/contract.ts).

| Agent thing permission | Audience and threshold | Worker effect |
| --- | --- | --- |
| Read | Viewer, both audiences | Read view, history pages and images |
| Send | Participant, people | Submit, withdraw, read returned inputs and take them back |
| Stop | Participant, people | Abort and cancel compaction |
| Configure | Editor, both audiences | Request manual compaction, with configuration methods on the agent object |
| Spawn | Editor, agents | Register helpers and set their tool choices on the agent object |

Method availability is only one gate. The worker derives the sending author from the caller and verifies ownership of a withdrawal. Someone with Stop can stop the run but cannot collect another person's returned drafts. The server has a separate `SessionControl` contract for trusted operations. A worker cannot route directly into another session's worker as a person.

`src/things/access-rules.ts` is shared by the live World and the checked write path. The former follows adopted state. A write checks the transaction's current step, including earlier steps in its group. An old settings screen is insufficient authority. Roles can change while a page is open. Losing a grant removes access to the affected members or route. Previously delivered bytes cannot be taken back.

## When an agent has different rights from the sender

`src/things/role-rows.ts` gives a session's agents Editor in their session. A person creating a thing normally gets an Admin row on it. An agent does not automatically retain a new Admin grant for everything it creates. Assigning the session's agents an outside role can force the session Private because anyone able to prompt them could cause them to use that authority.

The harness offers `ask_elevation` for a time-limited Admin grant approved by an administrator of the relevant workspace. The elevation participates in the Admin pass. It can expire, be taken back or be returned with `drop_elevation`. It does not rewrite the ordinary role row. `src/things/elevations.ts` handles the writes and the store processes deadlines.

Return to Mina. As Participant she can ask the session agent to run a command. Her personal machine rights may permit only watching. `plugins/environments` checks a person's See or Use separately from an agent's Work. The agent also needs the tool offered, enabled and authorized at use. `plugins/ports/agent-tools.ts` rechecks the current selection and switch, then the server checks tool Use, machine Work and the carrier. Turning off a tool affects future calls. It does not automatically undo an existing forward or a completed command.

## External authentication is a separate system

`plugins/auth` supplies credential flows, one in-memory attempt per person and a browser callback at `/x/pi.auth/callback`. A provider, MCP or Radius plugin decides who can adopt a completed attempt. `plugins/secrets` stores encrypted values bound to things. The default file vault holds its key outside the data directory. macOS can use Keychain. Backups exclude vault keys.

Do not infer that every credential remains inside one server process. The provider plugin can supply request authentication to a session worker in memory. The Radius machine relay keeps its owner bearer on the server and brokers channels. Model access follows a different path. The Radius model plugin can return the login token as an API key to the worker. See [provider selection](15-models-telemetry.md) and [deployment boundaries](16-deployment.md). A working model login cannot repair a missing workspace role.

## Tests to read alongside the rules

- `plugins/sign-in/test/sign-ins.test.ts`, `invite.test.ts` and `relayed.test.ts` cover credential lifecycle, redemption and relay identities.
- `test/things/role-at.test.ts`, `thing-rung.test.ts`, `rung-table.test.ts` and `access-rules.test.ts` isolate precedence, scope and operation grants.
- `test/things/owner-access.test.ts`, `elevations.test.ts` and `request-elevation.test.ts` cover privileged exceptions.
- `test/admit-by-session-access.test.ts` and `plugins/sessions/test/agent-conversation.test.ts` connect those decisions to worker methods.

For the frame-level restrictions see [what executes in each view](08-views.md). For the distinction between a role grant and an anonymous service URL see [sharing and routing](09-sharing.md).
