"""Show direct evidence separately from same-name mentions for the native runtime."""
from pathlib import Path
import csv, collections, json, subprocess, re
book = Path('src.Rive/bicycle-kicks-remake')
media = book/'media'
root = Path('../rive-runtime')
files = sorted(p for folder in ['include','src'] for p in (root/folder).rglob('*')
               if p.is_file() and p.suffix in {'.hpp','.h','.cpp','.inl','.mm'})
hits = collections.defaultdict(list)
with (media/'excerpts.tsv').open() as f:
    for chapter,block,lang,path,a,b,multi in list(csv.reader(f,delimiter='\t'))[1:]:
        if lang == 'cpp':
            hits[Path(path)].append((int(a),int(b),chapter.split('-')[0],multi=='True'))
def chapters(refs):
    return ','.join(sorted(set(chapter+('?' if multi else '') for a,b,chapter,multi in refs)))
with (media/'runtime-files.tsv').open('w') as out:
    w=csv.writer(out,delimiter='\t')
    w.writerow(['file','lines','generated directory','first matching excerpt chapters (? = ambiguous)','ranges'])
    for p in files:
        w.writerow([p,len(p.read_bytes().splitlines()),'generated' in p.parts,chapters(hits[p]),
                    ','.join(f'{a}-{b}' for a,b,_,_ in hits[p])])
args=['ctags','--output-format=json','--sort=no','--fields=+aKSn','--kinds-C++=+p','--languages=C++','-R','-f','-',str(root/'include'),str(root/'src')]
task=subprocess.Popen(args,stdout=subprocess.PIPE,text=True)
tokens=collections.defaultdict(set)
for p in (book/'markdown').glob('*.md'):
    prose=re.sub(r'^```.*?^```','',p.read_text(),flags=re.M|re.S)
    for name in set(re.findall(r'[A-Za-z_]\w*',prose)):
        tokens[name].add(p.stem.split('-')[0])
count=collections.Counter()
with (media/'runtime-functions.tsv').open('w') as out:
    w=csv.writer(out,delimiter='\t')
    w.writerow(['source','line','kind','access as parsed','scope','name','signature','excerpt includes first line (? = ambiguous)','same name outside code fences'])
    for line in task.stdout:
        t=json.loads(line)
        if t.get('kind') not in ('function','prototype'): continue
        path,n,name=Path(t['path']),t['line'],t['name']
        access=t.get('access','unclassified')
        count[access]+=1
        w.writerow([path,n,t['kind'],access,t.get('scope',''),name,t.get('signature',''),
                    chapters(r for r in hits[path] if r[0]<=n<=r[1]),','.join(sorted(tokens[name]))])
assert task.wait()==0
print(len(files),'files,',sum(bool(hits[p]) for p in files),'with a first matching excerpt.',count)
