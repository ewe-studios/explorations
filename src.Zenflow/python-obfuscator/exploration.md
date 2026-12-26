---
location: /Volumes/MacSSD/GitSources/src.Zernio/python-obfuscator
repository: git@github.com:davidteather/python-obfuscator.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 5575b7391b9ee6d7a2620ad9021b51391cfec689
language: Python
---

# python-obfuscator · Understand the local file boundary

This utility processes Python files. Its command interface selects an input and an output destination. There is no messaging step in this file path calculation.

```mermaid
flowchart TD
    N0_0["File argument"] --> N0_1["Validate readable file"] --> N0_2["Resolve output location"]
```

## Trace the boundary

The path helper tries to keep the part of the path below the current directory. For an outside file it keeps only the filename. It creates parent directories as needed.

`python-obfuscator/python_obfuscator/cli/__init__.py:15`

```py
def _resolved_output_path(input_path: Path) -> Path:
    """Write under ./obfuscated/, preserving path relative to cwd when possible."""
    cwd = Path.cwd().resolve()
    try:
        rel = input_path.resolve().relative_to(cwd)
    except ValueError:
        rel = Path(input_path.name)
    out = cwd / DEFAULT_OUTPUT_DIR / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    return out
```


`python-obfuscator/python_obfuscator/cli/__init__.py:27`

```py
def main(
    input_path: Annotated[
        Path,
        typer.Option(
            ...,
            "--input",
            "-i",
            help="File to obfuscate",
            exists=True,
            dir_okay=False,
            readable=True,
        ),
```


```mermaid
flowchart TD
    N0_0["Nested local path"] --> N0_1["Preserve relative hierarchy"]
    N1_0["Outside file"] --> N1_1["Keep basename"]
```

## What to check

**Key insight** Two outside files with the same name can resolve to the same destination. The output location depends on the working directory. That behavior concerns local artifacts and has no connection to ZernFlow channel identity.

`python-obfuscator/python_obfuscator/cli/__init__.py:39`

```py
    ],
    stdout: Annotated[
        bool,
        typer.Option(
            "--stdout",
            help="Print obfuscated code to stdout instead of writing a file.",
        ),
    ] = False,
```


## Reading order

- [Understand the local file boundary](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`5575b7391b9ee6d7a2620ad9021b51391cfec689` · Python · MIT License

The source contains 48 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/python-obfuscator`.
