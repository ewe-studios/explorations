#!/bin/bash
set -eu
mkdir -p build/native-deps
cd build/native-deps
fetch_native_source() {
  local dir="$1" project="$2" ref="$3" hash="$4"
  if ! test -f "$dir.tar.gz"; then
    curl -fsSL "https://codeload.github.com/$project/tar.gz/$ref" -o "$dir.tar.gz"
  fi
  echo "$hash  $dir.tar.gz" | shasum -a 256 --check
  mkdir -p "$dir"
  tar -xzf "$dir.tar.gz" --strip-components=1 -C "$dir"
}
fetch_native_source yoga rive-app/yoga refs/tags/rive_yoga_b40b7659aa14 0048465a5d12ab6d4d2e95e4eb2b38bf6e888f2f0fd4cf6f19fafa26fa9ebd07
fetch_native_source bidi Tehreer/SheenBidi refs/tags/v2.6 f538f51a7861dd95fb9e3f4ad885f39204b5c670867019b5adb7c4b410c8e0d9
fetch_native_source hydrogen luigi-rosso/libhydrogen rive_0_2 f7bfe93a90ac4e5caa7591884f8e33e136da5dabfd78aa3fca3a906f7335f865
