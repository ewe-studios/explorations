# Can the engine move a letter without drawing it?

Imagine tracing the letter P on a clear plastic sheet. You slide the sheet left. Someone records your hand position every tick. Could they reconstruct the shape of P from just those positions? They could animate a dot along the same route. They still need the ink. We can ask the native engine exactly which part of that job one of the football game's artboards does.

Start with [the saved Strike animation](34-stored-values.md). The export names a node Letter. A node can hold a position without knowing how to draw a glyph, the visible shape of a letter. Here we run the actual C++ animation code. We will measure a position, count requests for painted paths and use a second drawing to check the counter.

## Run the experiment

From the remake directory, with Python 3, Apple Clang and the sibling rive-runtime checkout, run the command below. Elsewhere set CXX to a C++17 compiler path. The driver checks the game by its SHA-256 digest, a fingerprint of the bytes. It creates the executable in build/runtime. Leave assertions enabled. An assertion stops the program when a prediction fails.

```sh
python3 design/native_lab.py
```

The host uses the runtime's empty graphics factory. The factory makes stand-ins for graphics resources so the animation and draw code can run without a window. The build groups up to sixteen implementation files into each compiler input. When two files define conflicting local names the driver splits that group and retries. It compiles 861 source files with optional features disabled. A file surrounded by a disabled condition can compile to no instructions. Counting files says nothing about enabled features. This is a local experiment, separate from a distribution build.

### Where the input starts and ends

The first attempt to load the complete file with this configuration stopped at the one-content assertion in src/importers/file_asset_importer.cpp. Follow the switch in src/file.cpp. Image, font, audio and blob records install a file asset importer. The cases that install importers for scripts and shaders require WITH_RIVE_SCRIPTING. A content record expects a corresponding owner. An importer that already has contents rejects another in an assertion build. Keep that check in place. The scripting build also needs libhydrogen.h for signature verification. The first build lacked that dependency. The final experiment below supplies it.

For this experiment isolate the animation data. Check offsets with the [file inventory](01-architecture.md) before using them. Offsets count bytes from zero. The interval removed starts at 202 and stops just before 10,030,625. The first 202 bytes keep the header and backboard. The last 1,121 bytes keep Impact poses and Pass pennant. The result is 1,323 bytes. Only the working copy in memory changes.

```cpp
    NoOpFactory factory;
    auto bytes = readBytes(argv[1]);
    assert(bytes.size() == 10031746);
    bytes.erase(bytes.begin() + 202, bytes.begin() + 10030625);
```

Impact poses now occupies slot zero. It only needs a style and node for this test. The second board's text refers to a font we have left out. Use it to exercise first access to another board, never to judge text appearance. This extraction depends on those exact records. It would break references in a different file.

```mermaid
flowchart LR
 A[Original bytes] --> B[Header and backboard]
 A --> C[Two final artboards]
 B --> D[Working buffer]
 C --> D
 D --> E[Read now]
 D --> F[Allow later decoding]
 E --> G[Compare positions]
 F --> G
```

### Make failure observable first

The first three bytes cannot contain the whole file signature. Expect the diagnostic Bad header, an empty result and the malformed status together. The next import uses all 1,323 bytes.

```cpp
    ImportResult status;
    auto broken = File::import({bytes.data(), 3}, &factory, &status);
    assert(!broken && status == ImportResult::malformed);
```

A span pairs a starting address with a length. The ampersand before status passes its address so the importer can put the reason there. Two null pointers ask for no custom asset loader and no script virtual machine. The final options object controls deferred decoding, which means saving encoded data to unpack on demand.

```cpp
    for (bool lazy : {false, true})
    {
        FileImportOptions options;
        options.deferDecoding = lazy;
        auto file = File::import({bytes.data(), bytes.size()}, &factory,
                                 &status, nullptr, nullptr, false, options);
        assert(file && status == ImportResult::success);
        assert(file->artboardCount() == 2);
        auto copied = file->deferredArtboardStats().deferredBytes;
        std::cout << "lazy=" << lazy << " deferred bytes=" << copied << std::endl;
        assert((copied > 0) == lazy);
```

We measured zero deferred artboard bytes on the eager path and 682 on the deferred path. These are bytes copied for later work. They measure neither total memory savings nor speed. The default board is still needed immediately. The second begins at 10,031,022. Subtraction from the file size gives 724 bytes. Removing its 42-byte record leaves 682. This explains why a deferred board can still have a readable name and size.

### Give the same animation two owners

Make two instances from one definition. Hold the second still. The pointer comparison asks whether both lookups returned the very same node. The value check later catches a subtler bug where different nodes accidentally share mutable position storage.

```cpp
        assert(file->artboardNameAt(0) == "Impact poses");
        auto board = file->artboardAt(0);
        auto control = file->artboardAt(0);
        assert(board && control);
        auto letter = board->find<Node>("Letter");
        auto other = control->find<Node>("Letter");
        assert(letter && other && letter != other);
        float initial = other->x();
        assert(initial == 0.0f);
        std::cout << "initial x=" << initial << std::endl;
        auto clip = board->animationAt(0);
        assert(clip && clip->name() == "Strike");
```

The plain number 60 below is the default frame rate in frames per second. Dividing a frame number by that rate gives seconds. The f on 60.0f requests single precision, the number format used here. Each pair gives a frame and our prediction for horizontal position in local artboard units. A negative value places the origin of the node to the left of its parent's origin.

```cpp
        for (auto key : std::vector<std::pair<int,int>>{
                 {0,-390}, {1,-137}, {2,20}, {5,-6}, {8,0}, {31,-12}, {34,60}, {36,775}, {38,1490}})
        {
            clip->time(key.first / 60.0f);
            clip->apply();
            std::cout << key.first << " x=" << letter->x() << std::endl;
            assert(std::fabs(letter->x() - key.second) < 0.01f);
            assert(other->x() == initial);
        }
```

Setting time selects the sample. Applying the clip writes animated values. The engine first ensures the keys have been decoded. For a quantized animation it rounds the sample down to a whole frame. Read src/animation/linear_animation.cpp at lines 443–449.

```cpp
  RIVE_WRITE_SOURCE(timeline, this);
  ensureDecoded();
  if (quantize())
  {
    float ffps = (float)fps();
    time = std::floor(time * ffps) / ffps;
  }
```

At frame 34 the stored position is 60. At frame 38 it is 1,490. This interval uses linear interpolation, so equal steps in time cover equal distances. Frame 36 is two of four steps along. The full change is 1,430. Half is 715. Add 60 and predict 775. **The first equality test failed here.** The printed answer was 775.001. Dividing frame numbers into seconds and taking differences of rounded values can move the answer a little. The test takes the absolute distance between measured and predicted positions and requires less than one hundredth of a unit. Accidentally selecting the next frame would move 357.5 units, easily failing that test. We still require exact equality for the untouched instance.

## Count the ink

A renderer receives drawing commands. Here override means a call through the renderer interface reaches our counting implementation. Save pushes a copy of drawing state. Restore removes it. The counter catches an extra removal immediately and a forgotten removal at the end.

```cpp
struct Counter : NoOpRenderer
{
    int paths = 0, depth = 0;
    void drawPath(RenderPath*, RenderPaint*) override { ++paths; }
    void save() override { ++depth; }
    void restore() override { assert(depth > 0); --depth; }
};
```


```cpp
        for (size_t i = 0; i < file->artboardCount(); ++i)
        {
            auto instance = file->artboardAt(i);
            assert(instance);
            auto scene = instance->defaultScene();
            assert(scene);
            Counter counter;
            scene->advanceAndApply(1.0f / 60.0f);
            scene->draw(&counter);
            assert(counter.depth == 0 && counter.paths == 0);
            std::cout << instance->name() << " paths=" << counter.paths << std::endl;
        }
        assert(file->deferredArtboardStats().decodeFailures == 0);
```

Both boards produced zero painted path requests in both configurations. Impact poses has the animated node and no painted shape. Pass pennant lacks its normal text resources here. Zero on that second board has a different explanation. This counter does not measure image meshes, text appearance or pixels. The remaining assertion checks for deferred artboard decode failures after both boards have actually been accessed.

```mermaid
flowchart TD
 A[Sample a clip] --> B[Read Letter x]
 C[Draw a board] --> D[Count drawPath calls]
 D --> E[Impact poses gives zero]
 D --> F[Shape control gives two]
 B --> G[Motion is measurable]
 E --> H[No painted paths requested here]
 F --> I[The counter detects painted paths]
```

What if the renderer silently swallowed every call? Feed it a known shape from the upstream tests. A **positive control** is an example that must produce a signal if the instrument works. This one produced two calls. Two calls do not establish the number of distinct shapes. A single shape can have both a fill and a stroke.

```cpp
    auto shapes = readBytes("../rive-runtime/tests/unit_tests/assets/shapetest.riv");
    auto drawing = File::import({shapes.data(), shapes.size()}, &factory);
    assert(drawing);
    auto picture = drawing->artboardDefault();
    assert(picture);
    Counter positive;
    picture->advance(0.0f);
    picture->draw(&positive);
    std::cout << "Control paths=" << positive.paths << std::endl;
    assert(positive.paths > 0 && positive.depth == 0);
```

**Key insight.** Sampling, mutating an instance, issuing draw commands and displaying pixels are four separately observable events. If a title moves correctly in the debugger yet the screen is blank, check which object consumes the position. The supplied game's letterRig input refers to the original slot two. This experiment supplies evidence for how that position is made available. The consuming script and final composition are separate questions in [the scene study](04-scenes.md).

## One event, two nearly identical ticks

Use the upstream state_machine_triggers fixture to separate time passing from an input arriving. Start the machine, give it another tenth of a second without input, then repeat the same interval after firing. The fixture has a trigger named Trigger 1. A spelling mistake should return an empty pointer. Check before calling fire.

```cpp
    auto data = readBytes("../rive-runtime/tests/unit_tests/assets/state_machine_triggers.riv");
    auto fixture = File::import({data.data(), data.size()}, &factory);
    assert(fixture);
    auto mainBoard = fixture->artboardNamed("main");
    assert(mainBoard);
    auto machine = mainBoard->stateMachineAt(0);
    assert(machine && !machine->getTrigger("missing"));
    machine->advanceAndApply(0.1f);
    machine->advanceAndApply(0.1f);
    assert(machine->stateChangedCount() == 0);
    auto trigger = machine->getTrigger("Trigger 1");
    assert(trigger);
    trigger->fire();
    machine->advanceAndApply(0.1f);
    assert(machine->stateChangedCount() > 0);
```

The quiet call reported no change. The call after firing reported at least one change. This is a count of changed states observed on an advance. It gives no number of pixels or duration of a visual blend. Follow [the transition selection](36-runtime-state.md) to see how that result is chosen. The fixture is a controlled example independent of the football game's own inputs.

### Try to break the explanation

Predict what happens if you remove only the line that calls apply in a scratch copy. Time still advances to the sample you set. Letter keeps its initial value of zero. Frame zero expects minus 390 and fails even though clip lookup succeeded. Next restore apply and change the second artboard lookup to use the first instance's Letter. The different-pointer check fails before any position measurements. Finally ask whether changing the graphics device could fix either error. Both happen before the first draw, so investigate animation and ownership first.

## Repeat on the complete export

What if removing the earlier boards changed which property the animation controls? Repeat the experiment on all 10,031,746 bytes. The second host compiles the scripting asset readers and uses the external provider configuration described by the runtime build. This lets us read the script-bearing file without running the game script. The signature requirement is enabled. The independent playback check below uses the Rive CLI.

```sh
bash design/native_deps.sh
python3 design/native_import.py
```

The dependency script fetches the three upstream sources pinned for this study and checks their archive digests. Read design/native_import.cpp at lines 19–25. Both null pointers leave services to the default import path. The true argument requests signed scripts. A successful file import by itself does not say whether a script executed.

```cpp
        rive::ImportResult result;
        rive::FileImportOptions options;
        options.deferDecoding=lazy;
        auto file=rive::File::import({bytes.data(),bytes.size()},&factory,
                                     &result,nullptr,nullptr,true,options);
        assert(file && result==rive::ImportResult::success);
        assert(file->artboardCount()==4);
```

Now the original slot number matters. In the reduced example the first remaining board was Impact poses. In the real file the first board is Bicycle Kicks. Selecting slot zero would test the wrong object. Check the names in order before trusting the numeric index.

```cpp
        int i=0;
        for (auto name : {"Bicycle Kicks","Home modes","Impact poses","Pass pennant"})
        {
            assert(file->artboardNameAt(i++)==name);
            std::cout<<name<<std::endl;
        }
        auto board=file->artboardAt(2);
        assert(board);
        auto clip=board->animationAt(0);
        assert(clip && clip->name()=="Strike");
        clip->time(36/60.0f);
        clip->apply();
        auto letter=board->find<rive::Node>("Letter");
        assert(letter && std::fabs(letter->x()-775)<.01f);
```

Both runs reported 775.001 at frame 36. The complete file deferred zero artboard bytes in the first run and 1,501 in the second. The earlier value of 682 described a different input. Comparing the absolute numbers as a speed improvement would be a mistake.

For the final step run the offline host with the original embedded file. Give the title time to appear, press and release Enter and let the scene change. The key number 257 is the Enter key in the CLI keyboard schema. This check exercises delivery through the host and the actual script.

```sh
printf 'advance 4s\nscreenshot build/later.png\nkey 257:down\nadvance 1\nkey 257:up\nadvance 2s\nscreenshot build/after-enter.png\nquit\n' | rive offline --commands
```

[Before the press](../media/later.png) the player is in midair next to the title. [After the press](../media/after-enter.png) the children are walking past the shops and Training is selected. The native sample proves the position calculation. The live run proves that the supplied file can leave its title screen through the offline host. Neither observation identifies a particular draw call as the consumer of Letter.
