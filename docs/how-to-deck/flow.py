"""One slide: every step from opening Claude to a finished document.

Same house style as the 16-slide guide (vianova-ds/references/house-decks.md):
Poppins SemiBold headlines, Inter for everything else, light Pagers tokens,
heights measured with the real fonts rather than guessed.
"""
import sys, os
sys.path.insert(0, os.path.expanduser(
    "~/Developer/AI Repositories/Random/slide-visuals/slides-ds"))
import ds
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

WASH, PAGE = "F4F8FA", "FFFFFF"
INK, MUTED, CAP = "0F1A40", "52525B", "71717A"
ACCENT, TINT, BORDER, NAVY = "0F766E", "F0FDFA", "E4E4E7", "0F1A40"
BRAND = ["FC0061", "BA00C7", "6000F3", "004BD9", "00DC96"]
PS, IN = "Poppins SemiBold", "Inter"

W, H, M = 720.0, 405.0, 44.0
CW = W - 2 * M

prs = Presentation()
prs.slide_width, prs.slide_height = Pt(W), Pt(H)
s = prs.slides.add_slide(prs.slide_layouts[6])
ds.rect(s, 0, 0, W, H, fill=WASH)
seg = W / 5.0
for i, c in enumerate(BRAND):
    ds.rect(s, i * seg, 0, seg + 0.4, 3.5, fill=c)

# ---- eyebrow + title
tb = ds.textbox(s, M, 30.9, CW, 12)
ds.write(tb.text_frame, [{"runs": [dict(t="EVERY STEP, START TO FINISH", size=7.5,
                                        bold=True, color=ACCENT, font=IN, spc=90)],
                          "line_spacing": 1.0}])
tb = ds.textbox(s, M, 51, CW, 32)
ds.write(tb.text_frame, [{"runs": [dict(t="From Claude to a finished document", size=22,
                                        color=INK, font=PS)], "line_spacing": 1.08}])
tb = ds.textbox(s, M, 86, 520, 14)
ds.write(tb.text_frame, [{"runs": [dict(
    t="Ten steps. The first three you do once; the rest you do for every document.",
    size=9, color=MUTED, font=IN)], "line_spacing": 1.4}])

# ---- three columns of numbered steps
COLS = [
    ("Set up", "once", [
        "Nothing to install. Ask Miguel to share the Vianova Brandbook design "
        "system with you — it is private.",
        "In a new chat on claude.ai: +  \u2192  Design system  \u2192  Vianova "
        "Brandbook. It is now on for that chat.",
        "To have it on every time: +  \u2192  Design system  \u2192  Manage design "
        "systems, and set it as your default.",
    ]),
    ("Build", "on a canvas", [
        "Start a new design canvas.",
        "Name the template: Doc-Minimal, Doc-Pager or Doc-Premium.",
        "Hand over your text, your numbers with their sources, and your images.",
        "Say the one thing the reader should do at the end.",
    ]),
    ("Check", "and ship", [
        "Ask for changes in plain language until it reads right.",
        "Check it: one grid · every number sourced · graphics literal · one action · "
        "nothing within 14pt of an edge.",
        "Print to PDF: A4 · 100% · no margins · backgrounds on.",
    ]),
]
gap = 16.0
cw = (CW - 2 * gap) / 3.0
top = 112.0
tw = cw - 48                       # card padding 14 + 20 for the numbered disc + 14

# Measure first, draw after: a card drawn later would cover its own text, and
# re-ordering the shape tree by hand puts it behind the slide background instead.
heights = []
for _, _, steps in COLS:
    y = 38.0
    for st in steps:
        y += max(ds.text_height(st, tw, 8, 400, 1.42, family="Inter"), 13) + 9
    heights.append(y + 6)
ch = max(heights)

for ci in range(3):
    ds.rect(s, M + ci * (cw + gap), top, cw, ch, fill=PAGE, radius=5,
            line=BORDER, line_w=0.6)

n = 0
for ci, (name, kick, steps) in enumerate(COLS):
    x = M + ci * (cw + gap)
    tb = ds.textbox(s, x + 14, top + 12, cw - 28, 26)
    ds.write(tb.text_frame, [
        {"runs": [dict(t=name, size=12, color=INK, font=PS),
                  dict(t="  " + kick, size=8, color=CAP, font=IN)],
         "line_spacing": 1.1}])
    y = top + 38
    for st in steps:
        n += 1
        ds.ellipse(s, x + 14, y + 0.6, 13, ACCENT)
        tb = ds.textbox(s, x + 14, y + 3.4, 13, 10)
        ds.write(tb.text_frame, [{"runs": [dict(t=str(n), size=7, bold=True,
                                                color="FFFFFF", font=IN)],
                                  "line_spacing": 1.0, "align": PP_ALIGN.CENTER}])
        th = ds.text_height(st, tw, 8, 400, 1.42, family="Inter")
        tb = ds.textbox(s, x + 34, y, tw, th + 4)
        ds.write(tb.text_frame, [{"runs": [dict(t=st, size=8, color=MUTED, font=IN)],
                                  "line_spacing": 1.42}])
        y += max(th, 13) + 9

# ---- the output band
by = top + ch + 14
ds.rect(s, M, by, CW, 44, fill=NAVY, radius=6)
tri = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Pt(M + 20), Pt(by + 17), Pt(10), Pt(10))
tri.rotation = 90
tri.shadow.inherit = False
ds.solid(tri, BRAND[4]); ds.no_stroke(tri)
tb = ds.textbox(s, M + 44, by + 11, 250, 24)
ds.write(tb.text_frame, [{"runs": [dict(t="Your document", size=13, color="FAFAFA",
                                        font=PS)], "line_spacing": 1.1}])
tb = ds.textbox(s, M + 190, by + 13, CW - 206, 24)
ds.write(tb.text_frame, [{"runs": [dict(
    t="A4, 595.276 × 841.89pt, on the Vianova grid, in Poppins, with the real components.",
    size=8.5, color="C7D0E4", font=IN)], "line_spacing": 1.4}])

tb = ds.textbox(s, M, 379.9, CW, 12)
ds.write(tb.text_frame, [{"runs": [dict(
    t="Vianova Brandbook  ·  the full guide gives each of these a slide of its own",
    size=7, color=CAP, font=IN)], "line_spacing": 1.0}])

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "Vianova-document-in-ten-steps.pptx")
prs.save(OUT)
print("1 slide ->", OUT, "| band bottom:", round(by + 44, 1), "of 405")
