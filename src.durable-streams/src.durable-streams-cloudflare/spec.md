---
location: /Volumes/Outside/GitSources/src.Cloudflare/src.DurableObjects/durable-streams-cloudflare
repository: git@github.com:commoncurriculum/durable-streams-cloudflare.git
explored_at: 2026-11-24T14:02:11Z
commit: 9d4025ce20eabc121c79afb8ba23ccf91510bb44
language: TypeScript, TSX, SQL, YAML, nginx configuration
---

# Exploration specification: Durable Streams on Cloudflare

## 1. Source

| Property | Value |
|---|---|
| Location | `/Volumes/Outside/GitSources/src.Cloudflare/src.DurableObjects/durable-streams-cloudflare` |
| Remote | `git@github.com:commoncurriculum/durable-streams-cloudflare.git` |
| Commit | `9d4025ce20eabc121c79afb8ba23ccf91510bb44` |
| Commit subject | Publish the server package's drizzle migrations (#49) |
| Package manager | `pnpm@10.29.2` |
| Server package | `@durable-streams-cloudflare/server` version 0.8.0 |
| License | MIT License |
| Authority | Implementation and tests at the commit above |

The repository implements the Durable Streams protocol on Cloudflare Workers and Durable Objects. It also provides publish and subscribe fan-out, administration applications, a command-line setup tool, a reverse proxy, a drawing demonstration, and load tools. Source documents and review notes are secondary evidence. The documents identify stale names and unfinished behavior where the implementation disagrees with those notes.

## 2. Documentation goal

A reader should be able to do the following without reading the source first.

1. Explain the stream, offset, producer, expiry, and subscription models.
2. Trace create, append, read, long-poll, Server-Sent Events, delete, and fan-out requests.
3. Explain how one Durable Object sequences each stream.
4. Explain hot SQLite storage and cold R2 segments.
5. Configure authentication, Cross-Origin Resource Sharing, retention, and resource bindings.
6. Use the client, command-line, proxy, administration, demonstration, and load-test packages.
7. Explain which tests prove protocol and implementation behavior.
8. Identify implementation defects, stale configuration, and operational risks.
9. Explain how hibernation, caching, coalescing, batching, and rotation control Cloudflare cost.
10. Calculate the main cost dimensions without treating repository marketing estimates as measurements.

## 3. Documentation structure

```text
src.durable-streams-cloudflare/
├── spec.md
├── markdown/
│   ├── README.md
│   ├── 00-overview.md
│   ├── 01-repository-map.md
│   ├── 02-system-architecture.md
│   ├── 03-protocol-and-offsets.md
│   ├── 04-write-lifecycle.md
│   ├── 05-reads-caching-and-long-polls.md
│   ├── 06-realtime-and-hibernation.md
│   ├── 07-sqlite-r2-and-rotation.md
│   ├── 08-producers-expiry-and-errors.md
│   ├── 09-estuary-publish-subscribe.md
│   ├── 10-cloudflare-cost-controls.md
│   ├── 11-security-and-configuration.md
│   ├── 12-client-command-line-and-proxy.md
│   ├── 13-admin-and-demonstration.md
│   ├── 14-testing-load-and-operations.md
│   ├── 15-critical-assessment.md
│   └── 16-glossary.md
└── html/                         Generated mirror
```

## 4. Writing and review flows

```mermaid
flowchart LR
    A[Read source and tests] --> B[Map packages]
    B --> C[Trace protocol and storage]
    C --> D[Trace realtime and fan-out]
    D --> E[Analyze resource cost]
    E --> F[Write documents]
    F --> G[Grandfather review]
    G --> H[Fresh-reader review]
    H --> I[Build HTML]
```

```mermaid
flowchart TD
    A[Current source] --> B[Check names]
    A --> C[Check numbers]
    A --> D[Check flows]
    A --> E[Check coverage]
    B --> F[Correct documents]
    C --> F
    D --> F
    E --> F
    F --> G[Independent comprehension review]
```

## 5. Tasks

| Phase | Task | Status |
|---|---|---|
| 1 | Read repository instructions and source metadata | DONE |
| 2 | Inventory packages and implementation files | DONE |
| 3 | Trace server protocol, storage, realtime, and fan-out | DONE |
| 4 | Write specification and reading index | DONE |
| 5 | Write documents 00 through 16 | DONE |
| 6 | Grandfather review of every document | DONE |
| 7 | Fresh-reader review by independent agents | IN PROGRESS |
| 8 | Build and verify HyperText Markup Language output | DONE |

## 6. Build system

Run this command from `/Volumes/Outside/Dev/explorations/src.durable-streams`:

```sh
python3 -I build.py .
```

The build uses only the Python standard library. It converts every Markdown file under a direct `src.*` child into HyperText Markup Language. It generates indexes, previous and next links, theme controls, and Mermaid diagram support.

## 7. Quality requirements

The ten rules in `markdown_engineering/documentation_directive.md` apply.

1. Use exact source snippets and file references.
2. Teach the main idea first.
3. Use ASD-STE100 Simplified Technical English and sentences of at most 30 words.
4. Include at least two accurate Mermaid diagrams in each document.
5. Use tables and concrete traces where they improve understanding.
6. Generate HyperText Markup Language with the shared build.
7. Link related documents.
8. Cite repository-relative source paths and one-based line numbers.
9. Include evidence-based `Aha:` insights.
10. Verify index and navigation output.

Every abbreviation must be spelled out in prose at each site of usage. Names of products, packages, protocols, functions, and configuration fields keep their source spelling. Every public interface and important private helper must be covered. Every numeric claim must match the source or a cited official platform document.

## 8. Cloudflare pricing evidence

The cost document uses these official pages, accessed on 2026-11-24:

- [Durable Objects pricing](https://developers.cloudflare.com/durable-objects/platform/pricing/)
- [Durable Object WebSocket guidance](https://developers.cloudflare.com/durable-objects/best-practices/websockets/)
- [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/)
- [R2 pricing](https://developers.cloudflare.com/r2/pricing/)

Prices can change. Calculations identify their assumptions and exclude resources that the scenario does not describe.

## 9. Expected outcome

An engineer can maintain the implementation, deploy its resources, diagnose protocol behavior, and reason about its cost. The reader can also identify where current source differs from repository documentation. The reader will understand both the cost controls and their limits.

## 10. Resume point

Writing, source-fidelity review, and the HyperText Markup Language build are complete. All cited source excerpts match their source lines after the latest excerpt checks.

Every document has now had an independent fresh-reader pass. The reviews corrected major comprehension and factual gaps, including offset ordering, segment-boundary behaviour, the non-transactional storage batch, cursor rotation, subscription identifiers and callback routes, token issuance, generated-client limits, and estuary object naming. Lower-priority clarifications remain in documents 09, 11, 12, 13, 14, 15, and 16. Review the remaining notes, rebuild the site, and only then mark this gate complete.
