---
location: /Volumes/Outside/GitSources/src.Cloudflare/src.DurableObjects/affiliate-tracking
repository: git@github.com:joeblew999/affiliate-tracking.git
explored_at: 2026-11-24T00:00:00Z
language: TypeScript, TSX, SQL, YAML
---

# Exploration specification

## Source

- **Location:** `/Volumes/Outside/GitSources/src.Cloudflare/src.DurableObjects/affiliate-tracking`
- **Remote:** `git@github.com:joeblew999/affiliate-tracking.git`
- **Commit:** `0448ca2907a1a730317ed85576341f206408802b`
- **Commit subject:** Events between the shop and the affiliate worker go over the hub; work in progress
- **Commit time:** `2026-11-24T06:13:12Z`
- **Commit author:** `Claude`
- **Primary languages:** TypeScript, TypeScript with JSX, Structured Query Language, and YAML
- **Package manager:** `pnpm@12.18.0`
- **License:** MIT License, copyright 2026 Holotype Pte Ltd
- **Tracked files:** 257
- **Source and configuration files:** 239 TypeScript, TypeScript with JSX, JSON, SQL, and YAML files

The repository implements an affiliate service, an example shop, and a stream hub. Two shared packages provide activity reporting and stream subscriptions. The source is authoritative. The latest commit identifies hub event flow as work in progress.

## Documentation goal

A reader should understand these subjects after reading the set.

1. The responsibilities and boundaries of the three Cloudflare Workers.
2. The complete repository structure and package dependency direction.
3. The shop checkout, authentication, Stripe, email, and publishing behavior.
4. The affiliate service pages, host contract, referral logic, and administration behavior.
5. The hub protocol, Durable Objects, subscriptions, leases, retries, and scheduled repair.
6. The activity event model, instrumentation wrappers, read authorization, and user interface.
7. Referral attribution, sales, refunds, disputes, commissions, holds, and payouts.
8. Database tables, migrations, demo fixtures, and transaction boundaries.
9. Queue messages, scheduled work, stream routes, clients, and failure behavior.
10. Authentication, service tokens, webhook signatures, cookies, and access control.
11. Concrete end-to-end flows with exact source names and values.
12. Configuration, local tasks, deployment, tests, and operational scripts.
13. Implemented behavior, test-only behavior, and unfinished plans.
14. Architectural strengths, limitations, and risks supported by source evidence.

## Documentation structure

```text
src.affiliate-tracking/
├── spec.md
└── markdown/
    ├── README.md
    ├── 00-overview.md
    ├── 01-repository-map.md
    ├── 02-architecture.md
    ├── 03-shop-application.md
    ├── 04-affiliates-application.md
    ├── 05-hub-application.md
    ├── 06-activity-package.md
    ├── 07-streams-package.md
    ├── 08-domain-event-models.md
    ├── 09-referral-attribution.md
    ├── 10-orders-refunds-commissions.md
    ├── 11-holds-payouts.md
    ├── 12-queues-scheduled-work.md
    ├── 13-database-migrations.md
    ├── 14-stream-routes-clients.md
    ├── 15-authentication-security.md
    ├── 16-end-to-end-flows.md
    ├── 17-configuration-deployment.md
    ├── 18-test-strategy.md
    ├── 19-scripts-developer-workflow.md
    ├── 20-work-in-progress.md
    ├── 21-critical-assessment.md
    └── 22-glossary.md
```

## Writing sequence

```mermaid
flowchart LR
    A[Read directives and source] --> B[Map all files]
    B --> C[Write foundation documents]
    C --> D[Write application and package documents]
    D --> E[Write domain and operations documents]
    E --> F[Write assessment and glossary]
    F --> G[Grandfather review]
```

## Review sequence

```mermaid
flowchart TD
    A[Current source at commit 0448ca2] --> B[Check names]
    A --> C[Check numbers]
    A --> D[Check flows]
    A --> E[Check file and interface coverage]
    B --> F[Correct documents]
    C --> F
    D --> F
    E --> F
    F --> G[Fresh reader review remains mandatory]
    G --> H[HyperText Markup Language build is DONE]
```

## Tasks

| Phase | Task | Status |
|---|---|---|
| 1 | Read directives, source instructions, metadata, and plans | DONE |
| 2 | Inventory source files and subsystem boundaries | DONE |
| 3 | Write `spec.md` | DONE |
| 4 | Write `markdown/README.md` | DONE |
| 5 | Write documents `00` through `22` | DONE |
| 6 | Writing complete | DONE |
| 7 | Grandfather review against current source | DONE |
| 8 | Fresh-reader review by a separate fresh agent | IN PROGRESS |
| 9 | HyperText Markup Language build and verification | DONE |

## Build system

The parent agent owns HTML generation. The required build command is:

```sh
python3 -I build.py .
```

The command runs from `/Volumes/Outside/Dev/explorations/src.affiliate-tracking`. The shared build script converts the exploration's Markdown files and root index. Generated HyperText Markup Language is written to `src.affiliate-tracking/html` and the parent root.

## Quality rules

1. Code is the source of truth for every name, number, flow, and interface.
2. Every document uses ASD-STE100 Simplified Technical English.
3. Spell out abbreviations at every site of usage in prose.
4. Keep every sentence at 30 words or fewer.
5. Give every document at least two accurate Mermaid diagrams.
6. Give every document at least three exact source snippets with file and line references.
7. Give every document at least one evidence-based `Aha:` insight.
8. Link every document to at least two related documents.
9. End every document with a next-document section.
10. Include concrete request and data walkthroughs, signatures, errors, helpers, and defaults.
11. Account for every source file and public interface.
12. Distinguish implemented behavior, test-only behavior, and future plans.
13. Do not claim production readiness or completed integrations without source evidence.
14. Generate HyperText Markup Language with the shared parent build after writing.
15. Perform fresh-reader review with separate fresh agents after writing.
16. Perform and record a grandfather review before completion.

## Expected outcome

The document set will let an engineer trace each important operation from an entry point to storage and side effects. It will also show which behavior is incomplete. Source references will let reviewers verify each material claim.

## Resume point

All 23 numbered documents and the reading index are complete. Grandfather review checked names, numbers, flows, constraints, and source coverage. All 169 cited code excerpts match their source lines in order. Structural, local-link, abbreviation, sentence-length, and source-path checks pass. The generated site builds with no broken links.

Independent fresh-reader reviews have covered documents 00 through 10 and 20. Their major gaps are corrected, including shared vocabulary, client ownership, event and on-sale ownership, commission bases, the Stripe handler count, and the unrepaired lost on-sale message. Documents 11 through 19, 21, and 22 still need independent review. Continue with those reviews, correct every comprehension gap, rebuild the site, and only then mark the review gate complete.
