# From a nickname to the curves on a scoreboard

A player enters a name. The game needs to count it, select it, position it and paint it. Each operation needs a different unit. This chapter follows two entry points into text rendering. The first comes from the supplied game file. The second comes from the editable game script.

## Count a name three ways

Write the letter e and then add an acute accent above it. A reader sees one accented letter. The computer can store that same appearance as a single character code or as two codes, one for the letter and one for the accent. The font may supply a combined drawing or separate shapes. Counting the shapes cannot reliably tell you where to put the cursor.

Try the two spellings in Python. The backslash followed by `u` and four hexadecimal digits names a Unicode code point. Hexadecimal uses sixteen digits, zero through nine followed by A through F.

```python
for name in ("\u00e9", "e\u0301"):
    print(name, len(name), len(name.encode("utf-8")))
```

The outputs give one code point in two bytes and two code points in three bytes. Both spellings normally form one visible unit. A byte limit, a code-point limit and a limit on visible units therefore admit different names. The next example determines which count this runtime checks.

## What the asset tells us

These are decoded records. The number at the start of each row denotes a byte offset in the asset. The names identify the editor objects.

Source `build/inventory.txt:155–159`

```text
10029610 TextInput {'multiline': 0, 'selectAllOnFocus': 1, 'maxCharacters': 10, 'name': 'Nickname', 'parentId': 12}
10029634 DataBindContext {'sourcePathIds': (2, '0000'), 'propertyKey': 817, 'flags': 10}
10029649 TextStyle {'fontSize': 36.0, 'fontAssetId': 2, 'name': 'Handwriting', 'parentId': 15}
10029676 TextStyleAxis {'tag': 2003265652, 'axisValue': 700.0, 'name': 'Weight', 'parentId': 16}
10029702 TextInputSelection {'name': 'Highlighter', 'parentId': 15}
```

The nickname field selects all text when it receives focus. It permits one line and sets a limit of ten. Its style refers to font asset 2, size 36, with a weight axis set to 700. The name `Handwriting` labels a style. It cannot establish the font family by itself. The nearby binding record alone cannot establish the timing of each change to the lobby.

A **code point** is a number assigned by Unicode. A text encoding tells us how to store those numbers as bytes. In UTF-8, the letter A occupies one byte. A precomposed é occupies two. The sequence e followed by a combining acute accent occupies three. The latter two examples can look identical.

Here is how the local runtime computes the insertion budget. A selection has two endpoints, measured in code points. Its end is exclusive. The existing selection will be replaced, so only the remaining text consumes space.

Source `../rive-runtime/src/text/raw_text_input.cpp:171–183`

```cpp
size_t RawTextInput::fittingCount(Span<const Unichar> codePoints)
{
  size_t count = codePoints.size();
  if (count != 0 && m_maxCharacters != 0)
  {
    size_t first = std::min(
        (size_t)m_cursor.first().codePointIndex(),
        length());
    size_t last = std::min((size_t)m_cursor.last().codePointIndex(), length());
    size_t kept = length() - (last - first);
    size_t room = m_maxCharacters > kept ? m_maxCharacters - kept : 0;
    count = std::min(count, room);
  }
```

Suppose nine code points are present. Select indices 2 through 5 by setting the end to 6. Five survive. A paste of eight can insert at most five before any additional constraints. If the selection spans everything, ten fit. A multi-code-point emoji can consume several places while appearing as one symbol.

**Key insight.** The input budget counts code points. A user sees grapheme clusters, the units usually treated as individual visible characters. The renderer places glyphs, the shapes chosen by the font. Each count answers a different question. A faithful input implementation should test all three.

### Check the line limit after counting characters

The next branch in `../rive-runtime/src/text/raw_text_input.cpp:184–231` checks a nonzero line limit when a font is available. It tests the proposed replacement with the surrounding text. If the text already exceeds the limit at the insertion point, the branch returns zero.

A shorter paste can take **more** lines. Cutting a word just before a space can join it to the next word, creating a longer word that wraps. The code first bounds the search without the rest of the current paragraph. It then restores that text and tries shorter prefixes. Each trial can require shaping the whole text again. At 64 countdown steps the fallback searches by halving the interval. It can return a fitting prefix shorter than the longest possible one. The ten-code-point nickname limit keeps this particular field below that budget.

## How the editable script asks for a label

The remake creates text with a chosen font, measures it and translates the drawing origin. A baseline is the horizontal reference used to align letters. The bottom of a lowercase g can extend below it.

Source `View.luau:35–49`

```luau
    local function label(x:number,y:number,s:string,n:number,c:number,maxWidth:number?)
        if not g.font then return end
        local t=Text.new()
        t.sizing='autoWidth'
        t.origin='baseline'
        t:append(s,{font=if n>=28 and g.title then g.title else g.font,size=n,paint=Paint.with({color=c})})
        local lo,hi=t:bounds()
        local limit=math.min(maxWidth or 1160,2*(math.min(x,1280-x)-16))
        if limit<=0 then return end
        local fit=math.min(1,limit/math.max(1,hi.x-lo.x))
        r:save()
        r:transform(Mat2D.values(fit,0,0,fit,x-fit*(lo.x+hi.x)/2,y-n*.34*(1-fit)))
        t:draw(r)
        r:restore()
    end
```

If the bounds run from −2 to 58, their center is 28. To place that center at 400, translate by 372. Using half the width would translate by 370 and leave the center two units short. The formula in the script handles an origin away from the left edge.

### Keep both ends inside the card

Centering alone cannot contain a long name. The script reserves 16 units at each screen edge. It doubles the distance from the center to the closer inset edge. That gives the largest centered width the screen can accept. The caller can set a smaller limit for a card. Without one, the default cap is 1160.

Source `View.luau:133–134`

```luau
    label(58,69,tostring(g.red),41,cream,44)
    label(118,69,tostring(g.blue),41,cream,44)
```

The left score has center 58. It can span 84 units before reaching the screen margin. Its own card permits only 44. For bounds −2 and 58, the scale is 44 divided by 60. Scale both axes to preserve letter shapes. Translate by the scaled center. The adjusted baseline rises by about 3.72 units for size 41. The coefficient 0.34 is a visual adjustment. It cannot guarantee vertical containment across fonts.

Predict the two edges at 36 and 80. Inject a common error by subtracting the original center after scaling. Both edges will shift left.

```sh
python3 - <<'PY'
x, lo, hi = 58, -2, 58
width = min(44, 2 * (min(x, 1280 - x) - 16))
fit = min(1, width / max(1, hi - lo))
def edges(center_scale):
    offset = x - center_scale * (lo + hi) / 2
    return [round(offset + fit * p, 2) for p in (lo, hi)]
print(edges(fit), edges(1))
assert edges(fit) == [36, 80]
assert edges(1) == [28.53, 72.53]
PY
```

The failing pair has the correct width but the wrong center. The example checks the layout bounds. A font with large ink overhangs, a shadow or a thick stroke can exceed those bounds. Inspect the painted result separately.

The early return matters. The scripting bridge checks for a font before handing a string, paint and spacing to the runtime.

Source `../rive-runtime/src/lua/renderer/lua_text.cpp:200–212`

```cpp
  if (font == nullptr)
  {
    luaL_error(L, "Text:append needs a font.");
  }
  text.append(
      std::string(chars, length),
      std::move(paint),
      std::move(font),
      size,
      lineHeight,
      letterSpacing,
      foreground,
      marks);
```

A bounds query can perform substantial work. The object recomputes a dirty layout and clears its flag. A subsequent query can reuse that result. Constructing a fresh object each frame loses that opportunity across frames.

Source `../rive-runtime/src/text/raw_text.cpp:511–519`

```cpp
AABB RawText::bounds()
{
  if (m_dirty)
  {
    update();
    m_dirty = false;
  }
  return m_bounds;
}
```

```mermaid
flowchart TD
    A[Nickname edit] --> B[Clamp insertion by code points]
    C[Script label] --> D[Append string and style]
    D --> E[Read bounds]
    E --> F{Layout dirty?}
    F -->|Yes| G[Shape and break lines]
    F -->|No| H[Return saved bounds]
    G --> H
    H --> I[Fit width, translate and draw]
    B --> K{Line limit and font available?}
    K -->|Yes| L[Check replacement and reduce if needed]
    K -->|No| J[Apply allowed replacement]
    L --> J
```

## How a font chooses shapes

A **run** groups text with common shaping settings. Shaping converts its code points into glyph identifiers, positions and links back to the source. HarfBuzz performs that conversion in the implementation below. A glyph identifier only makes sense with the font that supplied it.

The wrapper supplies UTF-32 code points. It selects direction from the parity of the resolved direction level. An odd level requests right-to-left shaping. Script identifies a writing system. Language can select regional forms within that system.

Source `../rive-runtime/src/text/font_hb.cpp:1697–1706`

```cpp
  hb_buffer_t* buf = shapingBuffer.take();
  hb_buffer_add_utf32(buf, text, tr.unicharCount, 0, tr.unicharCount);

  hb_buffer_set_direction(
      buf,
      tr.level & 1 ? HB_DIRECTION_RTL : HB_DIRECTION_LTR);
  hb_buffer_set_script(buf, (hb_script_t)tr.script);
  // The run's language, else the system's, else the process locale. It's
  // what makes a font's locl forms apply.
  std::string language = rive::TextLanguages::shapingLanguage(tr.language);
```

Font features can affect the result. A font with an enabled ligature feature can substitute one connected shape for f and i. A combining mark can produce an extra glyph anchored over a base letter. A missing shape can require a different font.

Source `../rive-runtime/src/text/font_hb.cpp:1715–1725`

```cpp
  hb_shape(
      hbfont->m_font,
      buf,
      hbfont->m_features.data(),
      (unsigned int)hbfont->m_features.size());

  unsigned int glyph_count;
  hb_glyph_info_t* glyph_info = hb_buffer_get_glyph_infos(buf, &glyph_count);
  hb_glyph_position_t* glyph_pos = hb_buffer_get_glyph_positions(
      buf,
      &glyph_count);
```

The output includes a **cluster** index that links a glyph to the input involved in shaping it. Multiple glyphs can share one index. Rive adds the run's text offset to recover a location in the larger input. The code reads the shaped result in reverse index order for odd levels. Preserve this convention when debugging line order.

Source `../rive-runtime/src/text/font_hb.cpp:1737–1748`

```cpp
  const float scale = tr.size / kStdScale;
  for (unsigned int i = 0; i < glyph_count; i++)
  {
    unsigned int index = tr.level & 1 ? glyph_count - 1 - i : i;
    gr.glyphs[i] = (uint16_t)glyph_info[index].codepoint;
    gr.textIndices[i] = textOffset + glyph_info[index].cluster;
    gr.advances[i] = gr.xpos[i] = glyph_pos[index].x_advance * scale +
                                  tr.letterSpacing;
    gr.offsets[i] = rive::Vec2D(
        glyph_pos[index].x_offset * scale,
        -glyph_pos[index].y_offset * scale);
  }
```

An **advance** tells the next glyph where to start. An **offset** moves the current glyph away from its starting point. For example, place a base at 100 with advance 20. A following mark with horizontal offset −8 and advance zero appears at 112. The next base still starts at 120. The sign change on the vertical offset converts the coordinate convention.

## Missing characters and changing fonts

A fallback font supplies shapes that the preferred font lacks. Replacing only an accent glyph can separate it from the context that positions it. The fallback code examines a whole cluster. It also checks how deeply it has searched and whether the candidate is already in the chain.

Source `../rive-runtime/src/text/font_hb.cpp:1949–1966`

```cpp
  auto pick = [&](size_t start, size_t* end) {
    bool missing;
    *end = cluster_end(gr, start, &missing);
    rive::rcp<rive::Font> picked;
    if (missing && fallbackIndex < rive::Font::kMaxFallbacks)
    {
      picked = pick_fallback(
          font,
          text,
          gr,
          start,
          runTextEnd,
          fallbackIndex,
          originalTextRun);
      if (picked && chain->contains(picked.get()))
      {
        picked = nullptr;
      }
```

The local limit is explicit.

Source `../rive-runtime/include/rive/text_engine.hpp:551–551`

```cpp
  static constexpr uint32_t kMaxFallbacks = 32;
```

A font arriving after initial layout can change widths without changing the name. The input keeps a generation number to detect that case. A generation is a counter identifying a version of a shared resource.

Source `../rive-runtime/src/text/text_input.cpp:1145–1147`

```cpp
  uint32_t fallbacks = Font::fallbackFontsGeneration();
  reshape |= fallbacks != m_fallbackFontsGeneration;
  m_fallbackFontsGeneration = fallbacks;
```

In a port, include this generation in the layout key. Test startup with the preferred font delayed. After the font loads, check the caret, selection, clipping and center position as well as the visible letters.

## From shapes to lines

`RawText` shapes the runs first. Logical alignment means that “start” moves with the paragraph direction. Automatic width passes a sentinel value of −1 into line breaking. A constrained box supplies its measured maximum instead.

Source `../rive-runtime/src/text/raw_text.cpp:316–329`

```cpp
  m_shape = runs[0].font->shapeText(m_styled.unichars(), runs, m_directionFlag);
  TextAlign align = m_align;
  if (m_logicalAlign != LogicalAlign::none && !m_shape.empty())
  {
    bool rtl = m_shape[0].baseDirection() == TextDirection::rtl;
    align = (m_logicalAlign == LogicalAlign::start) != rtl ? TextAlign::left
                                                           : TextAlign::right;
  }
  m_lines = Text::BreakLines(
      m_shape,
      m_sizing == TextSizing::autoWidth ? -1.0f : m_maxWidth,
      align,
      m_wrap,
      m_wordBreak);
```

A width test must consider positioned advances. Suppose a word occupies 53 units, the next space 5, and the following word 48. The total is 106. A width of 100 requires a break if ordinary wrapping at that space is allowed. A fixed number of letters cannot predict this result. See `src/text/raw_text.cpp` lines 367–371 for the measurement from line endpoints.

Empty text needs explicit cleanup. Without this branch, clearing the nickname could leave a previous width or stale line data.

Source `../rive-runtime/src/text/raw_text.cpp:306–313`

```cpp
  if (m_styled.empty())
  {
    // Readers of the layout must not see the previous text's lines.
    m_shape = SimpleArray<Paragraph>();
    m_lines = SimpleArray<SimpleArray<GlyphLine>>();
    m_bounds = AABB(0.0f, 0.0f, 0.0f, 0.0f);
    return;
  }
```

## Which geometry survives between frames

A placement matrix scales the normalized font outline and translates it to the line position plus the shaped offset.

Source `../rive-runtime/src/text/raw_text.cpp:545–546`

```cpp
    Mat2D
        transform(run->size, 0.0f, 0.0f, run->size, x + offset.x, y + offset.y);
```

The ordinary glyph path joins other outlines under a common style. Color glyphs receive their own commands so they can retain multiple colors.

Source `../rive-runtime/src/text/raw_text.cpp:576–588`

```cpp
    x += advance;

    if (font->isColorGlyph(glyphId))
    {
      RawTextDrawCommand cmd;
      cmd.type = RawTextDrawCommand::kColorGlyph;
      cmd.colorGlyph = {run->font, glyphId, transform, style->foregroundColor};
      commands.push_back(std::move(cmd));
    }
    else
    {
      RawPath path = font->getPath(glyphId);
      style->path.addPathClockwise(path, &transform);
```

The HarfBuzz font implementation caches paths by glyph identifier on the font object. On a miss it draws the outline. When the cache fills, the next insertion can clear all entries. Code that holds references across insertions must account for that lifetime.

Source `../rive-runtime/src/text/font_hb.cpp:1446–1463`

```cpp
const rive::RawPath& HBFont::glyphPath(rive::GlyphID glyph) const
{
  auto cached = m_glyphPathCache.find(glyph);
  if (cached != m_glyphPathCache.end())
  {
    return cached->second;
  }
  rive::RawPath rpath = drawGlyphPath(glyph);
#ifdef TESTING
  sm_glyphPathsDrawn++;
#endif
  if (m_glyphPathCache.size() >= kMaxCachedGlyphPaths)
  {
    m_glyphPathCache.clear();
  }
  // The entry stays put until the cache starts over, which only a later
  // insert does.
  return m_glyphPathCache.emplace(glyph, std::move(rpath)).first->second;
```

Source `../rive-runtime/include/rive/text/font_hb.hpp:266–266`

```cpp
  static constexpr size_t kMaxCachedGlyphPaths = 512;
```

At the lowest level, HarfBuzz calls drawing functions that populate a raw path. That path can enter the same curve machinery as a field marking.

Source `../rive-runtime/src/text/font_hb.cpp:1486–1489`

```cpp
  rive::RawPath rpath;
  hb_font_draw_glyph(m_font, glyph, m_drawFuncs, &rpath);
  return rpath;
}
```

```mermaid
flowchart LR
    A[Positioned glyph] --> B{Color glyph?}
    B -->|Yes| C[Resolve and draw layers]
    B -->|No| D{Font path cached?}
    D -->|Yes| E[Place outline]
    D -->|No| F[Build outline and cache]
    F --> E
    E --> G[Combine paths by style]
    G --> H[Renderer drawPath]
    C --> I[Composite in order]
    H --> I
```

The raw text renderer draws highlights and underlines before glyphs. It places strike marks later, in line 667. The color branch at lines 656–665 delegates to `drawColorGlyph`. The ordinary branch uses the familiar path operation.

Source `../rive-runtime/src/text/raw_text.cpp:644–655`

```cpp
  drawMarks(renderer, markGroups, kHighlight, nullptr);
  drawMarks(renderer, markGroups, kUnderline, paint);
  for (auto& cmd : commands)
  {
    if (cmd.type == RawTextDrawCommand::kStylePath)
    {
      auto renderPaint = paint ? paint : cmd.style->paint.get();
      if (renderPaint != nullptr)
      {
        renderer->drawPath(cmd.style->path.renderPath(m_factory), renderPaint);
      }
    }
```

## Design the scoreboard cache in a wgpu port

Separate three records. Keep the original string and selection in the input model. Store positioned runs and line metrics in a layout record. Keep reusable outline or texture data with the font. Moving the whole scoreboard should change its placement matrix. Changing a score can invalidate one label. Changing font weight can invalidate both shaping and outlines.

Use the [batching measurements](13-performance.md) to compare two approaches. A small fixed set of timer digits can fit into a texture atlas. Store the baseline offset and advance with each tile. Reserve space around each tile for filtered sampling. For a title that grows dramatically during a celebration, compare the atlas against tessellated outlines at maximum zoom. Record the upload bytes and edge quality.

Test a repeat score, a score that grows by one digit, a combined accent, a right-to-left name containing digits and an empty selection replacement. Log code points, glyph identifiers, cluster starts, advances and final bounds. If those values agree and the pixels differ, inspect the paint and clip stage. If the advances already differ, investigate font selection and features first.

**Next step.** Trace [clipping and compositing](15-compositing.md) to see how the renderer limits a highlight and blends a translucent foreground.
