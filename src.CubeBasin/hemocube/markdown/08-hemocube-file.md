# hemocube.file

Loads model definitions for the Blood implementation.

Source `hemocube/pkg/file/package.blood:1`. This page covers `pkg/file` at `e67e6217b0ad`.

## Where the code lives

`pkg/file/file.blood`, `pkg/file/tokens.blood`.

Selected declarations and module names in source order include `Loaded`, `BadFile`, `load`, `Unsupported`, `Sort`, `Token`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["pkg/file"] --> N2["package.blood"] --> N3["hemocube.file"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `hemocube`.

Other manifests here that declare this name include `hemocube.app`, `hemocube.tests`.

Declared dependencies include `hemocube`, `yaml`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["hemocube.app"] --> N1["hemocube.file"] --> N2["hemocube"]
```

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `pkg/file/file.blood` · 25 matches
- `pkg/file/tokens.blood` · 12 matches

## Read the implementation

Source `hemocube/pkg/file/file.blood:8`

```blood
pub struct Loaded {
    pub cubes: Vec<hemocube.CubeDef>,
    /// Each member left out, and why. Nothing is dropped without a line here.
    pub skipped: Vec<str>,
```

Source `hemocube/pkg/file/tokens.blood:4`

```blood
pub struct Unsupported { pub why: str }

@derive(Copy, std.Eq, std.Show)
pub enum Sort { Word, Number, Str, Mark }
```

Source `hemocube/pkg/file/file.blood:14`

```blood
pub struct BadFile { pub faults: Vec<str> }

/// A measure's text, kept until every plain measure is known, since a ratio names others.
priv struct Late { cube: str, name: str, text: str, title: str, about: str, synonyms: Vec<str> }
```

## Verification

**Change impact.** Check the contract in `hemocube.app` when changing `hemocube.file`. A package test can pass while its caller still expects the earlier interface.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Next chapter](09-hemocube-host.md)
