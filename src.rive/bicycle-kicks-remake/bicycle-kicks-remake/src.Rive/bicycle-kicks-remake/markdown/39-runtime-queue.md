# How a game sends work to Rive and gets answers back

Imagine a scorekeeper with two trays. You put “add one goal” into the first tray. The scorekeeper changes the score and puts a receipt in the second tray. You can keep watching the match while the scorekeeper works. But if you never check the second tray, you can miss an error.

That is the starting idea behind the native `CommandQueue` and `CommandServer`. The **client** requests work. The **server** executes it. Here both live inside one program. The word “server” describes a role. No network connection is involved.

Now add a photographer. You might request five photos of the same scoreboard while three goals arrive. You want every goal counted. You may only need one picture showing the final score. This difference explains the most surprising part of the implementation.

Read [the frame walkthrough](07-frame.md) for the order of a game update and [the rendering threads](13b-threading.md) for the lifetime of a submitted picture. This chapter covers an available native host interface. We have no trace showing that the supplied recording used this particular host.

## Make two trips through the program

A thread is a sequence of instructions. The client and server can run on different threads. They can also take turns on one thread if neither waits for the other to run. A **callback** is a function you give to another part of the program to call later. Always identify who will call it.

```mermaid
sequenceDiagram
    participant C as Client thread
    participant Q as CommandQueue
    participant S as CommandServer
    participant L as Client listener
    C->>Q: Request load with identifier 41
    Q-->>C: Return file handle immediately
    Q->>S: Supply command and file bytes
    S->>S: Import file and register assets
    S->>Q: Append fileLoaded or fileError
    C->>Q: Call processMessages
    Q->>L: Deliver result for request 41
```

The first return gives you a **handle**, a label for a resource. It does not prove the file parsed. The later message reports the result. The request identifier lets the client distinguish two operations concerning the same resource.

| Name | Question it answers | Example |
| --- | --- | --- |
| File handle | Which imported file? | The file containing the stadium |
| Artboard handle | Which live scene? | The main playing field |
| State machine handle | Which controller? | The controller receiving a shot action |
| View model instance handle | Which set of live data? | The model carrying the score |
| Request identifier | Which request caused this reply? | A score query numbered 41 |
| Draw key | Which pending picture may replace another? | One preview window |

At `../rive-runtime/include/rive/command_queue.hpp:31–60` a 64-bit build uses pointers to different placeholder types as handles. A 32-bit build uses unsigned 64-bit integers. The values come from counters. Never dereference a handle as if it were the file. Font, audio, render image and blob assets also have separate handle categories.

## Start a real server loop

The runtime's tests show both ways to run the service. The first creates a worker thread with a graphics context that needs no real display.

Source `../rive-runtime/tests/unit_tests/runtime/command_queue_test.cpp:123–129`

```cpp
static void server_thread(rcp<CommandQueue> commandQueue)
{
  std::unique_ptr<gpu::RenderContext>
      nullContext = RenderContextNULL::MakeContext();
  CommandServer server(std::move(commandQueue), nullContext.get());
  server.serveUntilDisconnect();
}
```

The context is created first and destroyed last because local C++ objects are destroyed in reverse construction order. This matters. The server stores a reference-counted queue and a borrowed factory pointer. In a debug build the constructor records its thread identifier. `processCommands` checks that identifier. Create the server on the thread where it will run. Keep its factory alive through destruction.

Source details are in `../rive-runtime/src/command_server.cpp:533–549,1066–1077` and `../rive-runtime/include/rive/command_server.hpp:319–353`.

| Server entry | When to choose it | What completion means |
| --- | --- | --- |
| `processCommands()` | The host already has an event loop | Process one bounded batch if present. An empty pass can still return true. |
| `waitCommands()` | A dedicated worker can sleep | Wait for work, then call `processCommands`. |
| `serveUntilDisconnect()` | This thread belongs to the service | Repeat the wait until the server receives disconnect. |

The wait uses a condition variable. Think of it as a doorbell plus a rule to check the tray. Waiting releases the mutex, the lock that lets only one thread use the protected data at a time. Waking takes the lock again. The loop checks the tray again because a wake alone cannot prove a command is available.

Source `../rive-runtime/src/command_server.cpp:1051–1061`

```cpp
  PODStream& commandStream = m_commandQueue->m_commandStream;
  {
    std::unique_lock<std::mutex> lock(m_commandQueue->m_commandMutex);
    while (commandStream.empty())
    {
      assert(m_commandQueue->m_callbacks.empty());
      assert(m_commandQueue->m_byteVectors.empty());
      assert(m_commandQueue->m_names.empty());
      m_commandQueue->m_commandConditionVariable.wait(lock);
    }
  }
```

For a single-threaded test, the host can call `server.processCommands()` and then `commandQueue->processMessages()`. Calling a blocking queue query in between can prevent that same thread from ever reaching the server. We will trace that failure below.

## Load a file and create its first scene

The test fixture is `../rive-runtime/tests/unit_tests/assets/entry.riv`. The following test runs with the unit-test asset directory available. It requests the default artboard and default machine immediately after obtaining their parent handles.

Source `../rive-runtime/tests/unit_tests/runtime/command_queue_test.cpp:459–476`

```cpp
  auto commandQueue = make_rcp<CommandQueue>();
  std::thread serverThread(server_thread, commandQueue);

  std::ifstream stream("assets/entry.riv", std::ios::binary);
  FileHandle fileHandle = commandQueue->loadFile(
      std::vector<uint8_t>(std::istreambuf_iterator<char>(stream), {}));
  ArtboardHandle artboardHandle = commandQueue->instantiateDefaultArtboard(
      fileHandle);
  StateMachineHandle smHandle = commandQueue->instantiateDefaultStateMachine(
      artboardHandle);
  commandQueue->runOnce([artboardHandle, smHandle](CommandServer* server) {
    rive::ArtboardInstance* artboard = server->getArtboardInstance(
        artboardHandle);
    REQUIRE(artboard != nullptr);
    CHECK(artboard->name() == "New Artboard");
    rive::StateMachineInstance* sm = server->getStateMachineInstance(smHandle);
    REQUIRE(sm != nullptr);
    CHECK(sm->name() == "State Machine 1");
```

The lambda captures the handles by value. The body runs on the server. It retrieves the live objects there, then checks their names. The test expects “New Artboard” and “State Machine 1.” Lines 479–492 repeat the lookup with empty names. This demonstrates the defaults on that fixture. The football project's artboard has its own name.

Why can the client request a child before the file-loaded message returns? The server reads the requests in order. A valid import can populate the file table before the following artboard request uses it. A failed import leaves no file at that handle. Subsequent requests can fail too. For a visible loading screen, consider waiting for success before constructing the rest of the scene.

### Follow the bytes under the lock

The queue first reserves a number, then registers a listener if supplied. Registration happens before the command-stream lock at `../rive-runtime/src/command_queue.cpp:51–61`. The file listener map uses ordinary insertion at `../rive-runtime/include/rive/command_queue.hpp:1516–1521`. The presence of a mutex around the stream therefore gives no blanket guarantee that arbitrary threads can allocate handles and change listeners together. Use one client owner for those operations or serialize them externally.

Source `../rive-runtime/src/command_queue.cpp:61–72`

```cpp
  AutoLockAndNotify lock(m_commandMutex, m_commandConditionVariable);
  m_commandStream << Command::loadFile;
  m_commandStream << handle;
  m_commandStream << requestId;
  static_assert(
      sizeof(FileImportOptions) <= 16,
      "FileImportOptions grew: reassess copying it through the command queue");
  m_commandStream << std::move(importOptions);
  m_byteVectors << std::move(rivBytes);
#ifdef WITH_RIVE_SCRIPTING
  m_scriptingContextFactories << std::move(scriptingContextFactory);
#endif
```

In this code `<<` appends a value and `>>` takes the next value. The command stream stores compact fields. The static check limits the size of `FileImportOptions` to 16 bytes. It places no such limit on the file. A separate stream takes ownership of the byte vector. `std::move` allows its storage to transfer without requiring another full copy at that point.

The command header and all of its side data must become visible together. Otherwise one load might consume another load's file. `AutoLockAndNotify` takes the mutex on construction. At the end of the scope its destructor notifies one waiter before releasing the mutex.

Source `../rive-runtime/src/command_queue.cpp:26–30`

```cpp
  ~AutoLockAndNotify()
  {
    m_cv.notify_one();
    m_mutex.unlock();
  }
```

See the receiving side. Notice the same field order and the matching scripting build guard. The server releases the shared command lock before import.

Source `../rive-runtime/src/command_server.cpp:1101–1111`

```cpp
        commandStream >> handle;
        commandStream >> requestId;
        commandStream >> importOptions;
        m_commandQueue->m_byteVectors >> rivBytes;
#ifdef WITH_RIVE_SCRIPTING
        ScriptingContextFactory scriptingContextFactory;
        m_commandQueue->m_scriptingContextFactories >> scriptingContextFactory;
#endif
        lock.unlock();
        auto fileAssetLoader = make_rcp<CommandFileAssetLoader>(
            m_internalFileAssetLoader);
```

`PODStream` stores the bytes of simple values in their native representation. Its templates require trivially copyable, standard-layout types. Reading consumes the requested type's size. The assertions check available bytes. They cannot detect swapping two equal-size fields. See `../rive-runtime/include/rive/object_stream.hpp:42–71`.

`ObjectStream` keeps objects such as names, vectors, pointer events and callbacks in their own typed queues. It moves the oldest entry out first.

Source `../rive-runtime/include/rive/object_stream.hpp:24–36`

```cpp
  ObjectStream& operator<<(T obj)
  {
    m_stream.push_back(std::move(obj));
    return *this;
  }

  ObjectStream& operator>>(T& dst)
  {
    assert(!empty());
    dst = std::move(m_stream.front());
    m_stream.pop_front();
    return *this;
  }
```

The full stream inventory is in `../rive-runtime/include/rive/command_queue.hpp:1799–1822`. Commands and messages have different locks and storage. The streams carry live process objects and native representations. A network or disk replay would need its own versioned format, lengths and validation.

### Complete the import or report a failure

At `../rive-runtime/src/command_server.cpp:1113–1187` the scripting build and provider policy affect when the scripting context is obtained. A custom context factory runs with the server's factory. The Emscripten build with WebAssembly scripting starts scripts inline on this successful import path. The server registers file assets, applies global replacements and retains the file before announcing it.

Source `../rive-runtime/src/command_server.cpp:1161–1164`

```cpp
          auto fileAssets = fileAssetLoader->fileAssets();
          m_globalAssetRegistry->addFileAssets(handle, fileAssets);
          m_globalAssetRegistry->applyResourcesToFileAssets(fileAssets);
          m_files[handle] = file;
```

The error branch constructs an `ErrorReporter<FileHandle>` with the handle, request identifier and message type. Its constructor acquires the message lock and writes the fixed fields. The stream operators collect text. The destructor logs the completed text and moves it into the companion stream while its lock object is still alive.

Source `../rive-runtime/include/rive/command_server.hpp:219–225`

```cpp
    ~ErrorReporter()
    {
      std::string str = m_ostringstream.str();
      assert(!str.empty());
      std::cerr << str << "\n";
      m_server->m_commandQueue->m_messageNames << std::move(str);
    }
```

This is why a log can appear while the interface still shows “loading.” The server has reported the problem. The client still has to dispatch the message. The file-error branch reads all the fields, drops the lock, calls the global listener first and then looks up the handle-specific listener.

Source `../rive-runtime/src/command_queue.cpp:2608–2620`

```cpp
        m_messageStream >> handle;
        m_messageStream >> requestId;
        m_messageNames >> error;
        lock.unlock();
        if (m_globalFileListener)
        {
          m_globalFileListener->onFileError(handle, requestId, error);
        }
        auto itr = m_fileListeners.find(handle);
        if (itr != m_fileListeners.end())
        {
          itr->second->onFileError(handle, requestId, std::move(error));
        }
```

A robust host associates errors with both identifiers. Suppose a player switches files before the first result returns. A late error for the old handle should close its old loading request. It should leave the current match intact. Avoid treating every error as a reason to tear down the whole server.

## Understand where one batch stops

Imagine a child keeps adding requests while the scorekeeper works. Waiting for a completely empty tray could delay the photograph forever. The server puts an end marker behind the work already waiting.

Source `../rive-runtime/src/command_server.cpp:1075–1085`

```cpp
  // Early out if we don't have anything to process.
  if (commandStream.empty())
    return !m_wasDisconnectReceived;

  // Ensure we stop processing messages and get to the draw loop.
  // This avoids a race condition where we never stop processing messages and
  // therefore never draw anything.
  commandStream << CommandQueue::Command::commandLoopBreak;

  // The map should be empty at this point.
  assert(m_uniqueDraws.empty());
```

Each command handler reads its fields under the lock and releases it. Other commands can now arrive behind the marker. Lines 5084–5091 check the unlock and take the lock again for the next command. At `commandLoopBreak` the handler sets the loop flag to false. The marker bounds the set of commands. A slow file import or a long callback can still make that set take a long time.

```mermaid
flowchart TD
    A[Lock command tray] --> B{Any work?}
    B -->|No| C[Return current connection status]
    B -->|Yes| D[Append commandLoopBreak]
    D --> E[Read next operation and arguments]
    E --> F{Operation}
    F -->|Ordinary or runOnce| G[Unlock and execute]
    F -->|Draw or cancel| H[Unlock and update keyed callbacks]
    G --> I[Take lock again]
    H --> I
    I --> E
    F -->|Disconnect| J[Unlock and return false immediately]
    F -->|Break| K[Finish loop and release lock]
    K --> L[Invoke surviving draw callbacks]
    L --> M[Optional script collection and clear callbacks]
    M --> N[Check property subscriptions]
    N --> O[Return connection status]
```

### Compare a callback with a drawing request

`runOnce` takes the next ordinary callback and calls it immediately at that position in the command stream. The draw branch puts a function in a table. A second assignment under the same key replaces the first one.

Source `../rive-runtime/src/command_server.cpp:3064–3082`

```cpp
      case CommandQueue::Command::runOnce:
      {
        CommandServerCallback callback;
        m_commandQueue->m_callbacks >> callback;
        lock.unlock();
        callback(this);
        break;
      }

      case CommandQueue::Command::draw:
      {
        DrawKey drawKey;
        CommandServerDrawCallback drawCallback;
        commandStream >> drawKey;
        m_commandQueue->m_drawCallbacks >> drawCallback;
        lock.unlock();
        m_uniqueDraws[drawKey] = std::move(drawCallback);
        break;
      }
```

The cancel branch at lines 3084–3091 erases the matching key. A later draw can put it back. A cancellation cannot stop a function that is already running. A request that arrives behind the marker can affect the next batch only.

**Key insight.** A draw can observe changes from commands that came after its request. A `runOnce` callback can finish before an earlier draw request actually draws.

The table is an `unordered_map` at `../rive-runtime/include/rive/command_server.hpp:353`. Its traversal order across keys is unspecified. Use one callback for ordered layers such as field, players and score. Use separate keys for independent destinations. Five callbacks sharing a key can collapse to one invocation. All five still cost producer time and queue storage until the server consumes them.

Source `../rive-runtime/src/command_server.cpp:5093–5105`

```cpp
  for (const auto& drawPair : m_uniqueDraws)
  {
    drawPair.second(drawPair.first, this);
  }

#ifdef WITH_RIVE_SCRIPTING_WASM
  collectScriptHeaps(!m_uniqueDraws.empty());
#endif
  m_uniqueDraws.clear();

  checkPropertySubscriptions();

  return !m_wasDisconnectReceived;
```

In a WebAssembly scripting build, `collectScriptHeaps` runs its collection path after a batch with draws or on the sixteenth consecutive non-drawing batch. Its counter resets on collection. Empty polls exit before this step. Lines 5110–5137 remove files held only by the collection list and call `frameBoundary` for retained ones. Sixteen batches do not imply sixteen screen refreshes.

## Advance a match and hear about changes

A state machine is the live controller that reacts to inputs and elapsed time. For a football host, send the action, advance the machine and request the latest picture under the field's draw key. A callback that draws needs a valid artboard and a rendering destination supplied by the host. The key alone creates neither.

Source `../rive-runtime/src/command_queue.cpp:952–962`

```cpp
void CommandQueue::advanceStateMachine(
    StateMachineHandle stateMachineHandle,
    float timeToAdvance,
    uint64_t requestId)
{
  AutoLockAndNotify lock(m_commandMutex, m_commandConditionVariable);
  m_commandStream << Command::advanceStateMachine;
  m_commandStream << stateMachineHandle;
  m_commandStream << requestId;
  m_commandStream << timeToAdvance;
}
```

At `../rive-runtime/src/command_server.cpp:2755–2791` the server releases the command mutex, finds a reference-counted wrapper and takes its per-machine mutex. Keeping that lock separate lets the client continue recording work. The critical operation is small enough to inspect directly.

Source `../rive-runtime/src/command_server.cpp:2767–2778`

```cpp
          std::unique_lock<std::mutex> advanceLock(wrapper->m_mutex);
          const bool settled = !wrapper->instance->advanceAndApply(
              timeToAdvance);
          reportPointerLock(handle, *wrapper);
          if (settled)
          {
            advanceLock.unlock();
            std::unique_lock<std::mutex> messageLock(
                m_commandQueue->m_messageMutex);
            messageStream << CommandQueue::Message::stateMachineSettled;
            messageStream << handle;
            messageStream << requestId;
```

In C++ `!` reverses a Boolean value. Here the server treats a false return from `advanceAndApply` as settled. Only that branch sends this settled notification. A missing handle receives a state machine error. Waiting for a settled message after every advance would stall a host while the scene remains animated.

The same wrapper protects synchronized input. For example, `pointerDownSynchronized` at lines 561–591 retains the wrapper while looking up the machine, then releases the access lock. The pointer position is converted with the inverse view transform at lines 791–798. Under the machine lock the code sets device scale, sends the press and advances by zero after a hit. That zero-time step can process a state change before a following release without adding motion time. [Input handling](08-input.md) covers the meaning of the pointer coordinates.

### Subscribe to a score without losing event counts

A subscription asks the server to check a named property after a batch. The branch at `../rive-runtime/src/command_server.cpp:2121–2195` records a request identifier, type, property name and root view model handle. It checks the root and property. Some types, including `viewModel` and `integer`, are excluded here. Use the actual property type when subscribing. Removing a subscription matches root, name and type, independent of request identifier.

Source `../rive-runtime/src/command_server.cpp:936–943`

```cpp
    if (auto viewModel = getViewModelInstance(handle))
    {
      if (auto property = viewModel->property(data.metaData.name))
      {
        if (property->hasChanged())
        {
          property->clearChanges();
          switch (data.metaData.type)
```

The scan reads changed properties and clears their change marks. The message carries the handle, type, name and request identifier. A number can carry its value. Triggers, lists and the listed asset types receive a change indication without a scalar payload. See lines 1004–1038.

If the score goes from zero to one to two in a single batch, a listener can see the final two without seeing one. Use property notifications to learn current state. If you must celebrate every goal independently, preserve individual events with their own sequence numbers. Register one subscription and distribute its result to interested widgets. A scan that clears a shared flag is a poor basis for assuming every duplicate registration gets a separate update.

## Deliver replies without holding the tray closed

`hasMessages` checks whether the outgoing tray is empty at one instant. Another message can arrive just after the answer. `processMessages` appends a separate `messageLoopBreak` at `../rive-runtime/src/command_queue.cpp:1545–1571`. This gives replies their own boundary. The dispatcher releases the message mutex before invoking a runtime listener.

Source `../rive-runtime/src/command_queue.cpp:1574–1584`

```cpp
        uint32_t tag;
        std::vector<uint8_t> payload;
        m_messageStream >> tag;
        m_messageByteVectors >> payload;
        lock.unlock();
        if (m_globalRuntimeMessageListener)
        {
          m_globalRuntimeMessageListener->onRuntimeMessage(
              tag,
              std::move(payload));
        }
```

A runtime message combines a 32-bit tag and a vector of bytes. The server treats their meaning as the host's business. Prefer the standard commands for shared operations. Use the custom channel for host-specific information. The following test makes a drawing callback post a payload and checks exactly when the client receives it.

Source `../rive-runtime/tests/unit_tests/runtime/command_queue_test.cpp:932–942`

```cpp
  commandQueue->draw(drawKey, [](DrawKey, CommandServer* server) {
    server->postRuntimeMessage(7, {1, 2, 3});
  });
  server.processCommands();
  CHECK(listener.m_receivedMessages.empty());
  commandQueue->processMessages();

  REQUIRE(listener.m_receivedMessages.size() == 1);
  CHECK(listener.m_receivedMessages[0].tag == 7);
  std::vector<uint8_t> expectedPayload = {1, 2, 3};
  CHECK(listener.m_receivedMessages[0].payload == expectedPayload);
```

The host can now distinguish four completion points.

| Operation | Runs where | Useful completion evidence |
| --- | --- | --- |
| `runOnce` | Server during command processing | The function reached its position in the command stream |
| `draw` | Server after the normal command loop | The surviving callback ran |
| Listener | Thread calling `processMessages` | The client received a queued result |
| Graphics completion | Device and backend completion mechanism | Submitted device work reached a known completion point |

The last row needs its own evidence. A runtime message posted while encoding drawing commands cannot tell you that the display showed the ball.

### Keep callbacks alive for the correct interval

Per-handle listeners inherit `ListenerBase` at `../rive-runtime/include/rive/command_queue.hpp:88–121`. Copying is disabled. Moving unregisters the old address and registers the new address. Destruction unregisters the listener. The listener holds a counted reference to its queue. The maps contain listener pointers. Arrange lifetime changes on the dispatching thread so a callback cannot race with destruction.

The global runtime message listener is non-owning. Lines 1495–1510 require serializing registration with `processMessages`. The listener selected at delivery receives the bytes. With no listener they are discarded. Clearing it before dispatch can intentionally drop pending notifications. Wait for an active callback to finish before destroying its target.

A queued lambda can capture values or references. A reference to a local score variable becomes invalid if its function returns before the callback runs. Capture a stable identifier or an object whose lifetime you control. A callback retaining the same queue that still holds it can also prolong the queue's lifetime. Give shutdown a way to drain or release outstanding work.

## Recognize a blocking request

Sometimes a host needs an immediate yes or no. A promise is a place for one future answer. The client arranges for the server to fill it and waits on the associated future.

Source `../rive-runtime/src/command_queue.cpp:2834–2842`

```cpp
bool CommandQueue::focusNextSynchronized(StateMachineHandle handle)
{
  auto result = std::make_shared<std::promise<bool>>();
  auto future = result->get_future();
  runOnce([handle, result](CommandServer* server) {
    result->set_value(server->focusNextSynchronized(handle));
  });
  return future.get();
}
```

With a running server on another thread, the callback can set the answer. On the server thread itself, waiting prevents the very callback that would answer from running. After disconnect there may be no consumer. The warning at `../rive-runtime/include/rive/command_queue.hpp:81–84` is explicit about indefinite waits.

Another failure is holding an application lock while waiting for a reply from a callback that needs the same lock. Release it before waiting or arrange asynchronous delivery. Keeping callbacks short helps even when no lock cycle exists. Long callbacks delay all following work in that service loop.

The test helper at `../rive-runtime/tests/unit_tests/runtime/command_queue_test.cpp:131–144` uses `runOnce` to signal a waiting client. In the draw-loop test at lines 614–618 the caller checks the actual frame counters repeatedly. The helper alone proves the server reached a command. It cannot guarantee execution of the later draw phase.

## Delete in dependency order and stop safely

File deletion removes registered assets and erases the file handle if present. Existing bindable artboards retain the file independently. The file-deleted message follows even if lookup found no entry. See `../rive-runtime/src/command_server.cpp:1190–1212`. A deletion acknowledgment therefore cannot prove that the last byte of the file was freed.

`cleanupArtboard` at `../rive-runtime/include/rive/command_server.hpp:238–267` visits dependent state machine handles first. The message for each dependent machine is conditional on successful erasure.

Source `../rive-runtime/include/rive/command_server.hpp:246–256`

```cpp
        auto& stateMachineVector = dependencyItr->second;
        for (auto stateMachine : stateMachineVector)
        {
          if (m_stateMachines.erase(stateMachine) > 0)
          {
            std::unique_lock<std::mutex> lock(m_commandQueue->m_messageMutex);
            m_commandQueue->m_messageStream
                << CommandQueue::Message::stateMachineDeleted;
            m_commandQueue->m_messageStream << stateMachine;
            m_commandQueue->m_messageStream << requestId;
          }
```

The helper then drops the dependency list and artboard and reports the artboard deletion. A missing artboard bypasses that block. Explicit machine deletion at `../rive-runtime/src/command_server.cpp:2796–2817` can leave an old handle in the dependency list. The conditional erase above avoids another dependent deletion message.

A disconnect command takes a shorter path than a normal batch ending.

Source `../rive-runtime/src/command_server.cpp:4951–4956`

```cpp
      case CommandQueue::Command::disconnect:
      {
        lock.unlock();
        m_wasDisconnectReceived = true;
        return false;
      }
```

That return bypasses the pending draw loop, collection and property checks for this batch. A final draw followed immediately by disconnect is an unreliable way to save a victory picture.

For a host that needs a final capture, use this shutdown sequence.

1. Stop accepting new game input and requests that wait for a synchronous answer.
2. Request the final image. Signal completion from the capture path after any required device readback and file write.
3. Keep dispatching messages if completion depends on a listener. Avoid blocking the thread that delivers the answer.
4. Unsubscribe and issue the needed deletion requests. Await only replies that the relevant branch actually produces.
5. Enqueue disconnect. Join a worker you started, or observe false from the manually pumped server. Do not pump that disconnected server again.
6. Dispatch any remaining messages you intend to keep while listeners remain valid. Clear the global listener and release the remaining owners.

## Challenge the scheduler

In one nonempty batch, the score begins at zero. Request a field picture A. Add one goal. Run an ordinary callback that records the score. Replace A with picture B under the same key. Add another goal. Request a map picture and cancel only the map key. What does each callback see?

Predict the answer before running this independent Python model. It represents a single known batch. A real worker can start a batch between any two client requests.

```python
def run(operations):
    score = 0
    pending = {}
    observed = []
    for op, key in operations:
        if op == "goal":
            score += 1
        elif op == "inspect":
            observed.append(("inspect", score))
        elif op == "draw":
            surface, picture = key.split("/")
            pending[surface] = picture
        elif op == "cancel":
            pending.pop(key, None)
        elif op == "disconnect":
            return observed
    return observed + [(pending[key], score) for key in sorted(pending)]

batch = [("draw", "field/A"), ("goal", ""), ("inspect", ""),
         ("draw", "field/B"), ("goal", ""),
         ("draw", "map/C"), ("cancel", "map")]
assert run(batch) == [("inspect", 1), ("B", 2)]
assert run(batch + [("disconnect", "")]) == [("inspect", 1)]
print(run(batch))
```

**Answer.** The ordinary callback sees one. Only the latest field callback survives and it sees two. The map never draws. Adding a disconnect before the normal end leaves only the ordinary observation. The model sorts keys for repeatable output. Native callbacks across different keys have no such ordering guarantee.

Compare the model with the actual assertions in `../rive-runtime/tests/unit_tests/runtime/command_queue_test.cpp:985–1065`. The tests check repeated draws in one poll, a later poll with the same key and cancellation scoped to one key. Lines 848–983 check ordered messages, absent listeners, drawing callbacks and messages posted during processing. Those are source references to the native tests. The Python exercise tests a smaller scheduling model.

## Keep the three queues distinct

The runtime command queue changes scene objects and delivers replies. A [deferred renderer](13b-threading.md) can separately record drawing operations and order dependent canvases. A graphics device then consumes submitted rendering commands. Each stage has a different completion point.

For a missed kick, log the input request identifier, machine advance, draw key and batch, renderer recording and graphics submission. If the input appears twice but only one picture arrives, inspect coalescing first. If the picture was recorded but the old image remains visible, follow replay, submission and presentation. [The renderer contract](31-renderer-contracts.md) explains which drawing calls can also legitimately produce no pixels.
