"""Compile a book exercise against the exact dependencies Cargo selected."""
from pathlib import Path
import os,json,subprocess
os.chdir(Path(__file__).resolve().parents[1])
env=os.environ.copy()
for key in ('CARGO_PROFILE_DEV_CODEGEN_BACKEND','CARGO_PROFILE_UAT_CODEGEN_BACKEND'):
    env.pop(key,None)
build=subprocess.check_output(['cargo','build','--release','--locked','--manifest-path','native/Cargo.toml','--message-format=json'],text=True,env=env)
deps={}
for line in build.splitlines():
    row=json.loads(line)
    if row['reason']!='compiler-artifact':continue
    name=row['target']['name']
    if name in ('glam','fontdue','bytemuck'):
        deps[name]=next(p for p in row['filenames'] if p.endswith('.rlib'))
assert len(deps)==3
Path('build').mkdir(exist_ok=True)
cmd=['rustc','--edition=2024','-O','design/live_cost.rs','-o','build/live_cost','-L','dependency='+str(Path(deps['glam']).parent)]
for key,path in deps.items():cmd+=['--extern',key+'='+path]
subprocess.run(cmd,check=True,env=env)
with open('build/live-cost.csv','w') as f:
    subprocess.run(['build/live_cost'],check=True,stdout=f)
