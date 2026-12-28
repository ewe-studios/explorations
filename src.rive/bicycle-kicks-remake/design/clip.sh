#!/bin/sh
# Capture the actual test inputs, render the same scene offscreen and mix the cue log.
set -eu
cd "$(dirname "$0")/.."
mkdir -p build
test ! -e Capture.luau
cp design/Capture.luau Capture.luau
trap 'rm -f Capture.luau' EXIT
rive . --verify
rive inspect . --summary >/dev/null
rive . --test > build/capture.log 2>&1
rm Capture.luau
trap - EXIT
rive . --verify
rive inspect . --summary >/dev/null
python3 - <<'PY'
from pathlib import Path
import re
s=Path('build/capture.log').read_text()
for scene,count in [('street',288),('match',144)]:
    b=bytes.fromhex(''.join(re.findall('POSE '+scene+' ([0-9a-f]{152})',s)))
    assert len(b)==count*304,(scene,len(b))
    Path('build/'+scene+'.bin').write_bytes(b)
PY
cargo build --locked --manifest-path design/shader-check/Cargo.toml
for name in ${1:-match street}; do
    case "$name" in
        street) export STREET=1 ;;
        match) unset STREET ;;
        *) exit 2 ;;
    esac
    DYLD_LIBRARY_PATH="${DRIVER_DIR:-${DYLD_LIBRARY_PATH:-}}" REPLAY="build/$name.bin" design/shader-check/target/debug/shader-check
    ffmpeg -loglevel error -y -f rawvideo -pixel_format rgba -video_size 1280x720 -framerate 24 -i build/$name.rgba -an -c:v libx264 -crf 16 -pix_fmt yuv420p build/$name.mp4
    rm build/$name.rgba
done
python3 design/mix.py
