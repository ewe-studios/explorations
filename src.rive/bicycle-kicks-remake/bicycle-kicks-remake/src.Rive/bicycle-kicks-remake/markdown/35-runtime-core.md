# Move one player and update the right parts

Put a paper badge on a cardboard shirt. Slide the shirt ten squares to the right. The badge moves ten squares too, even though its place on the shirt stays the same. Rive remembers both positions. It also remembers which one needs a new calculation.

A **component** is one working part of a drawing. A **dependency** says that one part needs a result from another. **Dirt** is Rive's name for flags that mark work to do. A flag is a switch with two positions, off and on.

Start with [a live artboard](32-artboard-instance.md). Here we follow one movement inside it, from the first property write to the last update. All source paths below start in the sibling `rive-runtime` checkout. The shirt and badge are a small example with plain nodes. A scripted player can use a different representation.

## Read three different lists

A parent tells you where a component belongs. A dependency tells you when it can update. A draw list tells you when it reaches the screen. Keep these questions separate when a shirt moves but its badge stays behind.

| Question | Where to look | Example |
|---|---|---|
| Which object is this? | Artboard object slot | A number in a file reference |
| Who contains it? | `parent()` and `children()` | The shirt contains the badge |
| Who needs its result? | `dependents()` | A shape and each path supply one path composer |
| When does it update? | `graphOrder()` | A path precedes its composer |
| When does it draw? | `firstDrawable()` and the drawing order | A foreground stroke can cover children |

In a runtime build, `Component::validate` checks for a container parent. After validation, `onAddedDirty` resolves the parent and registers the child. The artboard itself skips this step because it is the root. See `src/component.cpp:31–43,107–117`.

```cpp
m_Parent = context->resolve(parentId())->as<ContainerComponent>();
m_Parent->addChild(this);
return StatusCode::Ok;
```

The runtime assumes that the parent reference has passed validation. The editor branch can receive objects in batches. It can return `MissingObject` while a parent or ancestor is missing. When reading `src/container_component.cpp:5–65`, notice how traversal handles a false result. A false predicate on a child skips that child's branch and still examines siblings.

### Draw arrows from suppliers to users

An arrow from the shirt to the badge means the shirt supplies a result to the badge. In `src/transform_component.cpp:10–17,47–54`, `onAddedClean` remembers an immediate parent that supplies a world transform. `buildDependencies` registers the update relationship.

```cpp
void TransformComponent::buildDependencies()
{
  if (parent() != nullptr)
  {
    parent()->addDependent(this);
  }
}
```

A **graph** consists of items and arrows. Several arrows can point at one item. In `src/shapes/path_composer.cpp:21–29`, one helper combines paths for its shape. It depends on the shape and on each path.

```cpp
m_shape->addDependent(this);
for (auto path : m_shape->paths())
{
  path->addDependent(this);
}
```

```mermaid
flowchart LR
    S[Shape] --> C[Path composer]
    A[First path] --> C
    B[Second path] --> C
    T[Constraint target] --> P[Constrained parent]
    P --> K[Child transform]
```

The two groups show selected edges. A constraint is a rule that can adjust a pose, for example to aim a foot at a ball. A targeted constraint registers the constrained parent as a dependent of the target in `src/constraints/targeted_constraint.cpp:7–53`. A target of the wrong type fails validation. A missing required target also fails. Registration on a parent without a transform gives `InvalidObject` in `src/constraints/constraint.cpp:9–24`.

```cpp
if (auto* t = target())
{
  t->addDependent(parent());
}
```

`DependencyHelper` in `include/rive/dependency_helper.hpp:18–81` stores borrowed pointers. `addDependent` avoids duplicate entries. `reserveDependents` reserves space. `removeDependent` erases matching pointers. `dependents()` returns a read-only reference to the list. `dependencyRoot()` on a component points back to its artboard. Adding an arrow alone does not rebuild a sorted order.

## Calculate a safe update order

For each arrow, put the supplier before the user. This is a topological order. For a small example, let a root R list two dependents in order, P then B. Both P and B supply G. G has no dependents.

```mermaid
flowchart LR
    R[Root R] --> P[Provider P]
    R --> B[Provider B]
    P --> G[Shared user G]
    B --> G
```

In `src/dependency_sorter.cpp:7–64`, the sorter starts at the root and follows one branch to its end. It writes down each component when it finishes. Then it reverses the list once.

```cpp
void DependencySorter::sort(Component* root, std::vector<Component*>& order)
{
  order.clear();
  visit(root, order);
  // visit() appends in finish order; the caller wants its reverse. See the
  // note in visit() on why this is not an insert at begin().
  std::reverse(order.begin(), order.end());
}
```

| Step | Finished list | Reason |
|---|---|---|
| Visit R, P, G | G | G has no users |
| Return from P | G, P | Its user is finished |
| Visit B and encounter G | G, P, B | G was already finished |
| Finish R | G, P, B, R | Both branches finished |
| Reverse once | R, B, P, G | Every supplier now comes first |

The first branch visited need not be the first branch updated. Appending and reversing avoids shifting the whole list on every insertion. With typical constant-time set lookups, the walk costs work proportional to the number of reachable components plus arrows. Its recursive calls can go as deep as the longest branch.

The overload taking `std::vector<Component*> roots` visits each root before reversing. The sets in `include/rive/dependency_sorter.hpp:11–20` belong to the sorter. Both overloads clear the output vector. Neither clears the sets. Use a fresh sorter for a new independent sort, as `Artboard::sortDependencies` does.

### Distinguish three kinds of loop

**A parent loop during import.** `Artboard::validateObjects` walks parent chains before linking components. It removes chains that lead into loops and preserves empty object slots. In `tests/unit_tests/runtime/malformed_file_import_test.cpp:1827–1857`, slot 1 points to itself. Slots 2 and 3 point at each other. Slot 4 hangs from 3. Slot 5 points to the root. The expected result is explicit.

```cpp
for (size_t i = 1; i <= 4; i++)
{
  CHECK(objects[i] == nullptr);
}
CHECK(objects[5] != nullptr);
```

**A dependency cycle during sorting.** In the example graph, replace the arrow from B to G with an arrow from B to R. The sorter reaches R again before R can finish. In `DependencySorter::visit`, the permanent set marks finished components. The temporary set marks visits that started. Finished entries remain in both, so the order of these tests matters.

```cpp
if (m_Perm.find(component) != m_Perm.end())
{
  return true;
}
if (m_Temp.find(component) != m_Temp.end())
{
  fprintf(stderr, "Dependency cycle!\n");
  return false;
}
```

The failure travels back through recursive calls. The outer `sort` returns no status. It still reverses the finished list. Here G and P had finished, so the result contains only P and G. An isolated C++ check with the runtime sorter and a minimal component providing `dependents()` produced both orders above. The cycle printed `Dependency cycle!` to standard error. A partial order cannot schedule all the components.

**Repeated changes during an update.** Even a graph with no cycle can need another pass. An update can write a property that an earlier component uses. The restart rule below handles that case. It cannot repair a broken order.

### Reuse an order without borrowing another copy's pointers

A live copy needs its own pointers. `Artboard::sortDependencies` in `src/artboard.cpp:1630–1660` first tries the source's saved order. `DependencyOrderEntry` in `include/rive/artboard.hpp:440–450` identifies a component by two numbers.

```cpp
struct DependencyOrderEntry
{
  uint32_t objectIndex;
  uint8_t helperSlot;
};
```

Slot 0 means the component itself. Slot 1 can mean a shape's path composer or a text style's variation helper. For example, (8, 1) names the helper owned by object 8. It does not mean graph position 8.

1. `dependencyOrderRecipe()` serializes first construction with a lock. It publishes a valid or unusable result. See `src/artboard.cpp:1507–1532`.
2. `buildDependencyOrderRecipe()` checks each saved position against the pointer actually there. It keeps the first address for a repeated component. If any position stays empty, it discards the recipe.
3. `replaySourceDependencyOrder` rejects a missing or identical source, a different object count or an unavailable recipe. `componentForOrderEntry` resolves each pair on the new copy. A missing helper forces a new sort. See lines 1475–1506 and 1533–1629.
4. The artboard assigns graph positions starting at zero. It resets its work list and discards the previous recipe. Components that never received a position start with `~0u`, all bits set in an unsigned integer.

The test in `tests/unit_tests/runtime/artboard_byte_range_test.cpp:463–490` compares each instance with a fresh sort for `juice.riv`, `entry.riv` and `artboardclipping.riv`. It checks pointer identity at every position.

```cpp
REQUIRE(instance->dependencyOrder().size() == sorted.size());
for (size_t p = 0; p < sorted.size(); p++)
{
  INFO("position " << p);
  REQUIRE(instance->dependencyOrder()[p] == sorted[p]);
}
```

## Follow a movement from the setter to the work list

A setter stores a new value immediately. The derived position can wait for the update. Imagine a shirt at (90, 50) and a badge six units to its right. The shirt stretches horizontal distances by two. Its badge therefore starts at horizontal position 102. Change the shirt's x coordinate to 100. The badge should reach 112.

The horizontal property has key 13 in `include/rive/generated/node_base.hpp:20–49`. The setter stops if the number is unchanged.

```cpp
void x(float value)
{
  if (m_X == value)
  {
    return;
  }
  RIVE_EDITOR_CHANGING(xPropertyKey, &m_X, &value);
  m_X = value;
  RIVE_EDITOR_CHANGED(xChanged());
  notifyPropertyChanged(xPropertyKey);
}
```

The name of the macro can mislead a reader. In a runtime build, `include/rive/core/editor_hooks.hpp:45–50` defines `RIVE_EDITOR_CHANGED(call)` as `call`. The change reaches `Node::xChanged` at `src/node.cpp:9`. It calls the following method in `src/transform_component.cpp:55–63`.

```cpp
void TransformComponent::markTransformDirty()
{
  if (!addDirt(ComponentDirt::Transform))
  {
    return;
  }
  markWorldTransformDirty();
}
```

`WorldTransformComponent::markWorldTransformDirty` in `src/world_transform_component.cpp:10–13` asks for recursive propagation.

```cpp
addDirt(ComponentDirt::WorldTransform, true);
```

Starting with clean nodes, the shirt receives local transform work and world transform work. The badge receives only world transform work. Its six-unit offset stays the same. The final `notifyPropertyChanged` in the setter also tells matching data bindings that their target changed. That is a separate route through `src/core.cpp:36–56` and [the binding system](08a-binding.md).

### Decode the flags

A bit holds one switch. The expression `1 << 6` shifts a single on bit six positions left, giving 64. The operator `|` combines switches. The operator `&` keeps switches on in both inputs. A tilde flips the switches. Read the flags in the context of the component that owns them.

| Value | Names from `include/rive/component_dirt.hpp` | Meaning |
|---:|---|---|
| 0 | `None` | No flags |
| 1 | `Collapsed` | Skip updates while collapsed |
| 2 | `Dependents` | Flag named for dependents. Propagation uses a separate Boolean argument |
| 4 | `Components` | The artboard has component work |
| 8 | `DrawOrder` | Recompute drawing order |
| 16 | `Path`, `TextShape`, `Skin` | Rebuild geometry, shape text or update bone matrices |
| 32 | `Vertices`, `TextCoverage` | Update vertex lists or affected text ranges |
| 64 | `Transform` | Recompute the local matrix |
| 128 | `WorldTransform` | Recompute the world matrix |
| 256 | `RenderOpacity` | Recompute inherited opacity |
| 512 | `Paint` | Refresh paint or request paint work |
| 1024 | `Stops` | Reorder gradient stops |
| 2048 | `LayoutStyle` | Update layout style |
| 4096 | `Bindings`, `DrawingPass` | Source binding change or inherited drawing pass |
| 8192 | `NSlicer`, `BindingsTarget` | Recalculate sliced geometry or handle a target change |
| 16384 | `ScriptUpdate` | Request a script update |
| 32768 | `Clipping` | Recalculate clipping |
| 65534 | `Filthy` | Initial work flags, all except collapse |

The shirt has 64 combined with 128, giving 192. The badge has 128. In `include/rive/component.hpp:209–221`, two similar checks ask different questions.

```cpp
inline bool hasDirt(ComponentDirt flag) const
{
  return (m_Dirt & flag) == flag;
}
static inline bool hasDirt(ComponentDirt value, ComponentDirt flag)
{
  return (value & flag) != ComponentDirt::None;
}
```

Ask the badge for both flags together. The one-argument member returns false because the badge lacks 64. The two-argument helper returns true because 128 overlaps. The distinction matters whenever a caller combines flags.

### Mark once and carry the right work forward

`bool Component::addDirt(ComponentDirt value, bool recurse)` defaults to local work. At `src/component.cpp:119–149`, a repeat request for flags already present returns false. A new request sets the bits before callbacks run. This prevents a callback that asks for the same flags from continually entering the same work.

```cpp
m_Dirt |= value;

onDirty(m_Dirt);

onComponentDirty(this);
```

`onDirty` sees the combined flags. When recursion is enabled, dependents receive the requested flags. The helper in `include/rive/dependency_helper.hpp:48–58` passes the recursion choice on.

```cpp
for (auto* d : m_Dependents)
{
  d->addDirt(value, true);
}
```

Two writes to x before the next update can therefore share one matrix calculation. The second write still stores the latest x. The repeated local flag stops a second cascade. A local paint change has a special route. With cached layers, `forwardDirtToLayerRasters` in `src/artboard.cpp:2036–2049` sends Paint to direct layer mask dependents. Otherwise an old cached picture could survive a color change.

## Find the next marked component

The component stores **what** to do. The artboard stores **where** to look. In `src/artboard.cpp:2005–2034`, `onComponentDirty` wakes a quiet list row, marks the drawing changed and increments the content revision and change serial. It sets the Components flag. For a valid graph position it also sets a bit in the work list.

```cpp
words[order >> 6] |= uint64_t(1) << (order & 63);
```

Each word holds 64 bits. Divide the position by 64 and keep the whole part for the word number. The remainder gives the bit number. Position 70 uses word 1, bit 6. Position 63 uses word 0, bit 63. These numbers count from zero.

`releaseDirtyOrder`, `resetDirtyOrder` and `nextDirtyOrder` in `src/artboard.cpp:2839–2887` manage this storage. Up to 64 positions fit in one member. A longer order uses an allocated array. Release uses the old count, so sorting releases storage before changing the order.

```cpp
const size_t words = (count + 63) / 64;
auto* bits = new uint64_t[words];
std::fill(bits, bits + words, ~uint64_t(0));
```

With 130 positions the array has three words. Initially all bits are on. The search masks off earlier positions, skips empty words and finds the lowest set bit. It returns the count when no valid position remains. Extra bits in the last word cannot select a component past the end.

## Predict when the walk restarts

The update loop checks marked positions in order. A change behind the current position can invalidate the work ahead. A change farther ahead can still be reached on this walk.

In `src/artboard.cpp:2889–3024`, `bool Artboard::updateComponents()` returns false immediately when the Components flag is absent. Otherwise it enters the update path and returns true at the end. This return value alone cannot tell you how many components changed.

```cpp
const int maxSteps = 100;
int step = 0;
auto count = m_DependencyOrder.size();
```

A step here means a walk through marked positions, possibly interrupted. It does not count individual nodes. Each step clears the artboard's Components flag before visiting nodes. Another notification can raise it again.

```mermaid
flowchart TD
    A{Components flag set?} -->|No| B[Return false]
    A -->|Yes| C[Start pass and clear Components flag]
    C --> D{Another marked position?}
    D -->|Yes| E[Clear position bit and save depth]
    E --> F{Collapsed or clean?}
    F -->|Yes| D
    F -->|No| G[Save work flags and clear them before update]
    G --> H[Update component and notify tracked readers]
    H --> I{Earlier position marked?}
    I -->|No| D
    I -->|Yes| J[End pass and increment step]
    D -->|No| J
    J --> K[If settled run due script work]
    K --> L{Components set and step below 100?}
    L -->|Yes| C
    L -->|No| M[Preserve due work and refresh changed rasters as needed]
    M --> N[Return true]
```

The runtime takes a copy of the component's flags. It clears the original before calling the component. That step lets a new request for the same work survive.

```cpp
component->m_Dirt = ComponentDirt::None;
#ifdef WITH_RIVE_SCRIPTING
uint64_t serial = ++m_updateSerial;
#endif
component->update(d);
didUpdate = true;
```

Suppose position 7 is updating. The artboard sets `m_DirtDepth` to 7. A notification for position 3 lowers the depth to 3. The loop tests the depth after the update.

```cpp
if (m_DirtDepth < i)
{
  break;
}
```

| Position marked during update 7 | What happens next |
|---|---|
| 9 | The walk can reach 9 in this pass. The Components flag can cause another check afterward |
| 7 | The strict comparison is false. The current search continues after 7. The next pass can revisit 7 |
| 3 | The walk breaks. The next pass searches again from zero |
| Outside the order | The artboard receives a change notification but marks no valid position for this component |

At 100 steps this call stops walking. The limit does not erase outstanding work. A subsequent call can find the Components flag still set. The limit applies per `updateComponents()` call. One `updatePass` can call it several times around joystick operations. See `src/artboard.cpp:3344–3392` and [the frame loop](07-frame.md).

A testing build checks a stronger condition after the walk settles. A component with work left must be collapsed or still marked. A violation prints the missed position and type and calls `abort()`. When components actually update, the runtime also refreshes content revisions up the host chain. That prevents an enclosing cached image from hiding a new result.

## Turn the new flags into a position

A transform is a rule for moving points. A matrix stores that rule as numbers. A local transform maps points into the parent's space. A world transform includes the chain of parents. In `src/transform_component.cpp:64–118`, `update` checks local transform, world transform, render opacity and drawing pass in that order.

```cpp
void TransformComponent::updateTransform()
{
  m_Transform = Mat2D::fromRotation(rotation());
  m_Transform[4] = x();
  m_Transform[5] = y();
  m_Transform.scaleByValues(scaleX(), scaleY());
}
```

Positions default to zero in `include/rive/generated/node_base.hpp`. Rotation starts at zero radians. Both scales start at one in `include/rive/generated/transform_component_base.hpp:21–29`. In `src/math/mat2d.cpp:10–19,240–246`, scaling changes the first four entries. It leaves the two position entries alone.

```cpp
inline Vec2D operator*(const Mat2D& m, Vec2D v)
{
  return {
      m[0] * v.x + m[2] * v.y + m[4],
      m[1] * v.x + m[3] * v.y + m[5],
  };
}
```

This rule comes from `include/rive/math/mat2d.hpp:112–123`. In the shirt example, after the move the six numbers are (2, 0, 0, 1, 100, 50). Put the badge at (6, 3) on the shirt. The badge's origin reaches (112, 53). A point two units right and one down on the badge reaches (116, 54). The runtime matrix multiplication and point operator reproduced this result in a small C++ check.

Read the product below from right to left. First apply the badge's local transform. Then apply the shirt's world transform. Without a parent transform the component uses its own local matrix.

```cpp
m_WorldTransform = m_ParentTransformComponent->m_WorldTransform *
                   m_Transform;
```

`updateWorldTransform` composes the matrix and then applies registered constraints in order. A constraint can therefore change the final pose. In `src/constraints/constraint.cpp:38–52`, a change limited to opacity or drawing pass skips extra transform work. The test excludes the collapse bit when making this decision.

`Node::localTransform` in `src/node.cpp:35–55` can recover a local matrix from the final world result. It multiplies by the inverse parent matrix to undo the parent's contribution. A parent with zero scale can make inversion impossible. The fallback is an identity matrix, which leaves a point unchanged. See `include/rive/node.hpp:24–40` for the cache invalidation during world updates.

Layout adds another position. In `tests/unit_tests/runtime/layout_transform_offset_test.cpp:57–99`, the fixture keeps the layout slot at horizontal position zero. The stored horizontal offset changes from 30 to 45. A zero-time advance applies that change without advancing a clock.

```cpp
REQUIRE(child->layoutX() == 0.0f);
artboard->advance(0.0f);
REQUIRE(child->transform()[4] == Approx(45.0f));
REQUIRE(child->transform()[5] == Approx(12.0f));
```

`Approx` allows small floating-point differences. The offset and the layout slot answer different questions. Also distinguish a node from the artboard itself. Artboard rotation and scale use `selfTransformChanged` in `src/artboard.cpp:2073–2103`. They can move the complete drawing without recalculating every child matrix.

## Follow a hidden component and a script reader

A collapsed component keeps its work until it can update. A script reader can need another update after a value it used has changed. Both cases explain why a later call still has work.

### Move a hidden option

`Component::collapse` in `src/component.cpp:171–196` returns false when the state already matches. A change toggles the flag, reports dirt, tells the artboard and updates attached bindings. A container normally propagates the state to children. A Solo lets one option remain active. Constraints, clipping shapes, masks, focus data and semantic data follow the Solo's own state. See `src/solo.cpp:16–29,77–119`.

In `tests/unit_tests/runtime/solo_test.cpp:92–156`, blue is visible and green is collapsed. The test moves both, then checks the cached world positions.

```cpp
scene.blue->x(scene.blue->x() + 10.0f);
scene.green->x(scene.green->x() + 100.0f);
scene.artboard->advance(0.0f);
```

```cpp
CHECK(visited < scene.artboard->dependencyOrder().size());
CHECK(scene.blue->worldTransform()[4] == Approx(blueX + 10.0f));
CHECK(scene.green->worldTransform()[4] == Approx(greenX));
```

Showing green marks its slot again. It then reaches the same matrix as a separate copy moved while visible. The test also compares visited slots against dirt notifications. A visit counts even when the update loop skips a collapsed component.

> **Key insight.** A component can keep its work flags after the artboard clears its position bit. Clearing the bit means the scheduler inspected that position. It does not prove that the component recalculated its result.

### Read a position that changes later

With scripting enabled, `ScriptedReadTracker` records which component and flags each script phase read. A serial number records when the read happened. In `src/scripted/scripted_read_tracker.cpp:139–228`, a later update matters only when the component matches and the flag sets overlap.

The fixture at `tests/unit_tests/runtime/scripting/scripting_context_artboard_test.cpp:318–388` reads local and world transforms at serial 10. Paint at 11 changes something else. World transform at 10 is already current.

```cpp
tracker.updated(muzzle, ComponentDirt::Paint, 11);
tracker.updated(muzzle, ComponentDirt::WorldTransform, 10);
CHECK_FALSE(tracker.hasDue());
```

Transform at 11 makes the reader due. When the ordinary walk settles, `runDue()` marks the reader for a script update and paint. `ranAgain` permits one such extra update per reader in this call. A second change at serial 12 stays due until the next call. An advance-phase read wakes the next advance separately.

```cpp
tracker.updated(muzzle, ComponentDirt::WorldTransform, 12);
CHECK_FALSE(tracker.runDue());
CHECK(tracker.hasDue());
CHECK(object.dirt == ComponentDirt::None);
tracker.beginUpdates();
CHECK(tracker.runDue());
```

## Release the graph safely

Arrows hold borrowed addresses. They cannot keep a component alive. The artboard controls the lifetime of its imported objects. Release players before their artboard and stop using pointers returned by searches when their owner disappears.

- `Core` keeps a linked list of data bindings that observe its properties. Copying a core leaves the original's observers behind. See `include/rive/core.hpp:31–83`.
- `addPropertyObserver` checks for duplicate subscriptions before prepending a link. A duplicate would form a loop. The guard asserts in a build with assertions and returns if execution continues. `removePropertyObserver` unlinks the match. See `src/core.cpp:57–96`.
- `Artboard::~Artboard` releases the work list, cleans up owned focus, stops applicable audio and unbinds. It checks live and rejected objects while their types remain readable. It detaches focus data and clears nested animation links before deleting ordinary objects. See `src/artboard.cpp:147–334`.
- The destructor releases counted view model instances after the hierarchy. Those instances own their values. Only the source deletes shared animations and state machines.

In `src/core.cpp:14–34`, the destructor saves the next observer before detaching the current one. Otherwise it could lose the route to the rest of the list.

```cpp
DataBind* o = m_firstObserver;
while (o != nullptr)
{
  DataBind* next = o->nextObserver();
  o->onTargetDestroyed();
  o = next;
}
m_firstObserver = nullptr;
```

## Practical challenge

An artboard has 130 graph positions. A shirt occupies position 63. Its badge occupies 70. Both are clean. The shirt keeps its horizontal scale of 2. Write x = 110 and then x = 120 before the next update. The badge stays at local x = 6.

Which positions become marked? Where does the badge land? What happens if the badge update marks position 3? Assume ordinary nodes, no constraints and no other writes.

### Answer

The shirt gets work value 192 in word 0 at bit 63. The badge gets work value 128 in word 1 at bit 6. The words hold one scheduling bit per position. Each component separately holds its work value. The second write changes the stored x without another transform cascade. The badge lands at 120 plus twice 6, or 132.

A new mark for position 3 during position 70 lowers the current depth. The walk stops after 70 and starts searching from zero on the next pass. It reaches position 3 first if no earlier bit is set. The badge runs again only if it receives more work.
