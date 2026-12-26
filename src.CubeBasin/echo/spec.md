# echo documentation record

Echo is a workspace chat application built on the same host family. It provides a concrete producer scenario for product analytics.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/echo`

Remote `git@github.com:rocketflare-dev/echo.git`

Revision `68a5dd9c3f3d9a4588fe56ed124e3f32286f8eac` · 0.7.2 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`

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
    02-echo.md
    03-echo-cli.md
    04-echo-evals.md
    05-echo-web.md
    06-rocketflare-kit-agents.md
    07-rocketflare-kit-ai.md
    08-rocketflare-kit-cli.md
    09-rocketflare-kit-contracts.md
    10-rocketflare-kit-core.md
    11-rocketflare-kit-evals.md
    12-rocketflare-kit-examples.md
    13-rocketflare-kit-integrations.md
    14-rocketflare-kit-mcp.md
    15-rocketflare-kit-platform-cloudflare.md
    16-rocketflare-kit-sdk.md
    17-rocketflare-kit-testkit.md
    18-rocketflare-kit-tools.md
    19-rocketflare-kit-ui.md
    20-rocketflare-plugin-example-feature.md
    21-rocketflare-plugin-global-search.md
    22-rocketflare-shared.md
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
| Publish | [02-echo.md](markdown/02-echo.md) | DONE |
| Publish | [03-echo-cli.md](markdown/03-echo-cli.md) | DONE |
| Publish | [04-echo-evals.md](markdown/04-echo-evals.md) | DONE |
| Publish | [05-echo-web.md](markdown/05-echo-web.md) | DONE |
| Publish | [06-rocketflare-kit-agents.md](markdown/06-rocketflare-kit-agents.md) | DONE |
| Publish | [07-rocketflare-kit-ai.md](markdown/07-rocketflare-kit-ai.md) | DONE |
| Publish | [08-rocketflare-kit-cli.md](markdown/08-rocketflare-kit-cli.md) | DONE |
| Publish | [09-rocketflare-kit-contracts.md](markdown/09-rocketflare-kit-contracts.md) | DONE |
| Publish | [10-rocketflare-kit-core.md](markdown/10-rocketflare-kit-core.md) | DONE |
| Publish | [11-rocketflare-kit-evals.md](markdown/11-rocketflare-kit-evals.md) | DONE |
| Publish | [12-rocketflare-kit-examples.md](markdown/12-rocketflare-kit-examples.md) | DONE |
| Publish | [13-rocketflare-kit-integrations.md](markdown/13-rocketflare-kit-integrations.md) | DONE |
| Publish | [14-rocketflare-kit-mcp.md](markdown/14-rocketflare-kit-mcp.md) | DONE |
| Publish | [15-rocketflare-kit-platform-cloudflare.md](markdown/15-rocketflare-kit-platform-cloudflare.md) | DONE |
| Publish | [16-rocketflare-kit-sdk.md](markdown/16-rocketflare-kit-sdk.md) | DONE |
| Publish | [17-rocketflare-kit-testkit.md](markdown/17-rocketflare-kit-testkit.md) | DONE |
| Publish | [18-rocketflare-kit-tools.md](markdown/18-rocketflare-kit-tools.md) | DONE |
| Publish | [19-rocketflare-kit-ui.md](markdown/19-rocketflare-kit-ui.md) | DONE |
| Publish | [20-rocketflare-plugin-example-feature.md](markdown/20-rocketflare-plugin-example-feature.md) | DONE |
| Publish | [21-rocketflare-plugin-global-search.md](markdown/21-rocketflare-plugin-global-search.md) | DONE |
| Publish | [22-rocketflare-shared.md](markdown/22-rocketflare-shared.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Verify source names, values and flow before expanding coverage. Publication status tracks generated pages only. The package references sample declarations. Exhaustive private function, failure path and field review remains open. Resume at the pinned source lines. Recheck the related consumer after version changes.
