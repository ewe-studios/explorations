# Read the saved game as a map of objects

The game file contains four artboards, one game script record and a large collection of binary assets. The file gives strong evidence about their connections. It cannot tell us which branch the script took during a particular recording.

Start with [the frame model](00-overview.md). Use [the native runtime](02-runtime.md) for the next step. All byte positions in this chapter start at zero. Runtime source paths start at the sibling directory `../rive-runtime`.

Try [the game file inspector](../media/atlas/index.html) in Game file records mode while reading. [The clock example](34-stored-values.md) reconstructs one record from the first byte through its final zero.

## Identify the input and keep it intact

A .riv file is a runtime export. The project directory contains the editable scene. The export contains objects ready for a compatible player. The command below checks the exact input before using the offsets in this chapter.

```sh
wc -c 81*.riv
shasum -a 256 81*.riv
python3 design/inventory.py 81*.riv > build/inventory.txt
```

Create `build` first with `mkdir -p build` on a fresh checkout. The expected size is 10,031,746 bytes. The 256-bit Secure Hash Algorithm digest matches the filename stem. A matching digest identifies this local copy. It does not verify who authored the export.

```text
81d175dcbcba3b321f014efdd2a4a13ff7d2ed97c809503e5df8c8fecddccd63
```

The inventory tool only reads the input. It constructs a field map from the local runtime's generated C++ headers. It prints the type, byte position and stored properties of each record. The output has one header line and 307 object lines. A missing property can still have a default at runtime.

## Decode the header before the objects

The first four bytes spell RIVE. The next three integers in this file are 7, 6 and 0. They mean major version, minor version and file identifier. The program version 1.16.0 belongs to a different numbering system. Compare `include/rive/runtime_header.hpp`, method `RuntimeHeader::read`, with `design/inventory.py`.

```cpp
header.m_MajorVersion = reader.readVarUintAs<int>();
```

```cpp
header.m_FileId = reader.readVarUint64();
```

Hexadecimal counts with sixteen digits. After 9, the letters A through F stand for 10 through 15. A pair of digits fits one byte. For example C4 means 12 × 16 + 4, which is 196. In this integer format the top bit of that byte asks for another byte. Removing its value of 128 leaves 68.

A variable-length integer uses seven data bits per byte. The high bit tells the reader to fetch another byte. For example, hexadecimal C4 01 gives 68 plus 128, or 196. One unconsumed byte shifts the next field. Inspect the code that accumulates a value in `design/inventory.py`.

```python
b = read(1)[0]
value |= (b & 127) << shift
if b < 128:
    return value
```

The header then lists property keys until a zero. It also contains information on how to skip properties. The unpacking code reads a 32-bit word when the bit offset reaches eight. Each entry consumes two bits. That gives four entries per read in this runtime. Read the exact loop in `include/rive/runtime_header.hpp:88–98`.

```cpp
int fieldIndex = (currentInt >> currentBit) & 3;
header.m_PropertyToFieldIndex[propertyKey] = fieldIndex;
currentBit += 2;
```

Use the generated registry first. Fall back to the header for unknown properties. In `src/importers/runtime_object_reader.cpp:70–119`, the runtime asks the registry to create an object. It then reads property keys until zero.

```cpp
auto coreObjectKey = reader.readVarUintAs<int>();
auto object = CoreRegistry::makeCoreInstance(coreObjectKey);
```

```cpp
if (object == nullptr || !object->deserialize(propertyKey, reader))
```

When this condition is true, the runtime tries to skip the property. If it cannot determine the type, it marks the input malformed. A known type tells the reader how many bytes to consume. A count followed by that many bytes represents a blob. Four bytes represent the floating point values in this export.

```mermaid
flowchart TD
  A[Validate file header] --> B[Read object type]
  B --> C[Read property key]
  C -->|Zero| D[End object]
  C -->|Other| E{Object exists and reads value?}
  E -->|Yes| F[Keep decoded value]
  E -->|No| G{Known storage type?}
  G -->|Yes| H[Skip value]
  G -->|No| I[Stop with malformed input]
  F --> C
  H --> C
  D --> J{Object created?}
  J -->|Yes| K[Return object]
  J -->|No| L[Return null after consuming fields]
```

The loop reads the next key even when the object type is unknown. It must consume the values to stay aligned. At the terminator, an unknown object gives a null result. An unknown storage type is different. There is no safe length to skip, so the function sets the malformed flag. A read error after a nonzero key also drops the object. That branch returns without setting the same flag. Check both the reader and the result.

The Python tool is a study aid for this revision. It does not instantiate the objects or resolve inherited defaults. Keep `src/file.cpp` and `src/importers/runtime_object_reader.cpp` as the authority for production loading.

## Account for the bytes

The table counts the contents field of each asset. It excludes outer record headers and the object graph. It includes any envelope bytes stored inside the contents field. The script module below uses one flag byte before the executable. A binary large object, called a blob, has a name and bytes. The game decides what the bytes mean.

| Type | Records | Content bytes | Function |
|---|---:|---:|---|
| BlobAsset | 6 | 4,190,110 | Geometry tables, indices and Voices |
| ShaderAsset | 4 | 2,213,555 | Programs for graphics hardware |
| ImageAsset | 3 | 2,095,055 | Park, Floodlit and title lettering |
| ScriptModuleAsset | 1 | 769,706 | Compiled game module |
| FontAsset | 3 | 392,768 | Bangers, Barlow and Hand |
| AudioAsset | 47 | 366,485 | Footsteps, impacts, voices and ambience |
| ScriptAsset | 1 | 0 separate payload | Game entry record |

The payloads total 10,027,679 bytes. The remaining 4,067 bytes include the graph, metadata and header. The last content block ends almost at the end of the file. That explains why a text search finds most interface names together near the end.

For example, these two output records occur at different positions. The script module stores the executable payload. The script record provides the named entry and a mask of implemented methods. A mask stores several yes or no flags in a single integer.

```text
9259396 ScriptModuleAsset {'name': 'scripts_as', 'language': 1}
10029128 ScriptAsset {'serializedImplementedMethods': 1905529, 'name': 'Game'}
```

Another pair shows why names alone can mislead. Look at the type before trying to use an asset.

```text
1312013 BlobAsset {'name': 'Forward'}
7045694 ShaderAsset {'name': 'Forward'}
```

**Key insight.** One Forward holds mesh data. The other Forward operates on that data. A dictionary keyed only by the name would silently lose one. Use both type and name when you build an asset inspector.

## Which events can the Game script receive?

Imagine a row of 24 switches numbered from zero. The first is worth one, the next two, then four, then eight. Add the values of the switches that are on. You get the integer stored in the file. The local definitions are in `include/rive/assets/script_asset.hpp:85–123`. This Python example decodes the actual Game record.

```python
mask = 1905529
print([i for i in range(24) if mask & (1 << i)])
```

The double arrow shifts a single set bit left by i places. The ampersand keeps bits present in both numbers. A nonzero answer means the switch is on. For example, position 8 is worth 256. The result of testing 256 here is 256, so drawing is enabled.

| Set positions | What the record advertises |
|---|---|
| 0 | Advance with elapsed time |
| 3, 4, 5, 6 | Pointer down, move, up and exit |
| 8, 9, 12 | Draw, initialize and resize |
| 16 | Keyboard input |
| 18, 19, 20 | Controller connect, disconnect and events |

Notice the gap at 17. The script advertises physical keys but leaves direct text input off. There is a separate text input in the artboard. Thus the host can forward text to the artboard even when this script has no text callback. The mask also leaves pointer cancel, scroll and headset callbacks off. Position 15 is reserved. These flags describe the exported entry. They cannot prove a button was pressed or which action it selected.

## Follow the four artboards

An artboard is a named scene with its own coordinate system. An input can refer to another artboard. That reference does not imply a visible rectangle at its saved editor coordinates.

| Index | Name | Dimensions | Use visible in the records |
|---|---|---|---|
| 0 | Bicycle Kicks | 1280 × 720 | Main scene with Match viewport and scripted layout |
| 1 | Home modes | 1160 × 76 | Five layout components and a one-frame Stack timeline |
| 2 | Impact poses | 760 × 370 | Letter node and a 42-frame Strike timeline |
| 3 | Pass pennant | 256 × 144 | PASS text, four ranges and a 48-frame Relay timeline |

```mermaid
flowchart TB
  A[Bicycle Kicks] --> B[Match viewport]
  B --> C[ScriptedLayout at object 6]
  C -->|scriptAssetId 64| D[Game]
  C -->|menuRig| E[Home modes]
  C -->|letterRig| F[Impact poses]
  C -->|passRig| G[Pass pennant]
  C -->|nameLine| H[Nickname line]
  I[Lobby data] --> J[Café Corner state machine]
  J -->|Focus| C
  J -->|Focus| K[Nickname input]
  H --> K
```

Here are the connection records from `build/inventory.txt`. Each parent identifier is local to its artboard. The artboard identifier selects a different table.

```text
10029470 ScriptInputArtboard {'artboardId': 2, 'name': 'letterRig', 'parentId': 6}
10029489 ScriptInputArtboard {'artboardId': 3, 'name': 'passRig', 'parentId': 6}
10029506 ScriptInputArtboard {'artboardId': 1, 'name': 'menuRig', 'parentId': 6}
```

The five menu children are layout components. Their labels identify Quick Play, Local 2P, Online, Training and Free Practice. The recording shows a rendered menu. The component records alone do not establish how each mode works.

## See how focus changes with the data

The Lobby view model is a set of named properties. It has a string, a Boolean value and a trigger. The string stores characters. The Boolean stores a condition. A trigger signals an occurrence.

```text
10029154 ViewModelPropertyString {'name': 'nickname'}
10029168 ViewModelPropertyBoolean {'name': 'editing'}
10029181 ViewModelPropertyTrigger {'name': 'nextPlayer'}
```

The initial state targets object 6. The editing branch targets object 15. The text input selects the existing text on focus, limits the name to ten characters and disallows multiple lines. The containing node starts at horizontal coordinate −5000. A script input refers to that node. The draw rule places its content above the game.

Follow the focus changes in the inventory. Entry selects state 3. Its target is the game at object 6. If editing becomes true, the transition selects state 4, which targets the nickname input at object 15. The two return transitions both lead to 3. One checks nextPlayer and the other compares editing to the default false value. The listener named Focus nickname also targets the hit area at object 28 and has an action pointing at 15. Do not count that focus action as a third animation state.

The records at 10029961 through 10030059 show a Boolean comparison to true on entry. The return paths use a trigger comparison and a Boolean comparison. To verify the actual order of callbacks, follow [the input chapter](08-input.md). The serialized state machine does not describe a defender's decisions. The [native execution trace](02-runtime.md) explains where the script runs.

## Lose one byte on purpose

Imagine a record number 196 followed by a type code 7. Predict the next type if you advance by one byte for every integer. Run this in Python 3.

```python
raw = bytes.fromhex('c4 01 07')
print(raw[1])
print((raw[0] & 127) + (raw[1] << 7), raw[2])
```

The broken reader sees type 1. The actual next type is 7. The first byte carries a continuation bit, so the second byte still belongs to 196. When hundreds of objects suddenly become implausible, find the last known record boundary and compare the cursor immediately after each value. A wrong type near the end may originate in a perfectly plausible value near the beginning.
