"""Build the study's searchable list of declarations and candidate gaps. Run from game root."""
from pathlib import Path
import subprocess as sp, re, json, collections, csv
book=Path('src.Rive/bicycle-kicks-remake')
pages=sorted((book/'markdown').glob('*.md'))
where=collections.defaultdict(set)
for page in pages:
    for token in set(re.findall(r'[A-Za-z_]\w*',page.read_text())):
        where[token].add(page.stem.split('-')[0])
groups={'runtime':['../rive-runtime/include/rive'],'renderer':['../rive-runtime/renderer/include/rive'],
        'web':['../rive-wasm/js/src'],'bridge':['../rive-wasm/wasm/src'],
        'wgpu':['../wgpu/wgpu/src/api']}
counts=collections.Counter()
miss=collections.Counter()
with (book/'media/declarations.tsv').open('w') as out:
    writer=csv.writer(out,delimiter='\t')
    writer.writerow(['area','source','line','kind','access','scope','name','signature','return or field type','chapters with token'])
    for area,roots in groups.items():
        args=['ctags','--output-format=json','--sort=no','--fields=+aKSn','--kinds-C++=+p','--languages=C++,TypeScript,Rust','-R','-f','-',*roots]
        task=sp.Popen(args,stdout=sp.PIPE,text=True)
        for line in task.stdout:
            item=json.loads(line)
            if item.get('_type')!='tag' or item['kind'] in ('local','parameter','namespace','label','import','alias','macroparam'):continue
            if item.get('access') in ('private','protected'):continue
            name=item['name']
            if not name or name.startswith('__anon'):continue
            matches=where.get(name,())
            writer.writerow([area,item['path'],item['line'],item['kind'],item.get('access','unknown'),item.get('scope',''),name,item.get('signature',''),item.get('typeref',''),','.join(sorted(matches))])
            counts[area]+=1
            if not matches:miss[area]+=1
        assert task.wait()==0
print(counts,miss)
help_text=sp.check_output(['rive','--help'],text=True,stderr=sp.STDOUT)
(book/'media/cli.txt').write_text(help_text)
