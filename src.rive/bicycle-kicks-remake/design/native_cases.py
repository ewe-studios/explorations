"""Run upstream cases against the core runtime with TESTING consistently enabled."""
import native_lab as lab
from concurrent.futures import ThreadPoolExecutor
import subprocess
lab.out = lab.root/'build/text-cases'
lab.out.mkdir(parents=True,exist_ok=True)
tests = lab.runtime/'tests/unit_tests'
deps = lab.root/'build/native-deps'
lab.compiler += ['-DWITH_RIVE_TEXT','-DWITH_RIVE_LAYOUT','-DYOGA_EXPORT=', '-I'+str(deps/'yoga'), '-I'+str(deps/'bidi/Headers')]
lab.compiler += subprocess.check_output(['pkg-config','--cflags','harfbuzz'],text=True).split()
bidi = lab.out/'bidi.o'
subprocess.run(['/usr/bin/clang','-DSB_CONFIG_UNITY','-I'+str(deps/'bidi/Headers'),'-c',deps/'bidi/Source/SheenBidi.c','-o',bidi],check=True)
# Guard test-only accessors to the disabled canvas.
lab.compiler.insert(1, '-I'+str(lab.out))
(lab.out/'rive').mkdir(exist_ok=True)
header = 'rive/layer_mask.hpp'
source = (lab.runtime/'include'/header).read_text()
marker = '#ifdef TESTING\n  // How many times this mask'
assert source.count(marker) == 1
(lab.out/header).write_text(source.replace(marker,marker.replace('#ifdef TESTING','#if defined(TESTING) && defined(RIVE_CANVAS)')))
lab.compiler += ['-DTESTING','-I'+str(lab.runtime/'tests/include')]
lab.compiler.extend(['-I'+str(lab.runtime/folder) for folder in ['tests','renderer/include']])
names = """
aabb angular_gradient animation_state_instance
artboard_instance_sharing artboard_redraw
binary_reader bind_walk_skip bindable_property_instances blend_accumulator
block_allocated_stack bound_bones bounds child_iterator
clone_data_binds color contour_measure cubic_value
dash data_bind_container data_bind_sharing data_bind_target_value
data_binding_blobs default_state_machine
fade_dirt linear_animation_instance
linear_animation listener_input_value mat2d nested_input path_composer_rebuild
path_measure raw_path rounded_rect_path settled_layers skinned_vertex_weight
skinned_winding state_machine_action_vm_sync
state_machine_input state_machine_unresolved_interpolator
""".split()
main = lab.out/'main.cpp'
main.write_text('#define CATCH_CONFIG_MAIN\n#include "catch.hpp"\n')
files = [main,lab.runtime/'utils/no_op_factory.cpp',tests/'runtime/rive_testing.cpp']
files.extend(tests/'runtime'/(name+'_test.cpp') for name in names)
files.extend(sorted((deps/'yoga/yoga').rglob('*.cpp')))
def build_test(p):
    obj = lab.out/(p.stem+'.case.o')
    subprocess.run(lab.compiler+['-D_RIVE_INTERNAL_','-c',p,'-o',obj],check=True)
    return obj
with ThreadPoolExecutor(8) as pool:
    results = pool.map(lab.compile_group,[lab.sources[i:i+16] for i in range(0,len(lab.sources),16)])
    objects = [obj for group in results for obj in group]
    assert None not in objects
    (lab.out/'objects').write_text('\n'.join(map(str,objects)))
    objects.extend(pool.map(build_test,files))
binary = lab.out/'suite'
subprocess.run(lab.compiler+objects+[bidi]+subprocess.check_output(['pkg-config','--libs','harfbuzz'],text=True).split()+['-o',binary],check=True)
report = lab.root/'src.Rive/bicycle-kicks-remake/media/native-results.xml'
run = subprocess.run([binary,'-r','xml'],cwd=tests,stdout=subprocess.PIPE,text=True)
xml = run.stdout.replace(str(lab.runtime)+'/', 'rive-runtime/')
report.write_text(xml)
print(xml.splitlines()[-3:])
run.check_returncode()
