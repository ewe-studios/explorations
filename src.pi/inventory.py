"""Refresh the pinned source map from a local Pi checkout."""
import json
from pathlib import Path
import re
import subprocess
import sys

guide = Path(__file__).resolve().parent / "pi"
source = Path(sys.argv[1]).resolve()
revision = re.search(r"^revision: (\w+)$", (guide / "exploration.md").read_text(), re.M)[1]


def git(*args):
    return subprocess.check_output(["git", "-C", source, *args], text=True).strip()


def read(path):
    return json.loads(git("show", f"{revision}:{path}"))


def link(name, path):
    return f"[{name}](https://github.com/earendil-works/pi/tree/{revision}/{path})"


files = git("ls-tree", "-r", "--name-only", revision).splitlines()
rows = [
    "# Pi source map",
    "",
    f"Generated from Git revision `{revision[:10]}`. Counts include tests, assets and configuration tracked under each directory.",
    "",
    "## Packages and applications",
    "",
    "The last two columns reflect direct workspace declarations in dependencies and devDependencies. They omit external modules and peer dependencies. See [the deployment map](16-deployment.md) for indirect use at runtime.",
    "",
    "| Directory | Files | Responsibility | Runtime | Development |",
    "| --- | --- | --- | --- | --- |",
]
native = {"apps/roam-mac": "SwiftUI and WebKit desktop host", "apps/roam-windows": "WinUI and WebView2 desktop host"}
folders = sorted({"/".join(p.split("/")[:2]) for p in files if p.startswith(("apps/", "packages/")) and p.count("/") >= 2})
packages = {p: read(p + "/package.json") for p in folders if p not in native}
names = {data["name"]: p.split("/")[1] for p, data in packages.items()}
for p in folders:
    data = packages.get(p, {})
    purpose = native.get(p) or data.get("description") or "Behavioral evaluations for the coding agent"
    deps = sorted(names[d] for d in data.get("dependencies", {}) if d in names)
    dev = sorted(names[d] for d in data.get("devDependencies", {}) if d in names)
    count = sum(f.startswith(p + "/") for f in files)
    rows.append(f"| {link(p, p)} | {count} | {purpose} | {', '.join(deps) or '—'} | {', '.join(dev) or '—'} |")

plugins = [p for p in files if re.fullmatch(r"apps/roam/plugins/[^/]+/plugin.json", p)]
rows.extend(["", f"## {len(plugins)} built-in Roam plugins", "",
             "Descriptions and direct requirements come from each plugin manifest. A manifest describes available code. The active set depends on policy and installation.", "",
             "| Plugin | Purpose | Requires |", "| --- | --- | --- |"])
for path in plugins:
    data = read(path)
    folder = path.rsplit("/", 1)[0]
    requires = ", ".join(data.get("requires", [])) or "—"
    rows.append(f"| {link(data['name'], folder)} | {data['description']} | {requires} |")
(guide / "markdown/06-inventory.md").write_text("\n".join(rows) + "\n")
