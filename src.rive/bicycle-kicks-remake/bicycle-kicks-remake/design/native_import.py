"""Import full game data with the external-provider configuration."""
import native_lab as lab
from concurrent.futures import ThreadPoolExecutor
import subprocess, hashlib
out=lab.out=lab.root/'build/full-import'
out.mkdir(parents=True,exist_ok=True)
hydrogen=lab.root/'build/native-deps/hydrogen'
lab.compiler.extend(['-DWITH_RIVE_SCRIPTING','-DRIVE_EXTERNAL_SCRIPT_PROVIDERS','-I'+str(hydrogen)])
base=lab.runtime/'src'
sources=[p for p in lab.sources if p.relative_to(base).parts[0] not in ('lua','wasm') and p.name!='linked_engines.cpp']
sources.append(base/'wasm/wasm_ffi_common.cpp')
subprocess.run(['/usr/bin/clang','-c',hydrogen/'libhydrogen.c','-o',out/'verify.o'],check=True)
with ThreadPoolExecutor(8) as pool:
    results=pool.map(lab.compile_group,[sources[i:i+16] for i in range(0,len(sources),16)])
    objects=[obj for group in results for obj in group]
    assert None not in objects
    (out/'objects').write_text('\n'.join(map(str,objects)))
subprocess.run(lab.compiler+['design/native_import.cpp',lab.runtime/'utils/no_op_factory.cpp',out/'verify.o',*objects,'-o',out/'read'],check=True)
game=next(lab.root.glob('81d175dc*.riv'))
assert hashlib.sha256(game.read_bytes()).hexdigest()==game.stem
subprocess.run([out/'read',game],check=True)
