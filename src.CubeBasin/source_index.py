# /// script
# requires-python = ">=3.13,<3.14"
# dependencies = [
#   "tree-sitter==0.27.0", "tree-sitter-go==0.25.0",
#   "tree-sitter-javascript==0.25.0", "tree-sitter-python==0.25.0",
#   "tree-sitter-rust==0.24.2", "tree-sitter-typescript==0.23.2"
# ]
# ///
"""Build the offline declaration and file index. Run with uv run source_index.py."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import subprocess

from tree_sitter import Language, Parser
import tree_sitter_go as go
import tree_sitter_javascript as js
import tree_sitter_python as py
import tree_sitter_rust as rust
import tree_sitter_typescript as ts

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import PROJECTS, SOURCE, revision, EXTENSIONS

PARSERS = {}
for factory, extensions in [
    (ts.language_typescript,'ts mts cts'),(ts.language_tsx,'tsx'),
    (js.language,'js jsx mjs cjs'),(rust.language,'rs'),(go.language,'go'),(py.language,'py')
]:
    parser = Parser(Language(factory()))
    for ext in extensions.split():
        PARSERS[ext] = parser

FUNCTION = set('function_item function_signature_item function_declaration method_definition method_declaration method_signature function_definition generator_function_declaration'.split())
TYPES = set('struct_item trait_item enum_item type_item interface_declaration class_declaration abstract_class_declaration type_alias_declaration enum_declaration class_definition type_spec'.split())
MEMBERS = set('field_declaration field_definition public_field_definition property_signature enum_variant const_item static_item const_spec var_spec associated_type mod_item macro_definition'.split())
SCOPE = set('program source_file module export_statement lexical_declaration variable_declaration declaration_list class_body interface_body field_declaration_list enum_variant_list enum_body impl_item type_declaration const_declaration var_declaration decorated_definition block object_type struct_type interface_type field_declaration_list'.split())
ENV = re.compile(r'''(?:\benv\.|\bgetenv\(["']|\benviron(?:\.get\(|\[)["']|env::var\(["']|env!\(["']|os\.Getenv\(")([A-Z][A-Z_0-9]+)''')
FLAGS = re.compile(r'''(?:^|[ "'`(,=])(--[a-z][a-z-]{2,})\b''')
ROUTE = re.compile(r'''\b\w+\.(get|post|all|put|patch|delete|route|options|use)\(\s*['"`](/[^'"\n` ]*)['"`]''',re.I)
FALLBACK = re.compile(r'^(?:(?:pub|priv|export|async|public|private)\s+)*(?:fn|func|def|type|enum|struct|class|interface|message|service|rpc|function|CREATE (?:TABLE|INDEX|VIEW)(?: IF NOT EXISTS)?)\s+([\w.]+)|^([\w-]+)\s*\(\)\s*\{',re.I|re.M)
SENSITIVE = re.compile(r'(?i)\b(?:secret|password|token|api_?key|private_?key)\b\s*[:=]\s*["\x27`]|://\S+:\S+@|BEGIN .*PRIVATE KEY|[A-Za-z0-9+/=]{100,}')


def compact(s):
    line = ' '.join(s.split())
    return '[value omitted]' if SENSITIVE.search(line) else line


def text(node):
    return node.text.decode('utf-8','replace') if node else ''


def comment(node):
    prev = node.prev_named_sibling
    if prev is None or 'comment' not in prev.type or node.start_point.row-prev.end_point.row > 1:
        return ''
    doc = re.sub(r'(?m)^\s*(?://[/!]?|/\*+|\*+|#)\s?', '',text(prev)).strip(' /\n*')
    if re.search(r'Copyright|SPDX|https?://|@license|@ts-|eslint|licensed under|[\w.-]+@[\w.-]+\.',doc,re.I):
        return ''
    return compact(re.split(r'\.\s|\n\s*\n|\n@',doc)[0])[:240]


def declarations(node, raw, owner=''):
    for child in node.named_children:
        kind = child.type
        field = child.child_by_field_name
        name = text(field('name'))
        body = field('body')
        decl = child.parent if child.parent.type=='export_statement' else child
        if kind in SCOPE:
            if kind=='impl_item':
                yield from declarations(child,raw,text(field('type')))
            else:
                yield from declarations(child,raw,owner)
            continue
        if kind=='expression_statement' and child.named_child_count and child.named_children[0].type=='assignment':
            child=child.named_children[0]
            name=text(child.child_by_field_name('left'))
            body=child.child_by_field_name('right')
            if not name.isidentifier():
                continue
        elif kind=='variable_declarator':
            decl=child.parent
            if decl.parent and decl.parent.type=='export_statement':
                decl=decl.parent
            val=field('value')
            if val and val.type in ('arrow_function','function_expression'):
                body=val.child_by_field_name('body')
            elif val and val.type not in ('number','true','false','null'):
                body=val
        elif kind in TYPES:
            if kind=='type_alias_declaration':
                body=field('value')
                if body and body.type!='object_type' and len(body.text)<180:
                    body=None
            elif kind=='type_spec':
                body=field('type')
        elif kind in MEMBERS:
            val=field('value')
            if val and val.type not in ('integer_literal','float_literal','boolean_literal','number','true','false'):
                body=val
        elif kind not in FUNCTION:
            continue
        if not name or len(name)>160:
            continue
        start = decl.start_byte if decl.type=='export_statement' and kind!='variable_declarator' else child.start_byte
        sig = compact(raw[start:body.start_byte if body else child.end_byte].decode('utf-8','replace')).rstrip(' =')
        if kind=='variable_declarator' and decl.type=='export_statement':
            sig='export '+sig
        if len(sig)>520:
            sig=sig[:517]+'...'
        row = child.start_point.row+1
        desc = comment(decl)
        yield [row,owner,sig,desc]
        if kind in TYPES and body:
            yield from declarations(body,raw,name)


def extract(path,raw):
    ext=Path(path).suffix.lstrip('.')
    src=raw.decode('utf-8','replace')
    labels=[]
    mode='patterns'
    if ext in PARSERS:
        root=PARSERS[ext].parse(raw).root_node
        labels=list(declarations(root,raw))
        mode='partial parse' if root.has_error else 'syntax'
    else:
        for i,line in enumerate(src.splitlines(),1):
            if FALLBACK.match(line):
                labels.append([i,'',compact(line.split('{')[0])[:240],''])
    edges=[]
    for i,line in enumerate(src.splitlines(),1):
        for verb,route in ROUTE.findall(line):
            if len(route)<120:
                edges.append([i,verb.upper()+' '+route])
        for key in ENV.findall(line)+FLAGS.findall(line):
            edges.append([i,key])
    return [mode,labels,edges]


def repository(base,name):
    project=PROJECTS[name]
    rev=revision(project)
    git=['git','-C',str(base/name)]
    tree=subprocess.check_output(git+['ls-tree','-rz',rev]).split(b'\0')
    files={}
    with subprocess.Popen(git+['cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as process:
        for item in tree[:-1]:
            meta,p=item.split(b'\t',1)
            path=p.decode()
            flags,kind,oid=meta.split()
            ext=Path(path).suffix.lstrip('.')
            files[path]=None
            if kind!=b'blob' or flags==b'120000' or ext not in EXTENSIONS:
                continue
            process.stdin.write(oid+b'\n')
            process.stdin.flush()
            length=int(process.stdout.readline().split()[-1])
            raw=process.stdout.read(length)
            if process.stdout.read(1)!=b'\n':
                raise IOError(path)
            files[path]=extract(path,raw)
        process.stdin.close()
    if process.returncode:
        raise RuntimeError(name)
    return files


OMIT = re.compile(r'(?i)[\w.-]+@[\w.-]+\.|(?:AKIA|sk_live|ghp_|ghs_|xox[baprs]-|sk-proj-|BEGIN .{0,12}PRIVATE|[A-Za-z0-9_-]{64,})|://|<script|\*/|\$2[aby]\$')


def publish(name,files):
    out=PROJECTS[name]/'html'/'symbols.js'
    out.parent.mkdir(exist_ok=True)
    with out.open('w') as target:
        target.write('const sourceFiles = {\n')
        for key,entry in files.items():
            if entry:
                mode,labels,hints=entry
                for row in labels:
                    for j in (1,2,3):
                        if OMIT.search(row[j]) or SENSITIVE.search(row[j]):
                            row[j]='' if j==3 else '[omitted]'
                hints=[r for r in hints if not OMIT.search(r[1])]
                entry=[mode,labels,hints]
            target.write(json.dumps(key)+':'+json.dumps(entry,separators=(',',':'))+',\n')
        target.write('}\n')
    print(name,len(files),sum(len(v[1]) for v in files.values() if v),
          Counter(v[0] for v in files.values() if v),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=SOURCE)
    parser.add_argument('--project',choices=PROJECTS)
    args=parser.parse_args()
    for name in ([args.project] if args.project else PROJECTS):
        publish(name,repository(args.base,name))
