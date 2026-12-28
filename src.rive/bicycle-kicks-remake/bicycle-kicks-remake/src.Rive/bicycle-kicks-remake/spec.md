# Study scope and verification record

The game project is at `/Volumes/MacSSD/GitSources/src.Rive/bicycle-kicks-remake`. It uses Rive command line tools 1.16.0, Luau, AnimaScript and WebGPU Shading Language. The second project is a host for a supplied export. The clip credits Guido Rosso in its filename. No license for redistribution of the game or artwork was supplied. Keep these study materials local.

| Source | Revision or version | Role |
|---|---|---|
| ../rive-runtime | c05023f6572ebc91c827ecb0738a9b6604185644 | C++ runtime, Rive, MIT license |
| ../rive-wasm | 9703d57c3c1dc1d7c954a947f52c1164b5239937 | Browser host and WebAssembly bridge, Rive, MIT license |
| ../wgpu | a3105e5bf9fd20321dfb2b38ba6f696d8e69d40f | Rust graphics source for reference |
| design/shader-check | wgpu 30.0.2, see Cargo.lock | Independent Rust renderer for the match layer |

## Outcomes

1. Trace an input through the scene and native and browser renderers.
2. Explain how vector paths and skinned surfaces share one composited frame.
3. Identify the source of each claim about the supplied export.
4. Reproduce a football frame in Rust and design a fair comparison.
5. Explain the limits of the export, the remake and this run.

## Structure

```text
bicycle-kicks-remake/
  exploration.md
  spec.md
  markdown/README.md
  markdown/00-overview.md ... 27-review.md
  media/
  html/index.html
  build_book.py
```

Use Python 3. Run `python3 build_book.py` here. It calls the shared builder at `~/Dev/explorations/build.py`. The wrapper adds local diagrams and image support. It leaves the shared source unchanged. Resume by repeating the measurements in chapter 26 on a graphics-enabled machine.

## Quality requirements copied from the documentation directive

## Documentation Quality Standards (Iron Rules)

These standards are non-negotiable. Every document must meet all ten.

### 1. Detailed Sections with Code Snippets

Every concept must be grounded in actual source code. Include real function signatures, class structures, and key logic snippets. No vague hand-waving.

```python
# graphify/cluster.py:59
def cluster(G: nx.Graph) -> dict[int, list[str]]:
    """Run Leiden community detection. Returns {community_id: [node_ids]}."""
```

The snippet must be accurate — the function signature, the return type, and the docstring must match the source. If they don't, the grandfather review will catch it.

### 2. Teach Key Facts, Principles, and Ideas Quickly

Each section should deliver insight density. A reader should learn the core concept within the first paragraph, then get progressively deeper detail. The first sentence of each section should be its thesis.

**Good:** "Graphify detects communities using Leiden algorithm with Louvain fallback. Communities larger than 25% of the graph are split recursively."

**Bad:** "In this section, we will discuss the community detection features of Graphify and how they work."

### 3. Clear Articulation

Non-overly-complex sentences. Clearly articulated ideas and processes. Every section should flow logically from one idea to the next. Use mermaid diagrams to show process flows. Use tables for structured comparisons.

Each sentence should carry one idea. If a sentence has three commas and two semicolons, split it.

### 4. Mermaid Diagrams

Use mermaid flowcharts, sequence diagrams, and class diagrams to illustrate architecture, data flow, and lifecycle. **Minimum 2 diagrams per document.** Diagrams should stand alone as learning aids — a reader who only looks at the diagrams should still understand the system structure.

```mermaid
flowchart TD
    A[detect] --> B[extract]
    B --> C[build_graph]
    C --> D[cluster]
    D --> E[analyze]
    E --> F[report]
    F --> G[export]
```

Diagrams must pass the grandfather review: every box, arrow, and label must match the actual implementation.

### 5. Good Visual Assets

Tables for comparisons, ASCII art for quick structure overviews, mermaid for complex flows. Every visual should add information that prose cannot convey as efficiently.

| Asset Type | Use When |
|-----------|----------|
| Mermaid flowchart | Showing pipeline stages or state machines |
| Mermaid sequence | Showing request/response or multi-party interactions |
| Table | Comparing options, listing modules, showing schemas |
| ASCII art | Quick directory trees, simple layered architectures |
| Code blocks | Function signatures, configuration examples, output samples |

### 6. Generated HTML

All markdown must build to HTML with the shared `build.py`. Well-aligned headers, text, and menu structure. Modeled after the [markdown.engineering/learn-claude-code](https://www.markdown.engineering/learn-claude-code) style:

- **Organized units:** Each page covers one coherent topic
- **Insightful headers:** Headers that tell you what you'll learn, not just "Overview"
- **Clear navigation:** Prev/next links, breadcrumbs, index page
- **Well-aligned sections:** Consistent heading hierarchy (H1 = page title, H2 = sections, H3 = subsections)
- **Menu structure:** Index page groups documents by category (Foundation, Deep Dives, Cross-Cutting)

### 7. Cross-References

Every document should link to related documents. No orphan pages. If a concept is explained in detail in another document, link to it. Use relative markdown links that auto-convert to HTML links during build.

### 8. Source Path References

Include actual file paths from the source codebase so readers can verify claims. Every section that describes implementation details should reference the source file and line number where the implementation lives.

```
Source: `graphify/extract.py:66` — LanguageConfig dataclass
```

### 9. Aha Moments

Every document must surface the **"Aha!" moments** — the clever design decisions, non-obvious tradeoffs, and "wait, that's smart" insights that make the code worth reading. These are what transform documentation from a reference manual into genuine understanding.

An Aha moment answers: *Why did the author build it this way instead of the obvious way?*

**Good examples:**
- "Member calls are intentionally NOT resolved cross-file. `obj.log()` is excluded because common method names appear everywhere — only bare function names are resolved."
- "The AST walk doesn't try to resolve external imports during parsing. Unresolved callees go into a `raw_calls` list and are resolved all at once in pass 2, keeping the walker language-agnostic."
- "Normalized IDs let AST and LLM extractions merge: the AST produces `auth_digest_auth` while the LLM might produce `Auth-Digest-Auth`. Without normalization, every LLM edge would be dropped as dangling."

**Bad examples:**
- "The function processes the input and returns the output." (not an insight)
- "This is how the code works." (describes mechanics, not motivation)

Aha moments should appear as short callout paragraphs, typically prefixed with **"Aha:"** or **"Key insight:"**. Each document should have at least one.

### 10. Navigation: Index + Prev/Next Buttons

Every generated HTML page must have a consistent navigation bar with these elements:

- **Brand** (left): `~/{project}/docs`
- **Breadcrumbs** (right): last 3 pages before current, muted
- **Index button** (right): pill-styled button linking back to `index.html`
- **← prev button** (right): pill-styled button linking to the previous page (hidden on first page)
- **next → button** (right): accent-colored pill button linking to the next page (hidden on last page)
- **Theme button** (right): pill-styled toggle for dark/light

All buttons use the `.nav-btn` class. The next button uses `.nav-btn-next` with an accent border to draw attention. The build script (`build.py`) handles this automatically via the `HTML_TEMPLATE`.


## Second review

The [source companion](media/atlas/index.html) provides four ways to check a claim. Compare the module to the full host contract, inspect the export and its generated property declarations, look up an implementation by symbol, or follow an entire source file. The inventory indexes 2,754 files in the selected source roots. The rough symbol index includes duplicates, compile-time variants and private helpers. The searchable code is supporting evidence. It does not replace an explanation.

The compiler tree expected by the upstream lane export check is absent. The local check independently compares six generated outputs with existing files. It parses the supplied module without running it and verifies all 149 function signatures against the runtime operation table. A browser launch for visual testing failed. The reference's search and source navigation were exercised through Node using a substitute document interface. No hardware presentation or accessibility result follows from that test.

The record scanner checks that each stored property belongs to its declaring type or an ancestor. It maps all 633 stored fields. Of 700 generated property keys, 624 have a directly matching member initializer in the selected header text. The remaining 76 have notes on their accessors, packed fields, callbacks or decoders. Some keys are views of other stored values. Never assume an omitted field is necessarily zero. The reading edition distinguishes initializer text from a measured value.

## Evidence and review status

Reviewed on 2026-12-27. The [source review](markdown/27-review.md) records the specific behavior, evidence and untested limits by chapter. The [guide](markdown/README.md) opens the beginner and advanced routes. The [pencil lesson](markdown/00a-one-pass.md) includes the measured midpoint of a complete pass. The [notation lesson](markdown/00b-reading-code.md) explains common code symbols, units and coordinates.

The current edition contains the guide and 59 chapters. Its offline reading copy needs html, vendor and media together. Source experiments need the game folder and the dependencies described in each chapter. The builder uses the shared template in memory and preserves code inside paragraphs and tables. It verifies that each fenced block survives rendering. Chrome loaded the local index, guide and chapters, rendered 121 diagrams and passed [183 viewport checks](media/book-layout.json) at 360, 768 and 1280 pixels wide. The checks look for script and resource failures, missing diagrams, broken images and document overflow. They do not measure whether a beginner understood each example.

## Native runtime verification

[Start the native lesson](markdown/40-native-lab.md). Compare the [minimal build](media/native-minimal.xml) and [text and layout build](media/native-results.xml). The same 176 case names occur in each. Only two outcomes changed. Both are bounds cases in bounds_test.cpp. After enabling text and layout, all 176 passed with 1,119,364 successful assertions. The reader can reproduce the enabled results with native_cases.py. The minimal XML is the retained initial run. The [full import output](media/full-import.log) records four original artboards and two identical Strike measurements.

The three native drivers require Apple Clang, Python 3 and the sibling checkout at the revision above. The dependency script checks three SHA-256 digests before extracting archives under build. HarfBuzz 15.2.0 came from pkg-config. The paired measurement needs Pillow and NumPy. The browser test uses Puppeteer on the Node module path and the installed Chrome application. Set NODE_PATH to the directory containing puppeteer if it is installed alongside Mermaid CLI.

Run the checks below from the game folder after extracting the inventory and printable shader text as shown in chapter 03. Keep the source directories at the revisions above. The declarations check needs Universal Ctags with JSON output. The label check needs HarfBuzz. Use Python 3 with assertions enabled.

```sh
mkdir -p build
python3 design/build_atlas.py
python3 design/inventory.py 81*.riv --map > build/inventory.txt
node design/test_atlas.cjs
node design/check_bridge.mjs
clang++ -std=c++17 -I../rive-runtime/include design/check_sidecar.cpp -o build/check_sidecar
build/check_sidecar
rive design/review-match --test
python3 design/review_surface.py
python3 design/audit.py
python3 design/runtime_map.py
bash design/native_deps.sh
python3 design/native_lab.py
python3 design/native_import.py
python3 design/native_cases.py
python3 design/verify_hud.py
python3 src.Rive/bicycle-kicks-remake/build_book.py
python3 design/check_study.py
node design/check_book.cjs
cargo build --locked --manifest-path design/shader-check/Cargo.toml
bash design/metal_pair.sh
cargo test --offline --manifest-path design/shader-check/Cargo.toml --test presentation
```

| Check | Result and boundary |
|---|---|
| Source text | 843 contiguous matches in 845 selected code blocks after removing whitespace. Thirty-one have multiple matches. The other two are the original Node module inspector and the proposed presentation shader. Both ran under separate checks. The index does not establish call order or prove the prose. |
| File and model data | Recreated all 307 object records. Checked asset totals and method flags, every printed inventory record, the four mesh pairs and the six projected ball centers. |
| Game | Rive verification and inspection succeeded. The ordinary game suite passed 20 cases. The pass lesson passed with those 20. The host passed both tests with a file size warning at verification. |
| Native experiment | The new software run of 120 synchronized frames produced the same decoded cut image as the saved scene. See [the recorded input hashes](media/review-measurement.txt). It does not establish hardware speed parity. |
| Coverage | The [file map](media/runtime-files.tsv) includes 2,033 runtime files. Excerpts resolve first to 115 of them. The [function map](media/runtime-functions.tsv) includes private, protected, public and unclassified entries. These are source navigation aids. They do not imply that each implementation has a lesson. |
| Devices | Apple M5 Metal rendered the original offline game and remake. The [paired trial](markdown/26-measure.md) used identical uniform bytes. 24,478 pixels exceeded two levels of difference. The first two timers cover different work. The follow-up used matching Metal stage sums. Across 108 pairs, five of nine poses were slower in wgpu and four were inconclusive under the selected ten percent margin. See the [per-run data](media/gpu-pairs.csv) and [stage records](media/gpu-trials.json). No headset, physical controller or speaker listening test was included. |
| Teaching | An independent technical reading of three exercises led to corrections in chapters 36, 37 and 40. No child or first-time human participated. |

The source checkout used for the experiments stays in the game workspace. The command scripts live under design. The [chapter review](markdown/27-review.md) explains how to read the evidence and distinguish an executed case from a source walkthrough.

## DONE · Native wgpu game walkthrough

[Chapters 41 through 46](markdown/41-native-port.md) follow the editable game into the standalone Rust application. The native crate uses wgpu 30.0.2. The [exercise](markdown/46-native-lab.md) records the match at two simulation ticks per synthetic redraw. The [performance diagnosis](markdown/45-native-cost.md) uses the earlier matched Metal stage trial.

| Check | Evidence and scope |
|---|---|
| Source correspondence | design/check_study.py compares all 52 labeled native chapter listings against their stated files and line ranges. The broader audit above omits the two Python listings. |
| Match and data | All 230 rows of the [trace](media/live-cost.csv) reproduced. The exercise verifies a 1–0 result and the overlay capacity. The timings are batch means on this machine. |
| Graphics | Recalculating all 108 GPU pairs from the saved measurements reproduced the CSV byte for byte. Five slower poses and four inconclusive poses leave equivalence unestablished. |
| Application | 21 native tests and 20 Rive tests passed. The earlier [window run](media/native-final-smoke.log) recorded Metal and audio initialization. No controller was attached. |
| Reading copy | The guide, six new chapters and five captures are included in the offline build. The [layout report](media/book-layout.json) covers the entire book. |
