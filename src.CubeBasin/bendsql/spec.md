# bendsql documentation record

BendSQL supplies client code and language bindings for Databend. It can isolate an engine problem from a semantic model problem.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/bendsql`

Remote `git@github.com:databendlabs/bendsql.git`

Revision `e01f9b1a7e289abb64527cd48beac53ef34f45a8` · use revision for version · Rust, TypeScript, JavaScript, Python

Repository owner `databendlabs` · License record `LICENSE`

## Reader outcomes

1. Identify the code that owns a result.
2. Trace its dependencies and distinguish local code from proposed integration.
3. Select a check before using that result in a product.

## Publication tree

```text
exploration.md
spec.md
markdown/
    00-overview.md
    01-architecture.md
    02-bendsql.md
    03-bendsql.md
    04-databend-client.md
    05-databend-driver.md
    06-frontend.md
    07-databend-driver-macros.md
    08-databend-driver-core.md
    09-databend-nodejs.md
    10-databend-driver.md
    11-databend-python.md
    12-databend-driver.md
    13-databend-driver-lib-darwin-arm64.md
    14-databend-driver-lib-darwin-x64.md
    15-databend-driver-lib-linux-arm64-gnu.md
    16-databend-driver-lib-linux-arm64-musl.md
    17-databend-driver-lib-linux-x64-gnu.md
    18-databend-driver-lib-linux-x64-musl.md
    19-databend-driver-lib-win32-arm64-msvc.md
    20-databend-driver-lib-win32-x64-msvc.md
    README.md
html/
    index.html
    styles.css
    One HTML page per Markdown file
```

## Publication status

| Stage | Document | Status |
|---|---|---|
| Publish | [00-overview.md](markdown/00-overview.md) | DONE |
| Publish | [01-architecture.md](markdown/01-architecture.md) | DONE |
| Publish | [02-bendsql.md](markdown/02-bendsql.md) | DONE |
| Publish | [03-bendsql.md](markdown/03-bendsql.md) | DONE |
| Publish | [04-databend-client.md](markdown/04-databend-client.md) | DONE |
| Publish | [05-databend-driver.md](markdown/05-databend-driver.md) | DONE |
| Publish | [06-frontend.md](markdown/06-frontend.md) | DONE |
| Publish | [07-databend-driver-macros.md](markdown/07-databend-driver-macros.md) | DONE |
| Publish | [08-databend-driver-core.md](markdown/08-databend-driver-core.md) | DONE |
| Publish | [09-databend-nodejs.md](markdown/09-databend-nodejs.md) | DONE |
| Publish | [10-databend-driver.md](markdown/10-databend-driver.md) | DONE |
| Publish | [11-databend-python.md](markdown/11-databend-python.md) | DONE |
| Publish | [12-databend-driver.md](markdown/12-databend-driver.md) | DONE |
| Publish | [13-databend-driver-lib-darwin-arm64.md](markdown/13-databend-driver-lib-darwin-arm64.md) | DONE |
| Publish | [14-databend-driver-lib-darwin-x64.md](markdown/14-databend-driver-lib-darwin-x64.md) | DONE |
| Publish | [15-databend-driver-lib-linux-arm64-gnu.md](markdown/15-databend-driver-lib-linux-arm64-gnu.md) | DONE |
| Publish | [16-databend-driver-lib-linux-arm64-musl.md](markdown/16-databend-driver-lib-linux-arm64-musl.md) | DONE |
| Publish | [17-databend-driver-lib-linux-x64-gnu.md](markdown/17-databend-driver-lib-linux-x64-gnu.md) | DONE |
| Publish | [18-databend-driver-lib-linux-x64-musl.md](markdown/18-databend-driver-lib-linux-x64-musl.md) | DONE |
| Publish | [19-databend-driver-lib-win32-arm64-msvc.md](markdown/19-databend-driver-lib-win32-arm64-msvc.md) | DONE |
| Publish | [20-databend-driver-lib-win32-x64-msvc.md](markdown/20-databend-driver-lib-win32-x64-msvc.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 21/15 numbered chapters and 3635/20000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 19 package or workspace pages to the pinned tree. It checked 63 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 200 |
| Partial syntax | 0 |
| Pattern matches | 16 |
| Path only | 138 |
| Total | 354 |

The index contains 3564 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
