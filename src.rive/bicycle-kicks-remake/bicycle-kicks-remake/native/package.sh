#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
unset CARGO_PROFILE_DEV_CODEGEN_BACKEND CARGO_PROFILE_UAT_CODEGEN_BACKEND
cargo build --locked --release --manifest-path native/Cargo.toml
app="build/Sunbreak Park.app"
mkdir -p "$app/Contents/MacOS"
cp native/target/release/sunbreak "$app/Contents/MacOS/sunbreak"
cat > "$app/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleExecutable</key><string>sunbreak</string>
<key>CFBundleName</key><string>Sunbreak Park</string>
<key>CFBundleDisplayName</key><string>Sunbreak Park</string>
<key>CFBundleIdentifier</key><string>local.sunbreak.park</string>
<key>CFBundleVersion</key><string>1</string>
<key>CFBundleShortVersionString</key><string>0.1.0</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>NSHighResolutionCapable</key><true/>
<key>LSApplicationCategoryType</key><string>public.app-category.sports-games</string>
</dict></plist>
PLIST
plutil -lint "$app/Contents/Info.plist"
codesign --force --sign - "$app"
codesign --verify --strict "$app"
