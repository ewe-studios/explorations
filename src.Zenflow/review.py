"""Check the guide against local checkouts. Requires Python 3, Git and Ruby with Psych."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = Path(sys.argv[1] if len(sys.argv) > 1 else '/Volumes/MacSSD/GitSources/src.Zernio')
errors = []


def check(condition, label):
    if not condition:
        errors.append(label)


def git(repo, *args):
    return subprocess.check_output(['git', '-C', SOURCE / repo, *args], text=True).strip()


def contract():
    # Ruby's safe YAML loader resolves aliases in the bundled OpenAPI document.
    data = subprocess.check_output([
        'ruby', '-ryaml', '-rjson', '-e',
        'puts JSON.generate(YAML.safe_load_file(ARGV[0], aliases: true))',
        SOURCE / 'zernio-python/openapi.yaml',
    ])
    return json.loads(data)


def verify_repositories():
    repos = {p.name for p in SOURCE.iterdir() if (p/'.git').exists()}
    check(repos == {p.parent.name for p in ROOT.glob('*/exploration.md')}, 'Repository inventory')
    excerpts = 0
    cache = {}
    for repo in sorted(repos):
        folder = ROOT / repo
        rev = git(repo, 'rev-parse', 'HEAD')
        check(rev in (folder/'spec.md').read_text(), repo + ' revision')
        check(git(repo, 'remote', 'get-url', 'origin') in (folder/'exploration.md').read_text(), repo + ' origin')
        files = git(repo, 'ls-files').splitlines()
        check(f'{len(files):,} tracked files' in (folder/'markdown/README.md').read_text(), repo + ' inventory')
        chapters = list((folder/'markdown').glob('[0-9]*.md'))
        cited = set()
        for p in chapters:
            text = p.read_text()
            pattern = r'`([\w.()\[\]/-]+):(\d+)`\n\n```\w*\n(.*?)\n```'
            for path, line, snippet in re.findall(pattern, text, re.S):
                if path not in cache:
                    cache[path] = (SOURCE / path).read_text().splitlines()
                start = int(line) - 1
                actual = cache[path][start:start+len(snippet.splitlines())]
                check('\n'.join(actual).rstrip() == snippet, f'{p.name}: {path}:{line}')
                excerpts += 1
                if path.startswith(repo + '/'):
                    cited.add(path)
        print(f'{repo:36} {len(files):7} files  {len(chapters):3} chapters  {len(cited):3} files excerpted')
    print(excerpts, 'line-based excerpts')


def entries(repo, glob):
    result = {}
    for p in (ROOT/repo/'markdown').glob(glob):
        for name, value in re.findall(r'^## ([^\n]+)\n\n```text\n(.*?)\n```', p.read_text(), re.M | re.S):
            check(name not in result, 'Duplicate entry ' + name)
            result[name] = value
    return result


def verify_v1():
    spec = contract()
    rows = entries('zernio-api', '[0-9][0-9]-*.md')
    models = entries('zernio-api', '1??-models.md')
    src = (SOURCE/'zernio-python/openapi.yaml').read_text().splitlines()
    operations = {}
    for route, methods in spec['paths'].items():
        for method, op in methods.items():
            if method == 'parameters':
                continue
            name = op['operationId']
            operations[name] = method.upper() + ' ' + route
            value = rows.get(name, '')
            check(value.startswith(operations[name]+'\n'), name + ' route')
            rules = op.get('security', spec['security'])
            auth = ' or '.join(' and '.join(r) or 'anonymous' for r in rules) or 'no scheme declared'
            check('Security  ' + auth in value.splitlines(), name+' credentials')
            check(('Deprecated  true' in value.splitlines()) == bool(op.get('deprecated')), name+' deprecation')
            loc = re.search(r'Source  zernio-python/openapi.yaml:(\d+)', value)
            check(loc and name in src[int(loc[1])-1], name + ' source line')
            for arg in methods.get('parameters', []) + op.get('parameters', []):
                if '$ref' in arg:
                    arg = spec['components']['parameters'][arg['$ref'].split('/')[-1]]
                prefix = arg['in']+' '+arg['name']+('' if arg.get('required') else '?')+'  '
                check('\n'+prefix in value, name+' '+prefix)
            for code in op['responses']:
                check('\n'+code+'  ' in value, name+' status '+code)
    check(set(rows) == set(operations), 'Version 1 operation set')
    check(set(models) == set(spec['components']['schemas']), 'Model inventory')
    for name, schema in spec['components']['schemas'].items():
        value = models.get(name, '')
        for field in schema.get('properties', {}):
            needle = field+('' if field in schema.get('required', []) else '?')+': '
            check(needle in value, name+' field '+needle)
    print(len(operations), 'version 1 operations,', len(models), 'models')
    routes = (ROOT/'zernio-api/markdown/126-events.md').read_text()
    callbacks = re.findall(r'^- `([^`]+)` · `([^`]+)` · (.+) · line (\d+)$', routes, re.M)
    check(len(callbacks) == len(spec['webhooks']), 'Callback count')
    check({row[0] for row in callbacks} == set(spec['webhooks']), 'Callback names')
    for key, identifier, link, line in callbacks:
        op = spec['webhooks'][key]['post']
        schema = op['requestBody']['content']['application/json']['schema']
        check(src[int(line)-1].strip() == key+':', key+' line')
        check(identifier == op['operationId'] and set(op['responses']) == {'200'}, key+' handler')
        if '$ref' in schema:
            model = schema['$ref'].split('/')[-1]
            check(link.startswith('['+model+']('), key+' model')
            target = ROOT/'zernio-api/markdown'/link.split('(')[-1].rstrip(')')
            check(('## '+model) in target.read_text().splitlines(), key+' model link')
        else:
            check(', '.join(schema['properties']) in link, key+' inline fields')
    print(len(callbacks), 'webhook declarations')
    rust = json.loads((SOURCE/'zernio-rust/openapi.yaml').read_text())
    pairs = lambda api: {(p, m, v['operationId']) for p, item in api['paths'].items()
                         for m, v in item.items() if m != 'parameters'}
    check(pairs(rust) == pairs(spec), 'Rust and Python method, route and operation sets')


def verify_clients():
    path = 'src/v2/generated/operations.gen.ts'
    ops = (SOURCE/'zernio-node'/path).read_text().splitlines()
    mapped = (ROOT/'zernio-node/markdown/02-v2.md').read_text().splitlines()
    names = set()
    for i, line in enumerate(ops, 1):
        match = re.match(r"  (\w+): \{ method: '(\w+)', path: '([^']+)'", line)
        if match:
            name, method, route = match.groups()
            names.add(name)
            row = f'{i}  {name}  {method} {route}'
            if 'idempotencyRequired: true' in line:
                row += '  required key'
            if 'cursor:' in line:
                row += '  cursor'
            check(row in mapped, 'Node '+row)
    check(len(names) == sum(bool(re.match(r'^\d+  ', l)) for l in mapped), 'Node inventory')
    commands = entries('zernio-cli', '[01]?-commands.md')
    path = 'src/commands/operations.gen.ts'
    definitions = set()
    for i, line in enumerate((SOURCE/'zernio-cli'/path).read_text().splitlines(), 1):
        if not line.strip().startswith('{"operationId"'):
            continue
        op = json.loads(line.strip().rstrip(','))
        name = op['command']
        definitions.add(name)
        body = commands.get(name, '').splitlines()
        check(body[:2] == [op['route'], op['operationId']], name+' command')
        check(f'zernio-cli/{path}:{i}' in body, name+' source')
        for key in op['positionals']:
            check('positional '+key in body, name+' '+key)
        for opt in op['options']:
            flag = '--'+opt['flag']+('' if opt['required'] else '?')
            prefix = flag+'  '+opt['kind']+' in '+opt['in']
            check(any(l.startswith(prefix) for l in body), name+' '+flag)
        for field, label in [('paged', 'Paged result  --all'), ('job', 'Job operation  --wait')]:
            check((label in body) == bool(op[field]), name+' '+field)
        if op.get('rawBodyFlag'):
            check('Raw body flag --'+op['rawBodyFlag'] in body, name+' raw body')
    check(set(commands) == definitions, 'Command inventory')
    legacy = (ROOT/'zernio-cli/markdown/21-dispatch.md').read_text()
    v1 = set()
    for p in (SOURCE/'zernio-cli/src/v1').glob('*.ts'):
        if p.name == 'register.ts':
            continue
        text = p.read_text()
        matches = list(re.finditer(r"\.command\(\s*'([^']+)'", text))
        check(len(matches) == text.count('.command('), p.name+' command syntax')
        if not matches:
            continue
        section = legacy.split('### '+p.name+'\n')[1].split('```')[1].splitlines()
        for idx, m in enumerate(matches):
            v1.add(m[1].split()[0])
            stop = matches[idx+1].start() if idx+1 < len(matches) else len(text)
            segment = text[m.end():stop]
            flags = re.findall(r"\.option\(\s*'([^']+)'", segment)
            check(len(flags) == segment.count('.option('), m[1]+' flag syntax')
            row = str(text[:m.start()].count('\n')+1)+'  '+m[1]+''.join(' --'+x for x in flags)
            check(row in section, m[1]+' legacy flags')
    aliases = (SOURCE/'zernio-cli/src/v1/legacy.gen.ts').read_text()
    check(v1 == set(re.findall(r'^  "([^"]+)":', aliases, re.M)), 'Legacy alias names')
    print(len(v1), 'version 1 command registrations')
    print(len(names), 'version 2 Node operations,', len(definitions), 'generated commands')


def verify_app():
    app = SOURCE/'zernflow'
    folder = ROOT/'zernflow/markdown'
    chapters = '\n'.join(p.read_text() for p in folder.glob('[0-9]*.md'))
    handlers = set()
    for path in (app/'app/api').rglob('route.ts'):
        for method in re.findall(r'^export async function (\w+)\(', path.read_text(), re.M):
            handlers.add(f'{method} /{path.parent.relative_to(app/"app")}')
    check(handlers == set(re.findall(r'^## (\w+ /api/.*)$', chapters, re.M)), 'Local route set')
    exports = set()
    for path in (app/'lib').rglob('*.ts'):
        if not path.name.endswith('.test.ts'):
            exports.update(re.findall(r'^export (?:async )?(?:function|const|type|interface|class) (\w+)', path.read_text(), re.M))
    missing = exports - set(re.findall(r'\w+', chapters))
    print(len(handlers), 'local handlers,', len(exports), 'named library declarations. Missing mentions:', sorted(missing))
    check(not missing, 'Library declarations missing from chapters')


if __name__ == '__main__':
    verify_repositories()
    verify_app()
    verify_clients()
    verify_v1()
    for issue in errors[:30]:
        print('Mismatch:', issue)
    if errors:
        sys.exit(f'{len(errors)} mismatches')
    print('Source checks passed. Review control flow manually.')
