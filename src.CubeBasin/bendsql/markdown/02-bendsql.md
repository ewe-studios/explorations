# bendsql

This Cargo workspace groups the Rust packages for bendsql. Its build settings apply across members. Resolve inherited versions here before comparing individual crates.

Source `bendsql/Cargo.toml:1`. This page covers `.` at `e01f9b1a7e28`.

## Where the code lives

`scripts/bump_version.py`, `.github/scripts/retry_runner_loss.js`, `.github/scripts/test_release_notes.py`, `.github/scripts/generate_release_notes.py`.

Selected declarations and module names in source order include `ensure_clean_git_state`, `read_current_version`, `compute_new_version`, `update_cargo_toml`, `update_package_json`, `update_node_packages`, `create_commit`, `main`, `ReleaseNotesTest`, `render`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["Root"] --> N2["Cargo.toml"] --> N3["bendsql"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["bendsql"] --> N1["Selected code"] --> N2["bump_version.py"]
```

## Source coverage

This directory contains 57 tracked paths outside nested package directories. The index found declarations in 7. The following files have the most matches. Counts include fields and test helpers.

- `scripts/bump_version.py` · 12 matches
- `.github/scripts/retry_runner_loss.js` · 7 matches
- `bindings/tests/cloud_dsn.py` · 6 matches
- `.github/scripts/retry_runner_loss.test.js` · 6 matches

## Read the implementation

Source `bendsql/scripts/bump_version.py:16`

```py
import argparse
import json
import pathlib
import re
```

Source `bendsql/.github/scripts/retry_runner_loss.js:6`

```js
const NOT_ACQUIRED = 'The job was not acquired by Runner of type hosted even after multiple attempts';
const RUNNER_LOST = /^The (?:hosted|self-hosted) runner lost communication with the server\.(?:\s|$)/;
const FAIL_FAST = /^The strategy configuration was canceled because "[^"]+" failed$/;
// Emitted by .github/scripts/check_maturin_download.sh.
```

Source `bendsql/scripts/bump_version.py:20`

```py
import subprocess
import sys
```

## Verification

Start with `.github/scripts/retry_runner_loss.test.js`, `bindings/tests/README.md`, `bindings/tests/cloud_dsn.py`, `bindings/tests/data/test.csv`.

**Scope check.** Use `Cargo.toml` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](03-bendsql.md)
