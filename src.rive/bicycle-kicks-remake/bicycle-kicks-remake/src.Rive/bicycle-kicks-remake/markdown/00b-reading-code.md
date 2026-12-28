# How to read a piece of the engine

Begin with [the pencil pass](00a-one-pass.md). When you meet an unfamiliar line in a later chapter, ask three questions. What does it read? What can it change? What can stop it? We will apply those questions to a controller, a leg, a picture and a slow frame.

## A small dictionary you can use immediately

Think of a function as an instruction card. Its name is the title. Its parameters are blanks you fill in. An argument is the actual value you put in a blank. A result is the answer it hands back. Some cards act on the game without handing back an answer. A signature is the first line that describes that agreement. A type tells you which sort of thing belongs in a blank.

| You see | Read it aloud | Try this |
|---|---|---|
| `g.owner` | Look up the owner in this match | Read 4 at a fresh user kickoff |
| `g.players[i]` | Select the player with number i | Use i equal to 4 for the opening striker |
| `g.owner == 0` | Is the owner zero? | During a clean pass the answer is true |
| `g.owner = 0` in Luau | Store zero in the owner slot | This changes the match |
| `g.clock += dt` | Add the elapsed time to the clock | A clock at 2 with a step of 0.1 becomes 2.1 |
| `g.goal -= dt` | Subtract elapsed time | A celebration counts down |
| `x < 3` and `x <= 3` | Below three and at most three | At exactly three only the second passes |
| `~=` in Luau or `!=` in C++ | Is different from | Two different player numbers pass this test |
| `a and b` or `a && b` | Require both answers to be true | A reachable ball on your own team still fails the interception rule |
| `a or b` | Accept the first truthy value, otherwise the second | A held key or a running press timer can start a chase |
| `g:method(x)` in Luau | Call a function with g as its first argument | The colon supplies the object that receives the call |
| `number?` in Luau | A number or the missing value nil | An omitted marker height can become zero |
| `return` | Stop this function here | Code below this point does not run on that path |
| `%` on nonnegative integers | Keep the remainder after division | 5 divided by 4 leaves 1 |
| `*` and `/` in arithmetic | Multiply and divide | 12 times 3 divided by 2 gives 18 |

The same symbol can have a different job in another language. In a C++ declaration, a star can mean a pointer, a value that refers to an object in memory. A null pointer refers to no object. An arrow such as `host->advance(seconds)` calls an operation on the object at that pointer. If the host is missing, the program must take another path before making the call. A pair of colons in `CoreRegistry::makeCoreInstance` locates the operation inside the registry. Angle brackets in `vec4<f32>` describe the kind of number inside the group. They are not comparisons there.

A byte offset counts from zero. The first byte is at offset zero, even when you call it the first byte. The Luau player list starts at one. The shader uses an instance number starting at zero. That is why the game sends the selected player number minus one. Confusing these conventions makes a perfectly drawn arrow follow the wrong child.

## Why a player stops at the target

Open the movement rule in your mind. A child is three squares left of a ball. The step would move them five squares. What should happen? The game takes the smaller distance, three, so the child lands on the target. Without the limit the child overshoots, turns around, overshoots again and shakes.

```luau
local step=math.min(r,speed*dt)
p.ux,p.uz=(x-p.x)/r,(z-p.z)/r
```

These lines are inside move in Match.luau. Here r is the distance still to go. Speed is in field units per second. The letters dt stand for the change in time in seconds. Multiplying cancels seconds and leaves a distance. The rule only enters the block if the distance exceeds 0.045 and speed is positive. That first test also prevents division by zero.

A direction is an arrow. For a target three units right and four toward you the arrow has length five. Divide the two changes by five to get 0.6 and 0.8. That new arrow has length one. This is normalization. Multiplying it by a two-unit step gives changes of 1.2 and 1.6. Their combined length is two. Without normalization diagonal movement can be too fast.

```mermaid
flowchart TD
    A[Find distance to target] --> B{Farther than 0.045 and speed positive?}
    B -->|No| C[Mark stationary]
    B -->|Yes| D[Mark moving and cap step at distance]
    D --> E[Divide each difference by distance]
    E --> F[Move one step and limit each position to the pitch]
```

A useful test is to ask for a target beyond the fence. The position can stop changing while the requested direction still points outward. The animation code measures actual travel between positions. That keeps footsteps from continuing just because someone holds a button. [Follow the sound check](24a-sound.md).

## How a bent leg changes a surface

Place a ruler on paper. Mark its ends A and B. Move A right by two squares. B also moves right by two if the ruler stays straight. Now rotate around A. B follows a circle. Translation moves the whole ruler. Rotation changes its direction. Scale changes its length. A transform combines operations like these.

A matrix is a rectangular table that describes how to combine coordinates. In two dimensions, the first column can tell you where a one-square right arrow ends up. The second tells you where a one-square up arrow ends up. To turn a point two right and one up, take two copies of the first transformed arrow and one of the second. Add the new origin for a position. Leave it out for a direction.

```text
In a grid where up is positive, turn a quarter turn counterclockwise.
Right (1, 0) becomes up (0, 1).
Up (0, 1) becomes left (−1, 0).
Two right plus one up becomes two up plus one left = (−1, 2).
Move the origin to (5, 3). The point arrives at (4, 5).
```

Reverse the order. Start at (2, 1), move by (5, 3), then rotate (7, 4) about the old origin. The result is (−4, 7). This is why [the order of joint transforms](10a-rigging.md) matters. In screen coordinates rows increase down the page. Check the direction of the vertical axis before deciding a turn has the wrong sign.

A radian measures an angle by how far you travel around a circle divided by the radius. The radius is the distance from center to edge. One full turn is about 6.283 radians, twice the number called pi, written π. For a circle of radius one, cosine gives the horizontal coordinate and sine the vertical coordinate when measuring from the right. At the start these are one and zero. After a quarter turn they are zero and one. Repeating a turn produces a smooth back-and-forth movement on either axis.

The match uses half a turn to shape a kick. At the start the shot timer is 0.34. At halfway it is 0.17. Dividing by 0.34 and subtracting from one gives the fraction already completed. Multiplying by π and taking sine gives zero at the start, one halfway and nearly zero at the end. The timer only decreases while the simulation advances. The shader gets the resulting swing in the last number of that player's second row. This is a continuous motion made from a countdown.

## How can a triangle have a picture on it?

Draw three dots and join them. Color the corners red, green and blue. At the midpoint of the first edge, mix half red and half green. At the center, mix a third of each. The three fractions are called barycentric coordinates. They add to one. A rasterizer finds the screen samples a triangle covers. It can carry values from corners to those samples.

A texture is a stored image. The letters u and v identify positions across and down the image. Zero and one mark its edges in normalized coordinates. Give each corner of the triangle a pair of these numbers. The graphics device can find a pair inside the triangle and use it to sample the image. For a surface tilted away from you, perspective makes equal steps on the surface look unequal on screen. Interpolating using the extra depth information prevents a painted stripe from sliding as the camera turns.

Here is the arithmetic for a line along one edge. The near corner has u equal to zero and a perspective divisor w equal to one. The far corner has u equal to one and w equal to two. At the screen midpoint use equal screen weights. Average u divided by w and divide by the average of one divided by w.

```text
Average of u divided by w = (0/1 + 1/2) / 2 = 0.25
Average of reciprocal w   = (1/1 + 1/2) / 2 = 0.75
Corrected u               = 0.25 / 0.75 = one third
```

The near half takes up more screen space. The screen midpoint arrives before the halfway point on the surface. If both divisors equal one, the formula gives one half again. A material number is a category. Halfway between material 4 and material 6 should not invent material 5. A flat value passes one corner's category to the whole triangle. Look for flat interpolation in the [lighting study](18-lighting.md).

## Why a curved edge takes more work than a solid square

Put a diagonal strip of paper across a square grid. Some squares are fully inside and some are only partly covered. Filling every touched square completely makes a staircase. Coverage means the fraction covered. A half-covered opaque red mark over white contributes half red and half white in the working color space. This smoothing is called anti-aliasing.

Now draw the outline twice. The second mark can darken a partly covered edge. A renderer must tell whether two pieces belong to one intended path or two separate paint operations. [The vector chapter](11-vector.md) explains what the renderer stores for a path. [The backend chapter](13a-backends.md) explains why different devices use different ways to store intermediate results.

```mermaid
flowchart LR
    A[Describe a curved outline] --> B[Estimate coverage at a pixel]
    B --> C[Apply paint and opacity]
    D[Color already there] --> E[Combine in drawing order]
    C --> E
    E --> F[New pixel color]
```

This diagram describes the result to reproduce. A device may combine steps. To check drawing order, start with black. Put half-opaque red on it, then half-opaque blue. The red starts at half and falls to a quarter when blue covers half. Blue contributes half. Swap the order and red becomes the stronger color. Grouping all red objects together can change the picture.

## How to think about speed

A processor that runs the rules can prepare the next picture while a graphics device draws the current one. Suppose preparation takes 4 milliseconds and drawing takes 10. With perfect overlap a long sequence could finish one picture every 10 milliseconds after startup. Forcing a wait after each submission can instead cost at least 14 per picture. A single picture can still need both stages before it reaches the screen. Throughput counts how often pictures finish. Latency measures the wait for one action to become visible.

**Key insight.** Pick a measurement that answers your question. A test that waits for every frame can compare the cost of isolated jobs. To investigate sluggish controls, also measure the time from button press to displayed response. See [the measurement procedure](26-measure.md). For a second test halve both image dimensions. The pixel count falls to a quarter. A much smaller time suggests pixel work or memory traffic matters. Almost no change suggests looking at geometry, submission, waits and the simulation next. Neither result alone identifies the cause.
