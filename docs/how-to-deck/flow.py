"""One slide: you have the design system — now make a document.

Written for a Vianova team member who already has access. Six steps down the
left, the literal thing to type on the right.

House style from vianova-ds/references/house-decks.md: Poppins SemiBold
headlines, Inter for everything else, light Pagers tokens, every height
measured with the real fonts rather than guessed.

Template names are the design system's own — VN-Minimal, VN-Pager,
VN-Premium — not the Figma page names (Doc-*). The reader is talking to
Claude with the design system attached, so they must use the names Claude
reads in project/README.md.
"""
import sys, os
sys.path.insert(0, os.path.expanduser(
    "~/Developer/AI Repositories/Random/slide-visuals/slides-ds"))
import ds
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN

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

# ---- eyebrow, title, lead
tb = ds.textbox(s, M, 28.9, CW, 12)
ds.write(tb.text_frame, [{"runs": [dict(t="YOU HAVE THE DESIGN SYSTEM", size=7.5,
                                        bold=True, color=ACCENT, font=IN, spc=90)],
                          "line_spacing": 1.0}])
tb = ds.textbox(s, M, 48, CW, 30)
ds.write(tb.text_frame, [{"runs": [dict(t="Six steps to a finished document", size=21,
                                        color=INK, font=PS)], "line_spacing": 1.08}])
tb = ds.textbox(s, M, 81, 420, 14)
ds.write(tb.text_frame, [{"runs": [dict(
    t="Claude does the layout. You bring the words, the numbers and the pictures.",
    size=8.5, color=MUTED, font=IN)], "line_spacing": 1.35}])

# ---- six steps, left
LW = 384.0                      # left column
RX = M + LW + 20                # right card x
RW = CW - LW - 20

STEPS = [
    ("Start a new chat on claude.ai.", ""),
    ("Switch the design system on.",
     "Click +, then Design system, then Vianova Brandbook. Once per chat — or set "
     "it as your default under Manage design systems and never think about it again."),
    ("Ask for a design canvas, and name the template.",
     "VN-Minimal for a long paper. VN-Pager for one to three pages. VN-Premium when "
     "a photo carries it."),
    ("Hand over your content.",
     "Your text. Every number with where it came from. Your images. And the one "
     "thing the reader should do at the end."),
    ("Say what is wrong, in plain words.",
     "“The second page should be one column.” Keep going until it reads right."),
    ("Print to PDF.",
     "A4 · 100% · no margins · backgrounds on."),
]

top = 106.0
tx = M + 22                     # text x, clear of the numbered disc
tw = LW - 22

# Measure first, draw after: a shape drawn later sits on top of the text.
y = top
rows = []
for lead, rest in STEPS:
    joined = lead + (" " + rest if rest else "")
    th = ds.text_height(joined, tw, 8.3, 700, 1.4, family="Inter")
    rows.append((lead, rest, y, th))
    y += max(th, 14) + 7.5

n = 0
for lead, rest, ry, th in rows:
    n += 1
    ds.ellipse(s, M, ry + 1.2, 14, ACCENT)
    tb = ds.textbox(s, M, ry + 4.1, 14, 10)
    ds.write(tb.text_frame, [{"runs": [dict(t=str(n), size=7.5, bold=True,
                                            color="FFFFFF", font=IN)],
                              "line_spacing": 1.0, "align": PP_ALIGN.CENTER}])
    runs = [dict(t=lead, size=8.3, bold=True, color=INK, font=IN)]
    if rest:
        runs.append(dict(t="  " + rest, size=8.3, color=MUTED, font=IN))
    tb = ds.textbox(s, tx, ry, tw, th + 4)
    ds.write(tb.text_frame, [{"runs": runs, "line_spacing": 1.4}])

left_bottom = rows[-1][2] + max(rows[-1][3], 14)

# ---- the prompt card, right
PROMPT = [
    ("Make me a ", "VN-Pager", " in a design canvas, using the Vianova Brandbook "
     "design system."),
    None,
    ("Text: ", "", "[paste yours]"),
    ("Numbers, with sources: ", "", "[paste yours]"),
    ("Images: ", "", "attached"),
    None,
    ("At the end the reader should ", "", "[book a demo]."),
]

# Measure the prompt before drawing the card it sits in.
pw_m = RW - 26
ph = 32.0
for row in PROMPT:
    if row is None:
        ph += 7
        continue
    joined = row[0] + row[1] + row[2]
    ph += ds.text_height(joined, pw_m, 7.6, 700, 1.45, family="Inter") + 3
ph += 11

ds.rect(s, RX, top, RW, ph, fill=PAGE, radius=5, line=BORDER, line_w=0.6)
ds.rect(s, RX, top, RW, 22, fill=TINT, radius=5)
ds.rect(s, RX, top + 14, RW, 8, fill=TINT)
tb = ds.textbox(s, RX + 13, top + 5.5, RW - 26, 12)
ds.write(tb.text_frame, [{"runs": [dict(t="STEP 3 — SAY THIS", size=6.8, bold=True,
                                        color=ACCENT, font=IN, spc=80)],
                          "line_spacing": 1.0}])

py = top + 32
pw = RW - 26
for row in PROMPT:
    if row is None:
        py += 7
        continue
    a, b, c = row
    runs = [dict(t=a, size=7.6, color=INK, font=IN)]
    if b:
        runs.append(dict(t=b, size=7.6, bold=True, color=ACCENT, font=IN))
    runs.append(dict(t=c, size=7.6, color=MUTED if c.startswith("[") else INK, font=IN))
    joined = a + b + c
    th = ds.text_height(joined, pw, 7.6, 700, 1.45, family="Inter")
    tb = ds.textbox(s, RX + 13, py, pw, th + 4)
    ds.write(tb.text_frame, [{"runs": runs, "line_spacing": 1.45}])
    py += th + 3

# ---- the one rule that costs a rebuild
BAND_LEAD = "One template, all the way through.  "
BAND_REST = ("VN-Pager and VN-Premium share a page; VN-Minimal does not. "
             "Mixing two is the one mistake that cannot be patched later.")
by = max(left_bottom, top + ph) + 16
bw = CW - 32
# Poppins runs 15% taller than Inter, so measure the mixed line as Poppins.
bh = ds.text_height(BAND_LEAD + BAND_REST, bw, 8.6, 600, 1.3,
                    family="Poppins")
ds.rect(s, M, by, CW, bh + 19, fill=NAVY, radius=5)
tb = ds.textbox(s, M + 16, by + 9, bw, bh + 4)
ds.write(tb.text_frame, [
    {"runs": [dict(t=BAND_LEAD, size=8.6, color="FAFAFA", font=PS),
              dict(t=BAND_REST, size=8.2, color="C7D0E4", font=IN)],
     "line_spacing": 1.3}])

tb = ds.textbox(s, M, 379.9, CW, 12)
ds.write(tb.text_frame, [{"runs": [dict(
    t="Vianova Brandbook  ·  no access yet? ask Miguel to share the design system "
      "— there is nothing to install",
    size=7, color=CAP, font=IN)], "line_spacing": 1.0}])

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "Vianova-document-in-six-steps.pptx")
prs.save(OUT)
print("1 slide ->", OUT,
      "| steps end", round(left_bottom, 1),
      "| band bottom", round(by + bh + 19, 1), "of 405 (footer ink 379.9)")
