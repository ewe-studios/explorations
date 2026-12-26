---
location: /Volumes/MacSSD/GitSources/src.Zernio/dify-plugins
repository: git@github.com:zernio-dev/dify-plugins.git
explored_at: 2026-12-26T15:56:32+00:00
revision: a7bbb0f21f3f38568f979419db3236250c99e74e
language: Plugin archives
---

# dify-plugins · Separate a marketplace package from its source

The Dify marketplace tree stores versioned plugin archives by publisher and project. The separate zernio-dify-plugin checkout contains readable tool implementations.

```mermaid
flowchart TD
    N0_0["Publisher"] --> N0_1["Plugin directory"] --> N0_2["Versioned archive"]
```

## Trace the boundary

A publisher can submit several releases of the same plugin. A tool adds an action. A model plugin supplies a model provider. Read the package name and version before matching a deployed tool to a Python file.

`dify-plugins/README.md:45`

```md
#### Types of Plugin

##### Models

These plugins integrate various AI models, including mainstream LLM providers and custom models, to handle configuration and requests for model APIs. For more on creating a model plugin, refer to the [Dify Plugin documentation](https://docs.dify.ai/en/develop-plugin/getting-started/getting-started-dify-plugin).

##### Tools

Tools are third-party services that can be invoked by Chatflow, Workflow, or Agent applications. They provide API-backed capabilities for Dify applications. For plugin type guidance, refer to [Choose a Plugin Type](https://docs.dify.ai/en/develop-plugin/getting-started/choose-plugin-type).
```


`dify-plugins/README.md:61`

```md
##### Extensions

Lightweight plugins that only provide endpoint capabilities for simpler scenarios, enabling fast expansions via HTTP services. This approach is ideal for straightforward integrations requiring basic API invoking. For more details, refer to [Quick Start: Extension Plugin](https://docs.dify.ai/en/develop-plugin/dev-guides-and-walkthroughs/endpoint).

##### Bundles

A "plugin bundle" is a collection of multiple plugins. Bundles allow you to install a curated set of plugins all at once—no more adding them one by one. For more information on creating plugin bundles, see [Plugin Development: Bundle Plugin](https://docs.dify.ai/en/develop-plugin/features-and-specs/advanced-development/bundle).
```


```mermaid
flowchart TD
    N0_0["Source checkout"] --> N0_1["Package creation"] --> N0_2["Marketplace submission"]
    N1_0["Installed release"] --> N1_1["Tool available to workflow"]
```

## What to check

**Key insight** A marketplace fork alone cannot prove a specific release is installed. Compare the manifest in the source project with the selected archive. This catalog has no role in handling a live ZernFlow webhook.

`dify-plugins/README.md:73`

```md
### Publishing to Dify Marketplace

To publish your plugin on the Dify Marketplace, follow these steps:

#### Development
1. Develop and test your plugin according to the [Plugin Development Guidelines](https://docs.dify.ai/en/develop-plugin/publishing/standards/contributor-covenant-code-of-conduct) and this repository's [Plugin Submission Requirements](docs/plugin-submission-requirements.md) and [Marketplace Curation Policy](docs/marketplace-curation-policy.md).
```


## Reading order

- [Separate a marketplace package from its source](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`a7bbb0f21f3f38568f979419db3236250c99e74e` · Plugin archives · No root license file located

The source contains 1,596 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/dify-plugins`.
