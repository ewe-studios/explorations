"""Compile the published example and run its SQL against the storefront fixtures."""
import json
import argparse
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def blocks(path, language):
    return re.findall(r'^```' + language + r'\n(.*?)^```', (ROOT/path).read_text(), re.M | re.S)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--worker', action='store_true', help='Bundle and exercise a local Worker with Miniflare')
    args = parser.parse_args()
    cases = []
    for slug in ['20-store', '21-friction', '22-loyalty']:
        for raw in blocks(f'markdown/{slug}.md', 'json'):
            if 'query' in json.loads(raw):
                cases.append(json.loads(raw))
    expected = [
        [['mug', 4, 4, 4500], ['tee', 2, 3, 7000]], [[5, 7, 11500]],
        [['blocked', 1], ['paid', 4], ['pending', 1], ['recovered', 1], ['unexplained', 1]],
        [[4, 3, 2, 1]], [['pending', 1], ['repeat', 1], ['single', 2]],
        [['tee', 1, 1, 99999]], [['mug', 4, 4, 4500], ['tee', 2, 3, 7000]],
    ]
    cases.extend([cases[0], cases[0]])
    stores = ['north'] * 5 + ['south', 'north']
    with tempfile.TemporaryDirectory(dir=ROOT, prefix='.rust-guide-') as folder:
        work = Path(folder)
        (work/'src').mkdir()
        for target, lang in [('Cargo.toml','toml'), ('src/lib.rs','rust')]:
            listing, = blocks('rust-revision.md',lang)
            (work/target).write_text(listing)
        (work/'src/main.rs').write_text('''
use cubebasin_guide::{Load, plan};
fn main() {
    for line in std::io::stdin().lines() {
        let (load, store): (Load, String) = serde_json::from_str(&line.unwrap()).unwrap();
        let p = plan(&load, &store).unwrap();
        println!("{}", serde_json::to_string(&(p.sql, p.store)).unwrap());
    }
}
''')
        # The stable compiler cannot use the machine's optional nightly dev backend.
        env = os.environ.copy()
        env.pop('CARGO_PROFILE_DEV_CODEGEN_BACKEND', None)
        def cargo(*args, **kwargs):
            return subprocess.run(['cargo', *args], cwd=work, env=env, check=True, text=True, **kwargs)
        cargo('test', '--lib')
        requests = '\n'.join(json.dumps(pair) for pair in zip(cases, stores, strict=True))
        plans = cargo('run', '--locked', '--quiet', input=requests, capture_output=True).stdout.splitlines()
        with sqlite3.connect(':memory:') as db:
            for file in ['fixture.sql','reports.sql']:
                db.executescript((ROOT/'shop'/file).read_text())
            for raw, body, want in zip(plans, cases, expected, strict=True):
                sql, store = json.loads(raw)
                cur = db.execute(sql, (store,))
                fields = body['query'].get('dimensions', []) + body['query']['measures']
                if [c[0] for c in cur.description] != fields or list(map(list, cur)) != want:
                    raise ValueError(f'Unexpected {store} report for {fields}')
        print('Seven scoped queries returned the expected order, aliases and values.', flush=True)
        cargo('build','--locked','--release','--lib','--target','wasm32-unknown-unknown')


        if args.worker:
            (work/'src/main.rs').unlink()
            subprocess.run(['worker-build','--release','--no-opt'], cwd=work, env=env, check=True)
            if not env.get('MINIFLARE_MODULE'):
                subprocess.run(['npm','install','--no-audit','--no-fund','--no-save',
                                '--include=optional','miniflare@4.20260730.0'], cwd=work, check=True)
            check_worker(work, cases, stores, expected)


def check_worker(work, cases, stores, expected):
    subprocess.run(['node', ROOT/'check_rust_worker.mjs', work],
                   input=json.dumps(list(zip(cases, stores, expected, strict=True))),
                   text=True, check=True, cwd=work)


if __name__ == '__main__':
    main()
