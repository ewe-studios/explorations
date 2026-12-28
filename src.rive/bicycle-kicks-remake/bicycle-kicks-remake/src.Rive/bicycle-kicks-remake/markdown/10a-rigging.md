# Bend a knee and follow the fabric

A bone controls a coordinate system. A skin tells each point in a drawing how much to follow each bone. That distinction explains why a knee can reach exactly the right place while the shorts still pinch. To diagnose the problem, calculate the joint positions first. Then follow one point on the shorts through the skin.

This is a worked two-dimensional (2D) example using the sibling `rive-runtime` checkout. The game's `build/inventory.txt` has no ordinary Bone, Skin or Mesh records. The [Forward shader](03-shaders.md) gives us a different example of joint selection. We will compare the two after tracing the 2D path. All positions and lengths in this exercise use artboard units.

## Build a chain from hip to ankle

Try this with two strips of paper and a pin through their ends. Swing the lower strip around the pin. The pin stays still. Move the upper strip and the pin moves with it. The upper strip is the parent. The lower one is its child.

Picture a cutout with a pin at the hip, another at the knee and a third at the ankle. A rigid thigh holds the first two pins a fixed distance apart. Turning the thigh moves the knee. Turning the lower leg independently leaves the knee in place and moves the ankle.

The first bone needs a free starting position. The root implementation in `src/bones/root_bone.cpp` lines 5–21 allows a parent container and tracks changes to both coordinates.

```cpp
void RootBone::xChanged() { markTransformDirty(); }
void RootBone::yChanged() { markTransformDirty(); }
```

An ordinary child validates its parent as a bone in `src/bones/bone.cpp` lines 10–25. Its coordinates in the parent's local space come from lines 35–37.

```cpp
float Bone::x() const { return parent()->as<Bone>()->length(); }

float Bone::y() const { return 0.0f; }
```

A local point uses the bone's own axes. A world point here uses the common artboard axes, before the camera or canvas transform. A bone points along its local positive x axis. Lines 39–42 convert its tip to the common space.

```cpp
Vec2D Bone::tipWorldTranslation() const
{
  return worldTransform() * Vec2D(length(), 0);
}
```

Read each pair of coordinates as (distance right, distance down) from the origin. A positive quarter turn takes a rightward bone straight down. Place the hip at (100, 80). Give the thigh length 40 and angle 90 degrees. Use a screen with y increasing downward. The knee lands at (100, 120). Give the shin length 30 and a local angle of minus 90 degrees. Its world angle becomes zero, so the ankle lands at (130, 120). This calculation assumes unit scale and no skew.

Change the thigh length to 45. The knee and ankle both move down five units. The runtime marks the child transform dirty at lines 27–33. Dirty means a previously calculated value may need an update.

```cpp
for (auto bone : m_ChildBones)
{
  bone->markTransformDirty();
}
```

This approach is forward kinematics. We specify angles and ask where the foot ends up. It works well for a freely swinging leg during a run.

```mermaid
flowchart LR
    H[Hip position] --> T[Thigh transform]
    T --> K[Knee at thigh tip]
    K --> S[Shin transform]
    S --> A[Ankle at shin tip]
    G[Desired boot position] -. target .-> I[Inverse kinematics constraint]
    I -. solved rotations .-> T
    I -. solved rotations .-> S
```

## Ask the foot to meet the ball

For a planted foot or a ball strike, we may know the desired ankle position first. Inverse kinematics solves for angles that can reach that target. Imagine directing a kick by dragging a point near the ball.

Attach the inverse kinematics constraint to the shin. Set `parentBoneCount` to 1 to include the thigh. The default is zero in `include/rive/generated/constraints/ik_constraint_base.hpp:21–23`. In `src/constraints/ik_constraint.cpp:23–75`, a parent that is not a bone gives `InvalidObject`. The runtime walks up the available parents and reverses the list into hip-to-foot order.

At lines 232–299, `IKConstraint::constrain` skips a missing or collapsed target. One bone points at the target with `solve1`. Two use `solve2`. A longer chain pairs each earlier link with the tip in turn. If the last solution still controls a bone, the solver restores its starting rotation before mixing. Repeated half-strength updates would otherwise creep toward full strength.

```cpp
if (tgt == nullptr || tgt->isCollapsed())
{
  return;
}
```

The two-bone solver in `src/constraints/ik_constraint.cpp` lines 114–130 brings the hip, knee, ankle and target into the space of the first bone's parent. This removes the common parent transform from the calculation.

```cpp
pA = iworld * pA;
pC = iworld * pC;
pB = iworld * pB;
pBT = iworld * pBT;
```

Here `pA` is the hip, `pC` the knee, `pB` the ankle and `pBT` the target. Subtract two points to get an arrow from the second point to the first. The solver measures three lengths. Here `a` is the lower segment, `b` the upper segment and `c` the distance to the desired endpoint.

```cpp
Vec2D av = pB - pC, bv = pC - pA, cv = pBT - pA;
float a = av.length(), b = bv.length(), c = cv.length();
```

Return to lengths 40 and 30. Place the target 50 units directly right of the hip. The triangle has sides 30, 40 and 50. The law of cosines yields the angle between the target direction and the thigh. Lines 132–137 clamp the argument of the inverse cosine to its valid range.

```cpp
float A = std::acos(std::max(
    -1.0f,
    std::min(1.0f, (-a * a + b * b + c * c) / (2.0f * b * c))));
```

The top of the fraction is 40 squared plus 50 squared minus 30 squared. The numerator is 3,200. The denominator is 4,000. An inverse cosine of 0.8 gives about 36.87 degrees. The interior knee angle is 90 degrees. Two possible knees lie on opposite sides of the line to the target. Lines 163–172 choose the side for adjacent bones.

```cpp
else if (invertDirection())
{
  r1 = atan2(cv) - A;
  r2 = -C + math::PI;
}
else
{
  r1 = A + atan2(cv);
  r2 = C - math::PI;
}
```

The default branch places the knee at (132, 104). The shin contributes (18, −24), bringing the ankle to (150, 80). The opposite bend places the knee at (132, 56). Both touch the same ball. Choosing the wrong bend can make a perfectly solved leg look broken.

At a distance of 90 the target exceeds the combined length of 70. Clamping keeps the angle calculation in range for these positive lengths. It cannot create the missing 20 units of reach. Handle coincident targets and zero lengths separately in a port because the expression divides by lengths.

Lines 301–318 wrap the angular difference across the half-turn boundary before scaling it by strength.

```cpp
float angle = fromAngle + diff * strength();
constrainRotation(fk, angle);
```

From 170 to minus 170 degrees the short turn is positive 20 degrees. Half strength gives 180 degrees. Mixing the raw angle values directly would give zero. Half strength also gives no guarantee that the ankle travels halfway along a straight line. The solver mixes rotations.

## Attach the drawing without moving it at rest

The bind pose is the pose in which an artist attached the artwork to the skeleton. Suppose a cloth point already sits ten units right of a knee at (100, 120). Applying the knee's world translation again would move that point from (110, 120) to (210, 240).

A vertex is one point in the drawing. A matrix stores a rule for moving a point. An inverse matrix undoes that move. The bind pose is the pose in which the artist attached the drawing to the bones.

A tendon associates a bone with the transform it had at binding. In `src/bones/tendon.cpp` lines 10–30 the runtime collects six numbers for a 2D affine transform and computes its inverse.

```cpp
bind.invert(&m_InverseBind);
```

The inverse asks where a world point lay relative to the old bone. In this translation-only bind pose the answer is (10, 0). A new knee at (132, 104) with a 90 degree rotation places that local point at (132, 114).

In `src/bones/skin.cpp` lines 43–74 each tendon contributes a matrix that performs these two operations in order. Read the product from right to left.

```cpp
auto world = tendon->bone()->worldTransform() * tendon->inverseBind();
```

> **Key insight.** At rest, a valid bone transform multiplied by its own inverse gives the identity. A jump at bind time is a useful signal to check coordinate spaces and inverse matrices before editing animation curves.

A zero scale can prevent inversion. The comment in `tendon.cpp` lines 18–23 describes the identity fallback. A missing bone reference takes a different error path. At lines 30–40 a missing or wrong-type bone gives `InvalidObject` in the runtime. An editor build returns `MissingObject` so a later update can supply the bone. A tendon without a Skin parent also gives `MissingObject` during `onAddedClean`.

```mermaid
flowchart TD
    V[Authored vertex] --> W[Skin transform into bind space]
    T[Current bone times inverse bind] --> P[Matrix table]
    I[Four index bytes] --> P
    P --> M[Weighted matrix sum]
    B[Four weight bytes] --> M
    W --> D[Deformed world point]
    M --> D
    D --> C[Curve anchor or handle]
    D --> P2[Image mesh positions]
    P2 --> Q[Draw image mesh]
    U[Image coordinates and triangle indices] --> Q
```

## Calculate one vertex with two influences

The skin reserves six floats for identity at slot zero in `src/bones/skin.cpp` lines 162–171. Two tendons give eighteen floats altogether. Their transforms start at offsets six and twelve. Weights select slots by tendon order.

The evaluator in `src/bones/weight.cpp` lines 50–73 takes up to four index bytes and four weight bytes. Each byte occupies eight bits. Shifting the requested byte into the low position and masking it gives an integer from zero through 255.

```cpp
return (data >> (index * 8)) & 0xFF;
```

The prefix `0x` means base sixteen. Each pair of digits stores one byte. Read the pairs from right to left because the first shift is zero. The mask `& 0xFF` keeps just the last byte.

Use indices `0x00000201` and weights `0x000055AA`. The first pair selects slot one with weight 170. The second selects slot two with weight 85. The remaining weights are zero. The evaluator skips them.

```cpp
float normalizedWeight = weight / 255.0f;
int index = encodedWeightValue(i, indices);
size_t startBoneTransformIndex = (size_t)index * 6;
```

Suppose the first matrix alone would put the cloth point at (120, 105). The second gives (132, 114). Two thirds of the first point plus one third of the second gives (124, 108). The runtime sums corresponding matrix components first and transforms the point once at lines 79–87. Multiplication distributes over addition, so the arithmetic agrees.

```cpp
return Mat2D(xx, xy, yx, yy, tx, ty) * (world * inPoint);
```

The bounds check at lines 74–78 skips unknown slots. There is no final division by the sum of surviving weights. A bad slot can therefore pull points toward the origin. If slot two is invalid, only two thirds of (120, 105) remains. You get (80, 70). If no weight survives, the zero matrix gives (0, 0). A vertex with no Weight object takes a separate path in `src/shapes/vertex.cpp` lines 5–12 and 17–35. It keeps its authored coordinates.

## Make the surface follow

A vector outline needs control points as well as anchors. In `src/shapes/cubic_vertex.cpp` lines 72–101 the runtime deforms the anchor through the base class. It also evaluates the incoming and outgoing handles with their own weights.

```cpp
cubicWeight->inTranslation() = Weight::deform(
    inPoint(),
    cubicWeight->inIndices(),
    cubicWeight->inValues(),
    worldTransform,
    boneTransforms);
```

If the anchor follows the shin while one handle stays with the thigh, the curve can develop a kink. Inspect the handles at maximum bend. A clean rest outline alone cannot reveal this defect.

An image mesh instead divides a picture into triangles. Positions tell the renderer where each corner lands. The two image coordinates, called U and V, tell it which part of the image belongs there. Indices group corners into triangles. In `src/shapes/mesh.cpp` lines 137–165 the runtime builds UV and index buffers. Lines 178–187 update positions when vertices change.

```cpp
if (skin() != nullptr)
{
  skin()->deform({(Vertex**)m_Vertices.data(), m_Vertices.size()});
}
m_VertexRenderBufferDirty = true;
```

At lines 50–72 the runtime rejects a missing index buffer or an index outside the vertex list. Separately, `Mesh::hasTriangles` checks for a buffer and a count divisible by three. For example, four corners numbered 0 through 3 can form triangles (0, 1, 2) and (2, 3, 0).

Lines 207–242 write the new positions and submit the image mesh. A logo mapped to those same UVs bends with the shirt. Skinned positions already include the world transform. Lines 263–269 return identity in that case. A second parent transform would cause the double translation we calculated above.

## Compare the supplied game

In `build/names.txt` lines 79418–79420 the Forward program selects joint entries in a group assigned to a player.

```wgsl
let base_1 = (id_9 * 15u);
let a_3 = rig.joint[(base_1 + u32(v_7.position.w))];
let b = rig.joint[(base_1 + u32(v_7.weights.x))];
```

Both systems need a stable mapping between vertex data and transforms. The shader has its own packing and three-dimensional math. Applying the 2D four-byte evaluator to these fields would assume a format the game does not establish. Follow [the mesh study](17-mesh.md) for that path and [the effects chapter](10b-effects.md) for what can happen around contact.
