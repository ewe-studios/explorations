"""Build a small feature-disabled Rive host in the project's build directory."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess, os, hashlib
root = Path(__file__).resolve().parents[1]
os.chdir(root)
runtime = root.parent / 'rive-runtime'
out = root / 'build/runtime'
out.mkdir(parents=True,exist_ok=True)
compiler = [os.environ.get('CXX','/usr/bin/clang++'), '-std=c++17','-O0','-g0','-I'+str(runtime/'include')]
sources = sorted((runtime/'src').rglob('*.cpp'))
def compile_group(group):
    name = str(group[0].relative_to(runtime/'src')).replace('/','_')
    unit = out / name
    unit.write_text(''.join(f'#include "{p}"\n' for p in group))
    obj = unit.with_suffix('.o')
    attempt = subprocess.run(compiler+['-D_RIVE_INTERNAL_','-c',unit,'-o',obj],capture_output=True)
    if not attempt.returncode:
        return [obj]
    if len(group)>1:
        mid = len(group)//2
        return compile_group(group[:mid])+compile_group(group[mid:])
    print(attempt.stderr.decode()[:800],flush=True)
    return [None]
if __name__ == '__main__':
    with ThreadPoolExecutor(8) as pool:
        results = pool.map(compile_group,[sources[i:i+16] for i in range(0,len(sources),16)])
        objects = [obj for group in results for obj in group]
    assert None not in objects
    print(len(sources),'sources compiled into',len(objects),'objects')
    (out/'objects').write_text('\n'.join(map(str,objects)))
    subprocess.run(compiler+['design/native_lab.cpp',runtime/'utils/no_op_factory.cpp',*objects,'-o',out/'lab'],check=True)
    game = root/'81d175dcbcba3b321f014efdd2a4a13ff7d2ed97c809503e5df8c8fecddccd63.riv'
    assert hashlib.sha256(game.read_bytes()).hexdigest() == game.stem
    subprocess.run([out/'lab',game],check=True)
