# Which frame owns the ball, the canvas and the upload buffer?

Suppose a kick changes the score and the ball vanishes into the net. The simulation can know the new score while the screen still shows the previous frame. A graphics processing unit (GPU) can still be reading a buffer from an earlier submission. A frame number needs a precise meaning before it can explain a delay.

This chapter follows the optional deferred renderer, the native threaded scene and the GPU resource manager. These facilities can work together. A game that draws a canvas need not use all three. The recording cannot tell us whether the original host started a scene thread.

## Give the picture three dates

Think about a photo of a goal. You can take it at noon, print it a minute later and show it to a friend after lunch. The ball in the photo still belongs to noon. A frame works the same way. Its **simulation time** tells us when the ball reached the net. Its **submission time** tells us when the host sent drawing work to the device. Its **presentation time** tells us when a viewer could see the result.

A thread is a sequence of instructions that can make progress alongside another such sequence. The host can ask a worker thread to prepare the next picture while the device is busy drawing this one. They need a way to pass on a finished description without changing the description still in use. This is why the chapter tracks ownership as well as time.

## Recording delays device work

A renderer can record operations and replay them later on the same thread. The inline host checks for new work before replay. An idle session leaves the last presented image visible. A recorded session resets its recording after replay. The host presents only when the sink began a frame. A sink supplies the actual rendering operations.

Source `../rive-runtime/renderer/src/deferred_host.cpp:177–190`

```cpp
  // Nothing recorded, keep showing the last presented frame.
  if (!m_session->recordedThisFrame())
  {
    return false;
  }

  m_replayer.replayFrame(*m_session, sink);
  m_session->resetFrame();

  if (sink.began())
  {
    present();
  }
  warnDroppedDraws(m_replayer.droppedDraws());
```

The snapshot type shows what another thread would need. The two-dimensional stream and the lower-level Ore graphics stream each have command bytes and separate data bytes. The frame retains images and real resources as well as the ranges that describe how to replay them.

Source `../rive-runtime/renderer/include/rive/renderer/cmd/deferred_replayer.hpp:114–127`

```cpp
// Immutable snapshot of one recorded frame so the producer can record the next
// frame while this one replays on a render thread.
struct DeferredFrame
{
  std::vector<uint8_t> commands, blobs;       // 2D ordered stream
  std::vector<uint8_t> oreCommands, oreBlobs; // Ore ordered stream
  std::vector<rcp<RenderImage>> canvasImages; // unflagged canvas id -> image
  std::unordered_map<RenderHandle, rcp<gpu::RenderCanvas>> contentCanvases;
  // Dropped where the frame is destroyed, which is the replay thread.
  std::vector<RetiredCanvasBacking> retiredCanvasBackings;
  std::vector<rcp<rive::gpu::GPUResource>> oreReals; // unflagged real id
  // Assembled scheduler segments; byte ranges index the streams above.
  std::vector<DeferredSegment> segments;
  std::vector<DeferredOreSegment> oreSegments;
```

Why separate command bytes from data? A command can refer to a large vertex payload by position. A scheduler can then move a range of commands into the right execution order without repacking the corresponding vertices. Retaining both arrays prevents the producer's next recording from invalidating those positions.

A deferred canvas initially needs an identity and dimensions. The replay device can allocate its backing pixels later. Without a bound context or a host that accepts canvases, this call returns null. A build without `RIVE_CANVAS` also returns null in lines 316–326.

Source `../rive-runtime/renderer/include/rive/renderer/cmd/deferred_session.hpp:309–315`

```cpp
  rcp<gpu::RenderCanvas> makeContentCanvas(uint32_t width, uint32_t height)
      override
  {
    return m_renderContext != nullptr || m_hostCanvases
               ? makeUnboundContentCanvas(width, height)
               : nullptr;
  }
```

The caller has to provide an appropriate alternative. A failed canvas request cannot synthesize a three-dimensional soccer field from vectors. In a port, select a supported rendering path before allocating the field pipeline. Preserve a diagnostic that distinguishes an unavailable canvas from a failed shader.

## Schedule producers before consumers

A consumer needs a defined version of its input. The device can enforce a write-before-read dependency without making the host wait for all graphics work to finish. Suppose the script records a field, a thumbnail that samples the field and a screen that samples both. Recording order can differ from execution order. Each Ore segment records its read and write sets so the scheduler can identify these dependencies.

Source `../rive-runtime/renderer/include/rive/renderer/cmd/deferred_session.hpp:116–124`

```cpp
struct DeferredOreSegment
{
  uint32_t begin;
  uint32_t end;
  // The 2D stream size when it closed, which ranks it against canvases no
  // edge orders.
  uint32_t recordPos;
  std::vector<uint64_t> reads;
  std::vector<uint64_t> writes;
```

The scheduler first discards earlier frames of a canvas when another frame replaces them. Within the retained frame it keeps the live segments. Dropping one arbitrary segment could discard a necessary draw.

Source `../rive-runtime/renderer/include/rive/renderer/cmd/canvas_schedule.hpp:85–95`

```cpp
    const DeferredSegment& s = segments[i];
    if (s.target == DeferredSegment::Target::canvas)
    {
      auto it = lastFrame.find(s.targetId);
      if (it != lastFrame.end() && i < it->second)
      {
        continue;
      }
    }
    live.push_back(s);
  }
```

It groups written canvases by identifier. When a reader samples another written canvas, the reader gains a dependency. A self-sample cannot wait for its own finished output.

Source `../rive-runtime/renderer/include/rive/renderer/cmd/canvas_schedule.hpp:166–175`

```cpp
          sampled[reader].push_back(h & kCanvasHandleMask);
          int sampledNode = nodeFor(h & kCanvasHandleMask);
          if (sampledNode == reader && sampledNode >= 0)
          {
            result.hadCycle = true; // self sample: previous frame
          }
          else if (sampledNode >= 0)
          {
            deps[reader].push_back(sampledNode);
          }
```

The scheduler repeatedly picks the earliest recorded ready node. If none is ready, it picks the earliest remaining node and treats unmet dependencies there as reads of the previous frame. See lines 264–313. This breaks a cycle predictably. Scanning remaining candidates repeatedly costs more as the graph grows. For a handful of canvases it also gives a simple way to preserve record order.

```mermaid
flowchart LR
    F[Field pass this frame] --> M[Miniature pitch canvas]
    M --> S[Screen image]
    F --> S
    P[Previous trail image] --> T[Trail canvas this frame]
    T --> S
    T -.-> N[Next trail canvas reads previous image]
```

A separate restriction applies to work tied to the host target. Some sinks cannot open an early Ore frame. A pass recorded after work pinned to the host target can also leave a canvas sampling the previous frame. Check both warnings before diagnosing a simulation lag.

Source `../rive-runtime/renderer/include/rive/renderer/cmd/deferred_replayer.hpp:559–574`

```cpp
    const bool oreEarly = !oreSegments.empty() && sink.canOpenOreFrameEarly();
    CanvasSchedule schedule = scheduleCanvases(
        commands,
        live,
        oreEarly ? oreSegments : kNoOreSegments);
    if (schedule.hadCycle)
    {
      RIVE_WARN_THROTTLED("rive deferred: canvas sample cycle, the "
                          "back edge samples the previous frame\n");
    }
    if (schedule.orePinned)
    {
      RIVE_WARN_THROTTLED("rive deferred: a canvas samples ore output "
                          "recorded after a host target pass, so it "
                          "samples the previous frame\n");
    }
```

The remaining Ore work runs once inside the first screen frame that opens. Lines 576–588 explain why a second screen must not execute the same simulation-related graphics commands again. A mask composite that fails takes another route. The replayer attempts to clear the result instead of displaying old masked content.

Source `../rive-runtime/renderer/include/rive/renderer/cmd/deferred_replayer.hpp:786–795`

```cpp
    if (composed)
    {
      return;
    }
    RIVE_WARN_THROTTLED("rive deferred: a layer mask could not composite, "
                        "so its layer draws empty\n");
    if (sink.beginCanvasContent(result, 0) != nullptr)
    {
      sink.endCanvasContent();
    }
```

Read each arrow in the canvas diagram as “the image at the tail supplies pixels to the operation at the head.” The miniature pitch and trail are examples of scheduling in a proposed port. The trail has to read yesterday's picture while making today's picture. In a port, alternate two images. On even frames read A and write B. On odd frames reverse them. Clear the first input to transparent before starting. If both views accidentally refer to the same writable image, a draw can try to sample an attachment while modifying it.

## Experiment with a dependency cycle

Run this Python 3 model in a terminal. It models the ready-node rule for three canvas groups with no host-target constraints. The dictionary insertion order represents the recording order. Predict that Field runs before Map even though Map appears first. Injecting the reverse read should force Map to use the old Field.

```sh
python3 - <<'PY'
def replay(reads):
    waiting = list(reads)
    order, previous = [], []
    while waiting:
        ready = [n for n in waiting if not (reads[n] & set(waiting))]
        node = ready[0] if ready else waiting[0]
        previous.extend((node, src) for src in waiting if src in reads[node])
        waiting.remove(node)
        order.append(node)
    return order, previous

graph = {"Map": {"Field"}, "Field": set(), "Flash": {"Map"}}
print(replay(graph))
assert replay(graph) == (["Field", "Map", "Flash"], [])
graph["Field"].add("Map")
print(replay(graph))
assert replay(graph) == (["Map", "Field", "Flash"], [("Map", "Field")])
PY
```

With the cycle, Map sees Field from the preceding frame. Field sees the new Map. Flash sees the new Map as well. A frame behind in one texture can coexist with perfectly current input. To see the difference, stamp the simulation tick into both images. Define a clear color for initial history when the port has no preceding image.

## The host can request time without requesting a picture

A scene worker owns the artboards and processes messages. The host supplies the replay device's capabilities but clears both readback flags. Reading a GPU buffer would require sending its bytes back through a path that does not provide such a reply.

Source `../rive-runtime/renderer/src/threaded_scene.cpp:679–687`

```cpp
ore::ReplayCaps SplicedScene::capsOf(DeferredFactory& host)
{
  ore::Context* gpu = host.ore();
  ore::ReplayCaps caps = gpu != nullptr ? ore::ReplayCaps::from(*gpu)
                                        : ore::ReplayCaps();
  // A read's bytes have no way back across the splice.
  caps.features.bufferReadback = false;
  caps.features.textureReadback = false;
  return caps;
```

The native threaded implementation is conditional. The header selects a Worker through `ProcessScene` for the web case instead. The waits and teardown values below apply to the native implementation.

Source `../rive-runtime/renderer/include/rive/renderer/cmd/threaded_scene.hpp:25–30`

```cpp
#ifdef RIVE_SPLICED_SCENES
// A page's thread starts no thread a file's scripts could begin on at once,
// and could not end one: there a scene gets a Worker (see ProcessScene).
#ifndef __EMSCRIPTEN__
#define RIVE_THREADED_SCENE 1
#endif
```

A host call can accumulate elapsed seconds and ask for a step when another image would only add to the queue. This is backpressure. The producer changes what it requests when the consumer cannot take more work.

Source `../rive-runtime/renderer/src/threaded_scene.cpp:1311–1321`

```cpp
  else if (
      m_takenHolds && m_asked && (m_takenFrame < m_frameTurn || !mayTake()))
  {
    // Not drawn since a frame was asked of it, and this host frame can take
    // no other: one more would only queue, so its time is a step.
    m_stepDue = true;
  }
  else
  {
    m_frameDue = true;
  }
```

Each posted turn carries a number, a request type, the target description and offscreen capabilities. An answer can deliver state changes without a rendered image. A step can advance time. A frame requests drawing.

Source `../rive-runtime/renderer/src/threaded_scene.cpp:1430–1435`

```cpp
  Writer tick(m_outbox, Kind::tick);
  tick.pod(++m_turn);
  tick.pod(m_frameDue ? Want::frame : m_stepDue ? Want::step : Want::answer);
  tick.pod(target());
  tick.pod(offscreenOf(m_host));
  tick.finish();
```

The native sender appends bytes under a mutex, a lock that grants exclusive access, then wakes the worker. The worker waits for either a stop request or input. It swaps the shared inbox into a private buffer before processing. Input can accumulate again while the worker advances the game.

Source `../rive-runtime/renderer/src/threaded_scene.cpp:1759–1770`

```cpp
      std::unique_lock<std::mutex> lock(shared.mutex);
      shared.wake.wait(lock, [&] {
        return shared.stop || !shared.inbox.empty();
      });
      if (shared.stop)
      {
        break;
      }
      inbox.swap(shared.inbox);
      shared.busy = true;
      shared.began = std::chrono::steady_clock::now();
    }
```

For a draw, the scene advances each root and brackets the instance with save and restore. Those boundaries also identify groups when the host inserts the recorded drawings into its own command stream. See lines 507–522 for the animation and state machine alternatives.

Source `../rive-runtime/renderer/src/threaded_scene.cpp:611–625`

```cpp
  for (auto& [id, root] : m_roots)
  {
    ArtboardInstance* artboard = root->root.artboard.get();
    advance(*root);
#ifdef WITH_RIVE_TOOLS
    artboard->settleIfImagesRevealed();
#endif
    // A top level save to restore run is what tells its draws from the
    // next instance's.
    m_renderer->save();
    m_renderer->placeUnder(root->placement);
    artboard->drawInternal(m_renderer.get());
    m_renderer->restore();
    groups.push_back(id);
  }
```

The answer updates the finished turn even if it contains no new frame. That distinction matters when logging input latency.

Source `../rive-runtime/renderer/src/threaded_scene.cpp:1782–1792`

```cpp
    SceneFrame finished = body.answer();
    bool stopped = finished.stopped;
    {
      std::lock_guard<std::mutex> lock(shared.mutex);
      shared.finishedTurn = finished.turn;
      if (finished.drew)
      {
        shared.finishedFrame = finished.turn;
      }
      shared.finished.push_back(std::move(finished));
      shared.busy = false;
```

```mermaid
sequenceDiagram
    participant H as Host
    participant W as Scene worker
    participant R as Replay
    participant G as Device
    H->>W: Turn 31 requests frame
    W->>W: Advance and record
    W-->>H: Turn 31 with drawing
    H->>R: Insert drawing in host frame
    R->>G: Submit work numbered 80
    H->>W: Turn 32 requests step
    W-->>H: Turn 32 with updated state
    G-->>R: Work through 80 complete
```

The numbers illustrate separate timelines. A completed turn 32 cannot prove that submission 80 finished. Likewise a device completion cannot tell the host which input the worker consumed.

## How long should the host wait?

The host estimates ordinary frame duration from up to five recent timings. It sorts them and picks index `count / 2`. For an even count this selects the upper middle value. With no samples it returns zero. See `renderer/src/threaded_scene.cpp` lines 1453–1464.

Source `../rive-runtime/renderer/src/threaded_scene.cpp:1497–1509`

```cpp
  pump(true);
  bool waits = usualFrameMicros() <= patience.count();
  if (m_state == State::ready && mayTake() && m_takenFrame < m_frameTurn &&
      waits)
  {
    // Only for what is left of the wait: a lane that has owed this frame
    // that long already is behind, and is drawn from its last one.
    auto left = patience - owedFor();
    if (left.count() > 0)
    {
      await(left);
      pump(true);
    }
```

Suppose the samples in milliseconds are 2, 3, 3, 4 and 30. The middle is 3. With patience 5 and elapsed waiting time 4, the eligible host can wait one more millisecond. With elapsed time 6 it waits zero. A single slow frame therefore cannot make every later draw abandon waiting.

The tradeoff is latency against host responsiveness. A missed window can leave the last drawing on screen. Lines 1511–1526 also detect a lane trailing a held canvas frame. A rate-limited skipped request can help it catch up. The spacing constant is eight at `renderer/include/rive/renderer/cmd/threaded_scene.hpp` line 454.

Shutdown has another budget. The destructor requests a stop and waits 20 milliseconds. If needed, it sets a flag checked during script execution and waits another 250 milliseconds. It joins a finished thread or detaches one still inside a call. See lines 1574–1605. Detaching cannot terminate the running call. Keep any data it still uses alive.

## Release and reuse have different conditions

**Key insight.** The last application reference can disappear long before the device finishes reading a resource. The host supplies a current number for submitted work and a safe number for completed work. A safe number describes a completed prefix. Reaching frame 80 while 79 remains active cannot justify declaring everything through 80 safe.

Source `../rive-runtime/renderer/include/rive/renderer/render_context.hpp:284–289`

```cpp
    // Resource lifetime counters. Resources used during the upcoming flush
    // will belong to 'currentFrameNumber'. Resources last used on or before
    // 'safeFrameNumber' are safe to be released or recycled.
    uint64_t currentFrameNumber = 0;
    uint64_t safeFrameNumber = 0;
  };
```

The manager checks that both numbers move forward and the safe value never passes the current value. It removes released resources in order until the oldest remaining one belongs to unfinished work.

Source `../rive-runtime/renderer/src/gpu_resource.cpp:35–48`

```cpp
  assert(nextFrameNumber >= m_currentFrameNumber);
  assert(safeFrameNumber >= m_safeFrameNumber);
  assert(safeFrameNumber <= nextFrameNumber);

  m_currentFrameNumber = nextFrameNumber;
  m_safeFrameNumber = safeFrameNumber;
  m_didAdvanceFrameNumber = true;

  // Delete all resources whose safe frame number has been reached.
  while (!m_resourcePurgatory.empty() &&
         m_resourcePurgatory.front().lastFrameNumber <= m_safeFrameNumber)
  {
    assert(m_resourcePurgatory.front().resource->debugging_refcnt() == 0);
    m_resourcePurgatory.pop_front();
```

Even the initial equal values of zero need care. Before the first explicit frame advance, releasing a resource can still put it on the delayed destruction list. Lines 52–78 guard that case. The pool separately hands out the oldest eligible reusable resource.

Source `../rive-runtime/renderer/src/gpu_resource.cpp:86–94`

```cpp
rcp<GPUResource> GPUResourcePool::acquire()
{
  rcp<GPUResource> resource;
  if (!m_pool.empty() &&
      m_pool.front().lastFrameNumber <= m_manager->safeFrameNumber())
  {
    // Recycle the oldest buffer in the pool.
    resource = rcp(m_pool.front().resource.release());
    m_pool.pop_front();
```

On a busy frame a pool miss can require a fresh allocation. A port can instead wait, lower its temporary memory demand or skip optional work. Reusing an active buffer to meet a memory target risks corrupting an older submission.

## Experiment with a late completion

This independent Python 3 model tests reuse after the lifetime counters have started. Predict that a slot last used by submission 80 stays unavailable while the safe prefix ends at 79. The injected bug trusts the most recent submission instead.

```sh
python3 - <<'PY'
from collections import deque
pool = deque([(80, "field"), (81, "stars")])
def acquire(completed):
    if pool and pool[0][0] <= completed:
        return pool.popleft()[1]
    return None

assert acquire(79) is None
assert acquire(80) == "field"
assert acquire(80) is None
actual_safe = 80
incorrect_claim = 81
last_use = pool[0][0]
slot = acquire(incorrect_claim)
assert slot == "stars" and last_use > actual_safe
print("unsafe reuse detected", slot, last_use, actual_safe)
PY
```

The last line reports `stars 81 80`. The counter pair can satisfy all monotonicity checks and still be wrong. For a `wgpu` port, advance the safe prefix from real submission completion notifications. Keep separate identifiers for simulation tick, worker turn, picture and submission. Record each association when replay submits work. Those four values make a late picture distinguishable from a prematurely reused buffer.

**Next step.** Follow [text layout and glyph ownership](14-text.md), then compare [layer masking](15-compositing.md) with the deferred failure branch above.
