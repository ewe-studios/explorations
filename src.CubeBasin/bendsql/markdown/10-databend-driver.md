# databend-driver

Databend Driver Node.js Binding

Source `bendsql/bindings/nodejs/package.json:1`. This page covers `bindings/nodejs` at `e01f9b1a7e28`.

## Where the code lives

`bindings/nodejs/index.js`, `bindings/nodejs/src/lib.rs`, `bindings/nodejs/build.rs`, `bindings/nodejs/generated.js`, `bindings/nodejs/src/error.rs`, `bindings/nodejs/scripts/header.js`.

Selected declarations and module names in source order include `RowsStream`, `ValueOptions`, `Client`, `BindValue`, `Connection`, `ConnectionInfo`, `Value`, `NumberValue`, `Schema`, `Field`, `RowIterator`, `RowIteratorExt`, `RowOrStats`, `Row`, `ServerStats`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["bindings/nodejs"] --> N2["package.json"] --> N3["databend-driver"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-nodejs`, `databend-python`, `bendsql`.



```mermaid
flowchart TD
    N0["databend-nodejs"] --> N1["databend-driver"]
```

## Read the implementation

Source `bendsql/bindings/nodejs/index.js:19`

```js
const { Readable } = require("node:stream");

const { Client, RowIterator } = require("./generated.js");
```

Source `bendsql/bindings/nodejs/src/lib.rs:18`

```rs
mod error;

use chrono::{NaiveDate, NaiveDateTime, NaiveTime};
use databend_driver::{LoadMethod, Param};
```

Source `bendsql/bindings/nodejs/index.js:23`

```js
class RowsStream extends Readable {
  constructor(reader, options) {
    super({ objectMode: true, ...options });
    this.reader = reader;
```

## Verification

Start with `bindings/nodejs/tests/binding.feature`, `bindings/nodejs/tests/binding.js`, `bindings/nodejs/tests/cloud/dsn.js`, `bindings/nodejs/tests/data`.

Declared script names include `build`, `build:debug`, `docs`, `format`, `test`, `test:types`, `test:cloud`, `prepublishOnly`.

**Change impact.** Check the contract in `databend-nodejs` when changing `databend-driver`. A package test can pass while its caller still expects the earlier interface.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](11-databend-python.md)
