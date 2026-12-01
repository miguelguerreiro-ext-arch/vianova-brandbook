# "Make a Vianova document" — the guide deck

A 16-slide deck that walks a colleague from the Figma Brandbook to a finished
document via a Claude design canvas. Built here, then uploaded to Google Drive,
which converts it to Google Slides.

- `guide.py` — the whole deck. Run it; it writes the `.pptx` beside itself.
- `flow.py` — one slide: six steps for someone who already has the design
  system, each with its own visual. The short answer when nobody will sit
  through sixteen slides.
- `img/` — captures read from the Figma file on 2026-12-01 with the Figma MCP's
  `get_screenshot`. Node ids are in the table below, so they can be refreshed.

The `.pptx` files are build output and are gitignored. Rebuild them from source.

### Two things `flow.py` gets right that are easy to get wrong

**The menu path is read off the live UI, not recalled.** Step 2 names the real
path — **+ → Design system → Vianova Brandbook**, and **Manage design systems**
for the default. Verified in Chrome on 2026-12-01, twice, and the capture is
`img/menu-design-system.png`. Nothing is installed: a shared design system
simply appears under *Yours* in that submenu. If the menu changes, change the
slide.

Step 2's visual is **drawn, not the capture**. The account it was read from has
its UI in Portuguese ("Sistema de design", "Seus", "Gerenciar sistemas de
design"), and the deck is read in English. The drawing matches the capture item
for item: the same three entries under `+`, the same *Yours* group, checkboxes,
and *Manage design systems*. Re-take the capture before changing the drawing —
the capture is the evidence, the drawing is only the translation.

**Templates are named VN-Minimal, VN-Pager, VN-Premium** — the names in
`design-system/project/README.md`, which is what Claude reads. The Figma pages
are named `★ Doc-Minimal` and so on. A reader who says "Doc-Pager" to a canvas
is using a name the design system does not carry. The Figma page names belong
on the Figma slides of `guide.py`; the VN- names belong anywhere the reader is
talking to Claude.

```bash
python3 docs/how-to-deck/guide.py
python3 docs/how-to-deck/flow.py
```

## House rules this deck follows

From `vianova-ds/references/house-decks.md`:

- **Poppins SemiBold headlines, Inter for everything else.** Real SemiBold
  survives a `.pptx` import — the Times-substitution trap applies to Apps Script
  `setFontFamily`, not to this route. Set it as the named family `Poppins SemiBold`
  with `bold=False`.
- **Layout flows from measured title height**, never fixed y-offsets. `ds.py`
  measures with the real TTFs through PIL. Poppins' line height is 1.40 em
  against Inter's 1.2125, so `family=` travels with every measurement.
- **No glyph outside the two fonts in a Poppins run.** Poppins has neither
  U+2192 (arrow) nor U+2605 (★). Both appear here: arrows are drawn as shapes,
  and `stars()` splits each ★ into its own Inter run. An unsplit run falls back
  to Linux Libertine and the whole label exports as a serif, silently.
- Light "Pagers composition" tokens: page `#FFFFFF` on a `#F4F8FA` wash, ink
  `#0F1A40`, accent `#0F766E`, tint `#F0FDFA`.

`guide.py` imports `ds.py` from
`~/Developer/AI Repositories/Random/slide-visuals/slides-ds` rather than copying it.

## Verifying a rebuild

LibreOffice headless on macOS cannot see system fonts and silently falls back to
a serif, so copy Poppins and Inter into
`/Applications/LibreOffice.app/Contents/Resources/fonts/truetype/` first, then:

```bash
/Applications/LibreOffice.app/Contents/MacOS/soffice --headless --convert-to pdf --outdir . guide.pptx
```

Check the PDF's font list holds only `Poppins-Regular`, `Poppins-SemiBold`,
`Inter-Regular`, `Inter-Bold` and `Inter-Italic`. Anything else — `LinuxLibertineG`
above all — means a glyph fell outside the fonts.

## The captures

| File | Figma node | What it is |
|---|---|---|
| `brandbook-cover.png` | `129:141` | The Brandbook cover and its six-page contents |
| `master-minimal.png` | `231:212` | ★ Doc-Minimal, all eight pages |
| `master-pager.png` | `218:462` | ★ Doc-Pager, three pages |
| `master-premium.png` | `535:1374` | ★ Doc-Premium, three pages |
| `page-minimal.png` | `231:213` | Doc-Minimal cover, one page |
| `page-pager.png` | `218:463` | Doc-Pager page 1 |
| `page-premium.png` | `535:1375` | Doc-Premium page 1, the photo hero |
| `canvas-designsystem.png` | — | The published design system open in a browser, captured through Claude in Chrome. Not a Figma node; re-take it from `claude.ai/artifact/3AmZG5LnksFDL72uy5GA6F` |
| `menu-design-system.png` | — | `+ → Sistema de design` open on claude.ai, 2026-12-01. Evidence for `flow.py` step 2. Not a Figma node, and not used in a deck directly — it is in Portuguese, so the slide redraws it in English |

File key `rBgYzyWoDFPc76K0mpuDaP`. `get_screenshot` never upscales past a node's
natural size, so `maxDimension` above it does nothing.
