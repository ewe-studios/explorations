# How an animation fits in fifteen bytes

Imagine writing the instructions for a goal sign on a tiny card. Everyone already knows the clock runs at sixty ticks a second. You only have room to say “Strike, forty-two ticks, show whole ticks.” That is close to what the exported file does. The card describes the clock and its name. Other records hold the objects, properties and changing values. The full motion needs more than fifteen bytes.

Open [the local reference](../media/atlas/index.html), choose **Game file records** and search for Strike. Try the offset 10030723 if you prefer. Choose duration to see the declaration below the table. Search for 10030780 next. Predict what the letter does at that key. [The scene chapter](04-scenes.md) has the answer in pictures and numbers.

## Decode the entire clock record

The address of the first byte is 10,030,723. The next record starts at 10,030,738. Subtract to get fifteen. A pair of hexadecimal digits describes one byte. Count the pairs in the following line, starting at zero. The [file chapter](01-architecture.md) introduces hexadecimal numbers and the continuation bit.

```text
1f 39 2a f8 02 01 37 06 53 74 72 69 6b 65 00
```

| Relative position | Decimal meaning | How the reader knows |
|---|---|---|
| 0 | 31 selects LinearAnimation | The type registry selects the object before any of its fields. |
| 1–2 | Key 57, value 42 | Duration counts frames. |
| 3–4 | Key 376 | The high bit of f8 asks for a second byte. Keep 120, then add 2 × 128. |
| 5 | 1 means true | The generated declaration for key 376 selects a Boolean reader. |
| 6 | 55 names the animation | A parent class declares the property. |
| 7 | 6 bytes of text follow | The length excludes the terminator of the record. |
| 8–13 | Strike | Each of these six letters takes one byte in this encoding. |
| 14 | Zero ends the property list | The next byte starts another object. |

`../rive-runtime/include/rive/generated/animation/linear_animation_base.hpp:18–29`

```cpp
  static const uint16_t typeKey = 31;

  uint16_t coreType() const override { return typeKey; }

  static const uint16_t fpsPropertyKey = 56;
  static const uint16_t durationPropertyKey = 57;
  static const uint16_t speedPropertyKey = 58;
  static const uint16_t loopValuePropertyKey = 59;
  static const uint16_t workStartPropertyKey = 60;
  static const uint16_t workEndPropertyKey = 61;
  static const uint16_t enableWorkAreaPropertyKey = 62;
  static const uint16_t quantizePropertyKey = 376;
```

The number 55 is absent above. The generated LinearAnimationBase inherits from Animation. The parent supplies this piece.

`../rive-runtime/include/rive/generated/animation/animation_base.hpp:17–24`

```cpp
  static const uint16_t typeKey = 27;

  uint16_t coreType() const override { return typeKey; }

  static const uint16_t namePropertyKey = 55;

protected:
  std::string m_Name = "";
```

```mermaid
flowchart TD
 A[Read type 31] --> B[Construct animation with defaults]
 B --> C[Read next key]
 C -->|57| D[Set duration to 42]
 C -->|376| E[Enable whole frames]
 C -->|55| F[Parent reads six letters]
 D --> C
 E --> C
 F --> C
 C -->|0| G[Return the populated object]
```

This diagram follows only the fields in this record. Reorder those three complete key and value pairs on paper. Each key still identifies its field. Remove the count before the text and the first letter becomes the length. The byte for capital S means 83. A reader could then consume part of the following records before failing. Length checks must happen before using data.

## Ask where sixty came from

`../rive-runtime/include/rive/generated/animation/linear_animation_base.hpp:31–39`

```cpp
protected:
  uint32_t m_Fps = 60;
  uint32_t m_Duration = 60;
  float m_Speed = 1.0f;
  uint32_t m_LoopValue = 0;
  uint32_t m_WorkStart = -1;
  uint32_t m_WorkEnd = -1;
  bool m_EnableWorkArea = false;
  bool m_Quantize = false;
```

The generated initializer assigns 60 to both frame rate and duration. Reading the record replaces duration with 42 and leaves frame rate alone. The value for speed stays one. The work area is an optional subrange of the timeline. Its switch stays off. The start and end fields are unsigned. A written initializer of −1 converts to the maximum unsigned 32-bit value. The disabled switch prevents either sentinel value from selecting an endpoint here.

`../rive-runtime/src/animation/linear_animation.cpp:501–508`

```cpp
float LinearAnimation::startSeconds() const
{
  return (enableWorkArea() ? (float)workStart() : 0.0f) / (float)fps();
}
float LinearAnimation::endSeconds() const
{
  return (float)(enableWorkArea() ? workEnd() : duration()) / (float)fps();
}
```

The full interval is zero through 42 divided by 60, or 0.7 seconds. This gives a timeline boundary. It cannot prove the game waits 0.7 seconds before moving the camera. A script can select any available point or choose a different playback speed.

`../rive-runtime/src/animation/linear_animation.cpp:437–449`

```cpp
void LinearAnimation::apply(
    Artboard* artboard,
    float time,
    float mix,
    const LinearAnimationInstance* context) const
{
  RIVE_WRITE_SOURCE(timeline, this);
  ensureDecoded();
  if (quantize())
  {
    float ffps = (float)fps();
    time = std::floor(time * ffps) / ffps;
  }
```

The floor operation rounds down to the next whole number or keeps an integer unchanged. At 0.139 seconds the product with 60 is 8.34. The animation samples frame 8 at about 0.13333 seconds. At 0.149 the product is 8.94, still frame 8. More display updates inside the interval cannot create more distinct timeline samples while quantization is enabled. This arithmetic assumes the ordinary positive frame rate of this record.

## The missing zero that changes the animation

The record at 10,030,780 stores a frame number of eight. The file supplies no explicit value. The generated key type supplies zero.

`../rive-runtime/include/rive/generated/animation/keyframe_double_base.hpp:17–23`

```cpp
  static const uint16_t valuePropertyKey = 70;

protected:
  float m_Value = 0.0f;

public:
  inline float value() const { return m_Value; }
```

The preceding horizontal key at frame 5 says −6. The next at 31 says −12. A reader which discards the apparently empty key loses the return to zero between them. To reproduce the error, list only keys with a stored value. Then list keys by their presence as objects. Only the second method keeps frame 8. A value can be absent from the bytes while a timed instruction is present.

The inspector covers every record and every stored field of this file. It also lists generated definitions that the game never instantiates. Look up ColorChannels under **Object definitions**. Its four channel keys belong to an accessor class without a type key. A channel can read a piece of a packed color. Counting that class as another serialized object type would inflate the count. The sidebar lists direct declarations. The detail view also walks through generated ancestors.

The word initializer in the inspector has a narrow meaning. It is the expression printed beside a matching member in a generated header. It may belong to an editor build. A decoder, constructor, accessor or binding can supply the effective value elsewhere. When no matching initializer exists, the reference directs you to the accessor. Byte payloads are shown as locations and lengths. The browser does not load an executable game to inspect them.

## What if the header has no matching member?

The inspector found 700 property keys. It could pair 624 of them with a member initializer in the declaration text. The remaining 76 now have an explanation of how the value is supplied. That distinction matters even for ordinary controls.

| Number of keys | Where to look | Example |
|---|---|---|
| 28 | One bit inside a larger integer | A focus target can accept touch. |
| 4 | Multiple bits in a shared field | The layer mask mode uses the bottom two bits. |
| 4 | One of four channels in a packed color | Red uses the eight bits starting at bit 16. |
| 16 | A virtual measurement or scrolling accessor | Local and world positions can differ. |
| 14 | A decoder for a range of bytes | The contents of an image and its signature are separate ranges. |
| 4 | An action receiving callback data | A trigger can fire twice without a change of a persistent Boolean. |
| 3 | A language identifier getter | The selected text classes return the unsigned representation of −1. |
| 2 | Another key for the same property | The registry maps xArtboard to x and yArtboard to y. |
| 1 | A measurement with a cache | The shape computes world length when its stored length is negative. |

Search the Game file records for 10029829. The nickname target stores focusFlags equal to 3. Search 10029523 next. The game focus component omits this field. Its initializer is 7. Each flag controls one permission. The generated declarations are in `../rive-runtime/include/rive/generated/focus_data_base.hpp:18–28`.

```cpp
  static const uint16_t focusFlagsPropertyKey = 1033;
  static const uint16_t canFocusPropertyKey = 953;
  static const uint32_t canFocusBitmask = 1u << 0;
  static const uint16_t canTouchPropertyKey = 954;
  static const uint32_t canTouchBitmask = 1u << 1;
  static const uint16_t canTraversePropertyKey = 955;
  static const uint32_t canTraverseBitmask = 1u << 2;
```

The letter u after a number means unsigned. Shifting a one left by zero, one and two places gives the masks 1, 2 and 4. The number 3 contains 1 and 2. The number 7 contains all three. Both targets allow focus and touch by these flags. Only the latter has the traversal bit. An explicit action can still target the nickname field. Traversal is a different way of getting there. Follow [the focus manager](08-input.md) for the other conditions.

## A different saving after the file loads

Fewer saved bytes do not automatically make a running scene smaller. Suppose one scoreboard uses a hundred rectangular labels. Most have square corners. Would you reserve a separate block of corner numbers for each one? The runtime has another option. Give the rectangle a pointer, a reference to storage, and wait until somebody needs the extra settings. The source calls that group a sidecar.

`../rive-runtime/include/rive/generated/shapes/rectangle_base.hpp:105–119`

```cpp
  inline float cornerRadiusTL() const
  {
    auto* sidecar = m_cornerRadius.get();
    return sidecar != nullptr ? sidecar->cornerRadiusTL : 0.0f;
  }
  void cornerRadiusTL(float value)
  {
    if (cornerRadiusTL() == value)
    {
      return;
    }
    m_cornerRadius.ensureAllocated()->cornerRadiusTL = value;
    cornerRadiusTLChanged();
    notifyPropertyChanged(cornerRadiusTLPropertyKey);
  }
```

This is the branch outside the editor. Asking for the upper-left radius of an untouched rectangle gives zero. Setting it to zero compares equal and returns before allocation. Setting it to six asks for writable storage, assigns six, calls the change hook and notifies property observers. An observer is code waiting for a change to this key. A field that changes every frame might cost more with this extra indirection.

`../rive-runtime/include/rive/generated/shapes/rectangle_base.hpp:251–258`

```cpp
      case cornerRadiusTLPropertyKey:
#ifdef WITH_RIVE_EDITOR
        m_CornerRadiusTL = CoreDoubleType::deserialize(reader);
#else
        m_cornerRadius.ensureAllocated()
            ->cornerRadiusTL = CoreDoubleType::deserialize(reader);
#endif
        return true;
```

Reading a saved radius follows a different path. Here a present key asks for storage before assigning the decoded value. An explicitly stored zero can therefore give the same visible shape as an omitted radius with a different allocation history. A file-size optimization and an object-memory optimization interact.

`../rive-runtime/include/rive/generated/shapes/rectangle_base.hpp:233–237`

```cpp
#ifndef WITH_RIVE_EDITOR
    m_cornerRadius = object.m_cornerRadius;
#endif
    ParametricPath::copy(object);
  }
```

Copying the non-editor rectangle assigns the sidecar wrapper, then copies the parent. Several wrappers can point to one backing block. When one needs a different value, only the writer gets a copy. This is copy-on-write.

```mermaid
flowchart TD
 A[Request writable settings] --> B{Backing block exists?}
 B -->|No| C[Allocate default block]
 B -->|Yes| D{Exactly one owner?}
 D -->|Yes| E[Use current block]
 D -->|No| F[Copy old values into new block]
 F --> G[Release one reference to old block]
 G --> H[Point writer to new block]
 C --> I[Return writable address]
 E --> I
 H --> I
```

`../rive-runtime/include/rive/sidecar.hpp:136–153`

```cpp
  const T* get() const { return m_b != nullptr ? &m_b->value : nullptr; }

  // Allocate on first use, or copy a shared cluster, then return the backing
  // object, ours alone. Generated setters and deserialize write through it.
  T* ensureAllocated()
  {
    if (m_b == nullptr)
    {
      m_b = new Block();
    }
    else if (m_b->refs.load(std::memory_order_acquire) != 1)
    {
      Block* own = new Block(m_b->value);
      release();
      m_b = own;
    }
    return &m_b->value;
  }
```

The ordinary get function returns a read-only pointer. This matters because sharing is safe only while writes go through the ownership check. Do not cache a writable pointer, copy the wrapper and write through the old pointer later. That bypasses the check.

`../rive-runtime/include/rive/sidecar.hpp:109–119`

```cpp
  SharedSidecar(const SharedSidecar& other) : m_b(other.m_b) { retain(); }
  SharedSidecar& operator=(const SharedSidecar& other)
  {
    if (m_b != other.m_b)
    {
      other.retain();
      release();
      m_b = other.m_b;
    }
    return *this;
  }
```

Assignment first retains the incoming block. It then releases the old one and installs the new address. Assigning another wrapper already pointing at the same block does nothing. A move transfers ownership instead and empties the old wrapper.

`../rive-runtime/include/rive/sidecar.hpp:170–192`

```cpp
  struct Block
  {
    Block() = default;
    explicit Block(const T& from) : value(from) {}
    T value;
    std::atomic<uint32_t> refs{1};
  };

  void retain() const
  {
    if (m_b != nullptr)
    {
      m_b->refs.fetch_add(1, std::memory_order_relaxed);
    }
  }
  void release()
  {
    if (m_b != nullptr &&
        m_b->refs.fetch_sub(1, std::memory_order_acq_rel) == 1)
    {
      delete m_b;
    }
  }
```

The reference count is an atomic integer. Its updates cannot overwrite one another like two ordinary read, increment and write sequences. The subtraction returns the previous count. A previous value of one means the last owner just left, so the block can be deleted. The counter protects lifetime accounting. It does not make simultaneous writes to the same wrapper safe.

## Measure the cost of one changed copy

Run this small C++ test from the game folder with a C++17 compiler. It includes the real header. The substitute appearance stores one radius and counts copies and live values. It deliberately excludes a renderer, an artboard and a device.

```sh
mkdir -p build
clang++ -std=c++17 -I../rive-runtime/include design/check_sidecar.cpp -o build/check_sidecar
build/check_sidecar
```

| Step | Backing values alive | Copies made so far |
|---|---:|---:|
| Construct an empty wrapper | 0 | 0 |
| Store radius 6 | 1 | 0 |
| Make two more owners | 1 | 0 |
| Give the first copy radius 10 | 2 | 1 |
| Change it to 12 and move that owner | 2 | 1 |
| Reset the other copy and change the original | 2 | 1 |
| Leave the scope | 0 | 1 |

The observed result on this machine is wrapper=8 bytes, copies=1, live=0. Eight measures the wrapper only. It excludes the separate block, padding and allocator bookkeeping. When almost every instance writes its own value, measure the allocation count again before choosing this approach.

**Key insight.** Sharing works because the common case is specific. Many scene instances read the same authored settings. Only a few change them. For running positions, the editable game instead packs changing values together every frame. Compare [artboard ownership](32-artboard-instance.md) with [the changing match fields](29-match-state.md). Both designs follow how often the data changes.
