# Fit the team sheet into a small window

Cut a rectangular hole in a sheet of paper. Slide a long strip of player portraits behind it. **Layout** gives each portrait a place. **Scrolling** changes which part of the strip you see. **Virtualization** lets the program keep only a selection of portraits active.

The rectangle is a **viewport**. The strip is the **content**. Their widths can differ. Try the team sheet as a teaching example. We have no evidence that the supplied game uses this list for its players. All source paths start at the sibling rive-runtime folder.

Read [the dependency graph](35-runtime-core.md) for how a change gets scheduled. Read [text shaping](14-text.md) to see how the letters in a name can change the space it needs.

## A measurement is work

Suppose a player changes the name on their card. A small label may need more room. The style describes how the box should fit its contents. Its bounds describe where its edges ended up. Finding the label by name can succeed before its bounds have useful values.

Start inside the artboard. The build option WITH_RIVE_LAYOUT includes this layout path. The two ampersands mean both tests must pass. The two vertical bars mean either test inside the parentheses suffices.

`src/artboard.cpp` lines 3191–3201

```cpp
void Artboard::syncStyleChangesWithUpdate(bool forceUpdate)
{
#ifdef WITH_RIVE_LAYOUT
  if (syncStyleChanges() && (m_updatesOwnLayout || forceUpdate))
  {
    calculateLayout();
    updateLayoutBounds(/*animation*/ true); // maybe use a static to allow
                                            // the editor to set this.
  }
#endif
}
```

The program first synchronizes style changes. Even a forced update in this function needs that first test to return true. When the artboard owns layout or the caller requests the update, calculation precedes publication of the bounds.

```mermaid
flowchart TD
 A[Sync style changes] --> B{Changes to process?}
 B -->|No| C[Leave this function]
 B -->|Yes| D{Own layout or force update?}
 D -->|No| C
 D -->|Yes| E[Calculate sizes with Yoga]
 E --> F[Update layout bounds]
```

Yoga is the library that calculates the boxes. At this entry point the artboard passes a special floating point value twice. NAN means “not a number”. Here it represents a dimension that the caller leaves unspecified.

`src/artboard.cpp` lines 3277–3277

```cpp
  calculateLayoutInternal(NAN, NAN);
```

Read each question mark as a choice. If the condition is true, take the first value. Otherwise take the value after the colon. An intrinsically sized box can get its size from its contents.

`src/layout_component.cpp` lines 1583–1600

```cpp
void LayoutComponent::calculateLayoutInternal(
    float availableWidth,
    float availableHeight)
{
  auto actualAvailWidth = std::isnan(availableWidth) && m_style &&
                                  m_style->intrinsicallySized()
                              ? availableWidth
                              : width();
  auto actualAvailHeight = std::isnan(availableHeight) && m_style &&
                                   m_style->intrinsicallySized()
                               ? availableHeight
                               : height();
  YGNodeCalculateLayout(
      &m_layoutData->node,
      actualAvailWidth,
      actualAvailHeight,
      YGDirection::YGDirectionInherit);
}
```

For example, suppose width() returns 320. An unspecified width and an intrinsic style let Yoga receive the unspecified value. Without that style the function passes 320. Even a finite argument of 240 selects width() in this particular function. Check the actual box width before assuming that passing a window size here will resize it.

The alternative implementation in a build without layout has an empty body. A successful call to that function cannot establish that the program computed the edges.

`src/layout_component.cpp` lines 2322–2325

```cpp
void LayoutComponent::calculateLayoutInternal(
    float availableWidth,
    float availableHeight)
{}
```

When a field is too small or text spills past an edge, record three numbers separately. Measure the calculated box, the content inside it and the final screen rectangle. Scaling a camera changes the last measurement. Recalculating a label's bounds changes the first two.

## Slide left to see farther right

Use a horizontal row with no loop. Give the viewport 220 units of width. Place the content 20 units from its left edge. The effective width for scrolling is 200. An offset past the far edge cannot produce a negative width. A vertical-only constraint takes a different branch.

`src/constraints/scrolling/scroll_constraint.cpp` lines 80–85

```cpp
float ScrollConstraint::viewportWidth()
{
  return direction() == DraggableConstraintDirection::vertical
             ? viewport()->layoutWidth()
             : std::max(0.0f, viewport()->layoutWidth() - content()->layoutX());
}
```

Make the content 500 units wide. We can see 200 divided by 500, or 0.4 of it. A short strip gives a maximum ratio of one. Empty content also gives one, avoiding division by zero.

`src/constraints/scrolling/scroll_constraint.cpp` lines 94–101

```cpp
float ScrollConstraint::visibleWidthRatio()
{
  if (contentWidth() == 0)
  {
    return 1;
  }
  return std::min(1.0f, viewportWidth() / contentWidth());
}
```

Now leave ten units of padding at the right. Reaching the end requires moving the strip left by 310 units. The calculation is 200 minus 500 minus 10. The starting position is zero.

`src/constraints/scrolling/scroll_constraint.cpp` lines 126–135

```cpp
float ScrollConstraint::maxOffsetX()
{
  if (loopsX())
  {
    return -std::numeric_limits<float>::infinity();
  }
  return std::min(
      0.0f,
      viewportWidth() - contentWidth() - viewport()->paddingRight());
}
```

The word max in maxOffsetX describes the far end of travel. Its numeric value can be negative. A looping strip can continue indefinitely. On that path a finite end would be the wrong control.

A clamp keeps a number between two limits. Without active physics, a request for minus 400 stops at minus 310. A request for positive 15 stops at zero. With physics enabled the constraint delegates the choice to that object. A looping strip returns its offset directly.

`src/constraints/scrolling/scroll_constraint.cpp` lines 146–166

```cpp
float ScrollConstraint::clampedOffsetX()
{
  if (loopsX())
  {
    return offsetX();
  }
  if (maxOffsetX() > 0)
  {
    return 0;
  }
  if (m_physics != nullptr && m_physics->enabled())
  {
    return m_physics
        ->clamp(
            Vec2D(maxOffsetX(), maxOffsetY()),
            Vec2D(minOffsetX(), minOffsetY()),
            Vec2D(m_offsetX, m_offsetY))
        .x;
  }
  return math::clamp(m_offsetX, maxOffsetX(), 0);
}
```

The clamped physics implementation handles the two axes separately. A pair of numbers called a vector carries the horizontal and vertical values together.

`src/constraints/scrolling/clamped_scroll_physics.cpp` lines 30–35

```cpp
Vec2D ClampedScrollPhysics::clamp(Vec2D rangeMin, Vec2D rangeMax, Vec2D value)
{
  return Vec2D(
      math::clamp(value.x, rangeMin.x, rangeMax.x),
      math::clamp(value.y, rangeMin.y, rangeMax.y));
}
```

For a list translated by minus 120 units, the hole now begins at position 120 on the paper. That is the reason for the sign change in the virtualizer. It checks for positive content size before doing cycle arithmetic.

`src/constraints/scrolling/scroll_virtualizer.cpp` lines 93–102

```cpp
  bool isHorz = direction == VirtualizedDirection::horizontal;
  double contentSize = isHorz ? scroll->contentWidth()
                              : scroll->contentHeight();
  if (contentSize > 0.0f)
  {
    float normalizedOffset = -offset;
    m_direction = direction;
    m_viewportSize = isHorz ? scroll->viewportWidth()
                            : scroll->viewportHeight();
    m_infinite = scroll->infinite();
```

For a nonpositive translation it can remove whole lengths. In our example 120 divided by 500 rounds down to zero, so the search still starts at 120. The function fmod returns the remainder after division.

`src/constraints/scrolling/scroll_virtualizer.cpp` lines 117–126

```cpp
    else
    {
      int offsetMultiplier = static_cast<int>(
          std::floor(normalizedOffset / contentSize));
      m_offset = offsetMultiplier > 0 ? std::fmod(
                                            normalizedOffset,
                                            offsetMultiplier * contentSize)
                                      : normalizedOffset;
    }
    virtualize(scroll, children);
```


## Build a smaller example you can solve by hand

Start over with five cards, each 40 units wide. Put a gap of ten between neighbors. Use no padding. A **line** here is one item along the scrolling direction. With wrapping, a line can hold several cards. Start counting at zero.

| Line | Start | End | Touches the interior from 50 to 140? |
|---|---|---|---|
| 0 | 0 | 40 | No |
| 1 | 50 | 90 | Yes |
| 2 | 100 | 140 | Yes |
| 3 | 150 | 190 | No |
| 4 | 200 | 240 | No |

The content ends at 240. A repeating row starts its next copy at 250 because that copy needs a leading gap. The header computes these quantities separately.

`include/rive/constraints/scrolling/virtual_layout.hpp` lines 39–48

```cpp
  // Extent along the scroll axis, without padding or a trailing gap.
  float extent() const
  {
    return m_lineCount == 0
               ? 0.0f
               : m_lineStart[m_lineCount - 1] + m_lineExtent[m_lineCount - 1];
  }

  // Distance between a line and its copy in the next carousel cycle.
  float cycleExtent() const { return extent() + m_gap; }
```

Build the line table with beginLinear, beginSegment, five calls to addItem and one call to end. Each scroll child starts a segment. The running position jumps by the item size plus the gap. The trailing maximum remembers the farthest end seen so far.

`src/constraints/scrolling/virtual_layout.cpp` lines 212–222

```cpp
void VirtualLayout::addItem(float extent, float flowExtent)
{
  if (!m_wraps)
  {
    pushLine(m_running, extent);
    m_trailing = std::max(m_trailing, m_running + extent);
    m_trailingMax.back() = m_trailing;
    m_running += extent + m_gap;
    m_itemCount++;
    return;
  }
```

Wrapping changes the rule. Think of words in a paragraph. A word moves to the next row when adding the gap and word would overflow this row. Exactly filling the row is allowed. A grid breaks when it has used its allotted columns.

`src/constraints/scrolling/virtual_layout.cpp` lines 223–230

```cpp
  // Flex wrap breaks before an item that would overflow a non-empty line;
  // a grid row breaks once its columns are full.
  if (m_lineOpen &&
      (m_grid ? m_itemCount - m_lineFirstItem[m_lineCount - 1] >= m_columnCount
              : m_lineFlowUsed + m_flowGap + flowExtent > m_flowExtent))
  {
    closeLine();
  }
```


## How to find two cards without checking all five

A **binary search** rules out about half the remaining positions at each step. It needs an ordered question. Consider “has any card up through this index ended beyond 50?” Once the answer becomes yes it stays yes. The running maximum gives that guarantee.

In the next block lo is the lowest candidate index. hi is the first index outside the search. Shifting the sum right one binary digit divides it by two and drops the fraction. This selects the middle index.

`src/constraints/scrolling/virtual_layout.cpp` lines 365–382

```cpp
int VirtualLayout::firstTrailingPast(float value, bool inclusive) const
{
  int lo = 0, hi = m_lineCount;
  while (lo < hi)
  {
    int mid = (lo + hi) >> 1;
    float edge = m_trailingMax[mid];
    if (edge > value || (inclusive && edge == value))
    {
      hi = mid;
    }
    else
    {
      lo = mid + 1;
    }
  }
  return lo;
}
```

The header gives inclusive a default value of false. In the example we test card 2 first. Its end of 140 is beyond 50. Move hi to 2. Card 1 also passes, so hi becomes 1. Card 0 fails. Now lo and hi both equal 1. The first card is 1.

Finding the last card needs a second question. Which is the last start strictly before 140? The answer is 2. A start exactly at 140 would be outside. The search returns one less than the first index where all remaining starts are too late.

`src/constraints/scrolling/virtual_layout.cpp` lines 345–363

```cpp
int VirtualLayout::lastStartBefore(float value) const
{
  // The lowest start from each line on only grows, so the first line from
  // which every start is at or past value bounds the answer.
  int lo = 0, hi = m_lineCount;
  while (lo < hi)
  {
    int mid = (lo + hi) >> 1;
    if (m_startSuffixMin[mid] >= value)
    {
      hi = mid;
    }
    else
    {
      lo = mid + 1;
    }
  }
  return lo - 1;
}
```

**Key insight.** Real layouts can overlap. Raw positions can even go backwards. Rive keeps ordered summaries so both searches still work.

Try widths 60, 10 and 50 with a gap of minus 20. The starts are 0, 40 and 30. The ends are 60, 50 and 80. The farthest ends so far become 60, 60 and 80. To order the other search, walk from the last card to the first. At each step keep the smallest start still ahead, including this card. The resulting table from left to right reads 0, 30 and 30.

`src/constraints/scrolling/virtual_layout.cpp` lines 264–269

```cpp
  float lowest = std::numeric_limits<float>::infinity();
  for (int line = m_lineCount - 1; line >= 0; line--)
  {
    lowest = std::min(lowest, m_lineStart[line]);
    m_startSuffixMin[line] = lowest;
  }
```

For the interval from 31 to 35, cards 0 and 2 overlap the hole. Card 1 starts too late. The returned range still includes card 1 because it spans the first through last candidate. Treat the result as a range of work. It need not describe exact pixel visibility.

```mermaid
flowchart TD
 A[Item sizes and gaps] --> B[Keep largest end so far]
 A --> C[Keep smallest remaining start]
 B --> D[Find first line past near edge]
 C --> E[Find last line before far edge]
 D --> F[Continuous candidate range]
 E --> F
 F --> G[Add buffer on each side]
 G --> H[Keep these lines active]
```

## Predict what stays alive

The empty range uses an end of minus one. A nonempty range includes both endpoint indices. The visible indices and the active indices can differ.

`include/rive/constraints/scrolling/virtual_layout.hpp` lines 15–27

```cpp
struct VirtualWindow
{
  int start = 0;
  int end = -1;
  int visibleStart = 0;
  int visibleEnd = -1;

  bool isEmpty() const { return end < start; }
  bool isVisible(int line) const
  {
    return line >= visibleStart && line <= visibleEnd;
  }
};
```

An empty list returns immediately. On a finite list, reaching beyond every end selects the last line. A looping list can instead select the next cycle's first line. The finite range keeps its end at least as large as its start.

`src/constraints/scrolling/virtual_layout.cpp` lines 390–410

```cpp
  int n = m_lineCount;
  if (n == 0)
  {
    return VirtualWindow();
  }
  // First line still on screen: its trailing edge is past the offset.
  int start = firstTrailingPast(offset);
  if (start == n)
  {
    // Only a carousel's trailing gap can be past every line; the next
    // cycle's first line is the one coming in.
    start = infinite ? n : n - 1;
  }

  // Last line on screen: the last one starting before the far edge.
  float limit = offset + viewport;
  int end;
  if (!infinite)
  {
    end = std::max(start, lastStartBefore(limit));
  }
```

In our five-card row, lines 1 and 2 are visible. A buffer of one adds line 0 before them and line 3 after them. Four cards can now start or continue animation. With no clipping, a supposedly hidden buffer card can still contribute paint.

`src/constraints/scrolling/scroll_virtualizer.cpp` lines 135–150

```cpp
  auto layout = scroll->virtualLayout();
  if (layout == nullptr || layout->segmentCount() != (int)children.size())
  {
    return;
  }
  bool isHorz = m_direction == VirtualizedDirection::horizontal;
  int totalItemCount = layout->itemCount();

  // Keep `virtualizeBuffer` lines realized on each side of the visible range
  // so items are mounted and advancing before they scroll in. Buffered items
  // are drawn (clipped away by a normal viewport), but stay out of the
  // visible range, which is what reports measured sizes back to us.
  int buffer = std::min(
      static_cast<int>(scroll->virtualizeBuffer()),
      totalItemCount);
  auto window = layout->window(m_offset, m_viewportSize, m_infinite, buffer);
```

The earlier size check rejects a missing table or a different number of segments and children. It prevents pairing a stale set of ranges with the current children. The buffer limit prevents adding the same line twice on a short loop.

`src/constraints/scrolling/virtual_layout.cpp` lines 448–455

```cpp
  int extra = std::max(0, count - (end - start + 1));
  int before = std::max(0, std::min(buffer, cycles ? extra : start));
  int after = std::max(
      0,
      std::min(buffer, cycles ? extra - before : count - 1 - end));
  window.start = start - before;
  window.end = end + after;
}
```

A larger buffer trades more active work for a better chance that the next card is ready. Building the summaries takes a pass over the data. Each finite boundary search takes about one additional comparison when the list doubles. That estimate excludes measuring, mounting, updating and painting cards. See [frame costs](13-performance.md) before drawing a conclusion about total speed.

## Challenge

Keep the five cards. Set the near edge to 90, the far edge to 150 and the buffer to two. Which cards will the program prepare? What if you remove all the cards?

Card 1 ends exactly at 90. The default near test excludes it. Card 3 starts exactly at 150. The far test excludes it. Only card 2 is inside. Two extra lines on each side keep all five active. Removing all cards returns an empty window before the searches run. Compare that result with a gap that contains no ink inside a nonempty list. That case can still produce a candidate.
