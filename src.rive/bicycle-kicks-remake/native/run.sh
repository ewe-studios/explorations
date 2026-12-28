#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
unset CARGO_PROFILE_DEV_CODEGEN_BACKEND CARGO_PROFILE_UAT_CODEGEN_BACKEND
exec cargo run --locked --release --manifest-path native/Cargo.toml -- "$@"
