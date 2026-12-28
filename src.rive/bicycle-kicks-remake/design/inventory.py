"""Read metadata from the supplied runtime export using the sibling runtime registry."""
from pathlib import Path
import json
import re
import struct
import sys

root = Path(__file__).resolve().parents[1]
registry = root.parent / 'rive-runtime/include/rive/generated'
types, constants, fields = {}, {}, {}
for header in registry.rglob('*_base.hpp'):
    src = header.read_text()
    name = re.search(r'class (\w+)Base\s*:', src)
    if not name:
        continue
    for key, value in re.findall(r'uint16_t (\w+)\s*=\s*(\d+);', src):
        if key == 'typeKey':
            types[int(value)] = name[1]
        constants[name[1] + 'Base::' + key] = int(value)

pending = []
for line in (registry/'core_registry.hpp').read_text().split('static int propertyFieldId')[1].splitlines():
    case = re.search(r'case (\w+::\w+PropertyKey):', line)
    if case:
        pending.append(case[1])
    result = re.search(r'return Core(\w+)Type::id;', line)
    if result:
        for key in pending:
            if key in constants:
                fields[constants[key]] = (key.split('::')[1][:-11], result[1])
        pending.clear()

data = Path(sys.argv[1]).read_bytes()
assert data[:4] == b'RIVE'
offset = 4

def read(n):
    global offset
    offset += n
    assert offset <= len(data)
    return data[offset-n:offset]

def uint():
    value = 0
    for shift in range(0, 70, 7):
        b = read(1)[0]
        value |= (b & 127) << shift
        if b < 128:
            return value
    raise ValueError(offset)

print('Version', uint(), uint(), 'file id', uint())
keys = list(iter(uint, 0))
for index, key in enumerate(keys):
    if index % 4 == 0:
        bits = int.from_bytes(read(4), 'little')
    fields.setdefault(key, (str(key), ['Uint','Bytes','Double','Color'][bits & 3]))
    bits >>= 2

records=[]
while offset < len(data):
    start = offset
    kind = uint()
    props = {}
    properties=[]
    while True:
        key_at=offset
        key=uint()
        if key==0:break
        value_at=offset
        label, tag = fields[key]
        if tag in ('Bytes', 'String'):
            raw = read(uint())
            value = raw.decode(errors='replace')[:100] if tag == 'String' else (len(raw),raw[:6].hex())
        elif tag == 'Double':
            value = struct.unpack('<f', read(4))[0]
        elif tag == 'Color':
            value = read(4).hex()
        elif tag == 'Bool':
            value = read(1)[0]
        else:
            value = uint()
        props[label] = value
        shown = value
        if tag == 'Bytes':
            shown = f'{len(raw)} bytes at offset {offset-len(raw)}'
        if tag == 'String':
            shown = raw.decode(errors='replace')
        properties.append([key,label,tag,key_at,value_at,offset,shown])
    records.append([start,offset,kind,types.get(kind,kind),properties])
    print(start, types.get(kind,kind), props)
if '--map' in sys.argv:
    dest=root/'src.Rive/bicycle-kicks-remake/media/atlas'
    assert records[-1][1]==len(data)
    assert all(a[1]==b[0] for a,b in zip(records,records[1:]))
    schema={}
    notes={}
    def access_note(cls,label,source):
        if cls=='Node' and label in ('xArtboard','yArtboard'):
            return 'Alias. The generated registry reads and writes '+label[0]+' on NodeBase for this key. There is no separate coordinate slot.'
        if cls=='ColorChannels':
            offset=re.search(label+r'BitOffset = (\d+)',source)[1]
            return 'Color channel. Shift the packed color right by '+offset+' bits and keep eight bits. Its value depends on the color.'
        mask=re.search(label+r'(Bitmask|FieldMask) = ([^;]+);',source)
        if mask:
            field=re.search(r'(m_\w+)\s*&\s*'+label+mask[1],source)[1]
            offset=re.search(label+r'BitOffset = (\d+)',source)
            if offset:
                return f'Packed number in {field}. Keep bits with mask {mask[2]} and shift right by {offset[1]}.'
            return f'Flag in {field}. The value is true if the mask {mask[2]} selects a nonzero bit.'
        if label in ('fire','trigger'):
            return 'Action receiving CallbackData. This declaration invokes behavior instead of storing a lasting true or false value.'
        if label=='languageId':
            return 'The selected runtime header implements the language getter with −1 converted to an unsigned 32-bit value. Check the concrete text object before interpreting it.'
        if label=='length' and cls=='Shape':
            return 'Shape::length computes world length when the cached value is negative. This is a measurement, not a saved distance.'
        if cls=='ScrollConstraint':
            return 'Virtual scrolling property. The implementation on ScrollConstraint supplies the current scroll position, movement or extent.'
        if cls=='Node' and label.startswith('computed'):
            return 'Virtual measurement supplied by the node. Base width and height are zero. Subclasses can override the result.'
        method='decode'+label[0].upper()+label[1:]
        assert method in source,(cls,label)
        return f'Byte range passed to {method}. The concrete decoder decides how to retain or interpret it.'

    for path in sorted(registry.rglob('*_base.hpp')):
        source=path.read_text()
        found=re.search(r'class (\w+)Base(?:\s*:\s*public (\w+))?\s*[{,]',source)
        if not found:continue
        cls,parent=found.groups()
        keys=[]
        for m in re.finditer(r'uint16_t (\w+)PropertyKey\s*=\s*(\d+);',source):
            label=m[1]
            start=source[:m.start()].count('\n')+1
            field='m_'+label[0].upper()+label[1:]
            default=re.search(r'([\w:<>]+)\s+'+field+r'\s*=\s*([^;]+);',source)
            if not default:notes[m[2]]=access_note(cls,label,source)
            keys.append([int(m[2]),label,start,default[1] if default else None,default[2] if default else None])
        schema[cls]=[str(path.relative_to(root.parent)),parent,keys,constants.get(cls+'Base::typeKey')]
    entries={k:(cls,name) for cls,(_,_,items,_) in schema.items() for k,name,*_ in items}
    unknown=[(r[3],k,label) for r in records for k,label,*_ in r[4] if k not in entries or entries[k][1]!=label]
    assert not unknown
    for _,_,kind,cls,properties in records:
        assert schema[cls][3]==kind
        lineage=[]
        while cls in schema:
            assert cls not in lineage
            lineage.append(cls)
            cls=schema[cls][1]
        for key,*_ in properties:
            assert entries[key][0] in lineage
    print('records',len(records),'stored properties',sum(len(r[4]) for r in records),'definitions',len(schema),'declared keys',sum(len(a[2]) for a in schema.values()),'unique keys',len(entries),'unknown',unknown[:6],file=sys.stderr)
    (dest/'objects.js').write_text('const riv='+json.dumps(dict(schema=schema,records=records,notes=notes),allow_nan=False)+';')

