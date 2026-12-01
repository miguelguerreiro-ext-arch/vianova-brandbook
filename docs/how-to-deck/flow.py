"""One slide: you have the design system — now make a document.

Six steps in a 2x3 grid, each with its own visual. Written for a Vianova team
member who already has access.

House style from vianova-ds/references/house-decks.md: Poppins SemiBold
headlines, Inter for everything else, light Pagers tokens, every height
measured with the real fonts rather than guessed.

Two things here are easy to get wrong and were verified rather than recalled:

* The menu path. + -> Design system -> Vianova Brandbook is real; it was read
  off claude.ai in Chrome on 2026-12-01 and the capture is in
  img/menu-design-system.png. That account's UI is in Portuguese, so step 2's
  visual is drawn in English from the capture rather than being the capture.
  The structure — the three + items, the "Yours" group, the checkboxes,
  "Manage design systems" — matches it item for item.
* The template names. VN-Minimal / VN-Pager / VN-Premium come from
  design-system/project/README.md, which is what Claude reads on a canvas.
  The Figma pages are named Doc-*; those names do not work here.
"""
import sys, os
sys.path.insert(0, os.path.expanduser(
    "~/Developer/AI Repositories/Random/slide-visuals/slides-ds"))
import ds
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "img")

WASH, PAGE = "F4F8FA", "FFFFFF"
INK, MUTED, CAP = "0F1A40", "52525B", "71717A"
ACCENT, TINT, BORDER, NAVY = "0F766E", "F0FDFA", "E4E4E7", "0F1A40"
FAINT = "F4F4F5"
BRAND = ["FC0061", "BA00C7", "6000F3", "004BD9", "00DC96"]
PS, IN = "Poppins SemiBold", "Inter"

W, H, M = 720.0, 405.0, 44.0
CW = W - 2 * M
GAP = 15.0
CDW = (CW - 2 * GAP) / 3.0          # card width
CDH = 136.0                          # card height
ROW1, ROW2 = 78.0, 227.0

prs = Presentation()
prs.slide_width, prs.slide_height = Pt(W), Pt(H)
s = prs.slides.add_slide(prs.slide_layouts[6])
ds.rect(s, 0, 0, W, H, fill=WASH)
seg = W / 5.0
for i, c in enumerate(BRAND):
    ds.rect(s, i * seg, 0, seg + 0.4, 3.5, fill=c)


def txt(x, y, w, h, runs, ls=1.35, align=None):
    tb = ds.textbox(s, x, y, w, h)
    para = {"runs": runs, "line_spacing": ls}
    if align is not None:
        para["align"] = align
    ds.write(tb.text_frame, [para])


def r(t, size, color=MUTED, bold=False, font=IN, **kw):
    return dict(t=t, size=size, color=color, bold=bold, font=font, **kw)


def mini_page(x, y, w, label=None):
    """A little A4 sheet: brand bar, a title block, a few lines of prose."""
    h = w * 1.413
    ds.rect(s, x, y, w, h, fill=PAGE, line=BORDER, line_w=0.5)
    bs = w / 5.0
    for i, c in enumerate(BRAND):
        ds.rect(s, x + i * bs, y, bs + 0.2, 1.3, fill=c)
    ds.rect(s, x + w * .14, y + h * .18, w * .55, h * .055, fill=NAVY)
    yy = y + h * .30
    for frac in (.72, .66, .70, .58, .68, .40):
        ds.rect(s, x + w * .14, yy, w * frac, 0.9, fill="D4D4D8")
        yy += h * .052
    if label:
        txt(x - 6, y + h + 2.5, w + 12, 9,
            [r(label, 5, CAP, bold=True)], ls=1.0, align=PP_ALIGN.CENTER)
    return h


# ---------------------------------------------------------------- the visuals
def v_newchat(x, y, w, h):
    bx, bw = x + 14, w - 28
    ds.rect(s, bx, y + 9, bw, 36, fill=PAGE, radius=4, line=BORDER, line_w=0.6)
    ds.rect(s, bx + 11, y + 19, 2, 8, fill=ACCENT)           # caret
    txt(bx + 17, y + 17.5, bw - 30, 11, [r("How can I help you today?", 6, "A1A1AA")],
        ls=1.0)
    ds.rect(s, bx + 9, y + 32, 11, 9, fill=FAINT, radius=2, line=BORDER, line_w=0.5)
    txt(bx + 9, y + 33.2, 11, 9, [r("+", 6.5, MUTED, bold=True)], ls=1.0,
        align=PP_ALIGN.CENTER)


def v_menu(x, y, w, h):
    """Drawn from img/menu-design-system.png, translated. Same items, same order."""
    pw = 92.0
    ds.rect(s, x, y + 12, pw, 42, fill=PAGE, radius=3, line=BORDER, line_w=0.6)
    rows = [("Upload a file", False), ("Design system", True), ("Plugins", False)]
    ry = y + 15
    for name, sel in rows:
        if sel:
            ds.rect(s, x + 2.5, ry - 1.2, pw - 5, 12, fill=FAINT, radius=2)
        txt(x + 7, ry, pw - 20, 10,
            [r(name, 5.9, INK if sel else MUTED, bold=sel)], ls=1.0)
        if sel:
            txt(x + pw - 11, ry, 8, 10, [r("›", 6.5, MUTED)], ls=1.0)
        ry += 12.5

    sx, sw = x + 84, w - 84
    ds.rect(s, sx, y, sw, 52, fill=PAGE, radius=3, line=BORDER, line_w=0.6)
    txt(sx + 8, y + 5, sw - 16, 9, [r("Yours", 5, CAP)], ls=1.0)
    for i, (name, on) in enumerate((("Vianova Brandbook", True), ("Vianova DS", False))):
        iy = y + 15 + i * 11.5
        ds.rect(s, sx + 8, iy + 0.6, 6, 6, fill=ACCENT if on else PAGE,
                radius=1, line=ACCENT if on else "D4D4D8", line_w=0.6)
        txt(sx + 18, iy, sw - 26, 10,
            [r(name, 5.9, INK if on else MUTED, bold=on)], ls=1.0)
    ds.rect(s, sx + 8, y + 39, sw - 16, 0.5, fill=BORDER)
    txt(sx + 8, y + 42, sw - 16, 9, [r("Manage design systems", 5.3, MUTED)], ls=1.0)


def v_templates(x, y, w, h):
    tws = 29.0
    total = 3 * tws + 2 * 17
    sx = x + (w - total) / 2.0
    for i, (f, lab) in enumerate((("page-minimal.png", "VN-Minimal"),
                                  ("page-pager.png", "VN-Pager"),
                                  ("page-premium.png", "VN-Premium"))):
        px = sx + i * (tws + 17)
        s.shapes.add_picture(os.path.join(IMG, f), Pt(px), Pt(y + 2),
                             width=Pt(tws), height=Pt(tws * 1.413))
        ds.rect(s, px, y + 2, tws, tws * 1.413, fill=None, line=BORDER, line_w=0.5)
        txt(px - 8, y + 2 + tws * 1.413 + 2.5, tws + 16, 9,
            [r(lab, 5, CAP, bold=True)], ls=1.0, align=PP_ALIGN.CENTER)


def v_prompt(x, y, w, h):
    ds.rect(s, x, y + 1, w, h - 2, fill=TINT, radius=3)
    ds.rect(s, x, y + 1, 1.8, h - 2, fill=ACCENT)
    txt(x + 9, y + 6, w - 18, 30,
        [r("Make me a ", 5.9, INK), r("VN-Pager", 5.9, ACCENT, bold=True),
         r(" in a design canvas, using the Vianova Brandbook design system.",
           5.9, INK)], ls=1.35)
    txt(x + 9, y + 26, w - 18, 26,
        [r("Text: ", 5.9, INK), r("[paste]", 5.9, MUTED),
         r("   Numbers, with sources: ", 5.9, INK), r("[paste]", 5.9, MUTED),
         r("   Images: ", 5.9, INK), r("attached", 5.9, MUTED)], ls=1.35)


def v_bubbles(x, y, w, h):
    bw = w * 0.78
    ds.rect(s, x + w - bw, y + 4, bw, 19, fill=ACCENT, radius=4)
    txt(x + w - bw + 7, y + 9, bw - 14, 12,
        [r("Page two should be one column.", 5.7, "FFFFFF")], ls=1.0)
    bw2 = w * 0.62
    ds.rect(s, x, y + 29, bw2, 19, fill=PAGE, radius=4, line=BORDER, line_w=0.6)
    txt(x + 7, y + 34, bw2 - 14, 12,
        [r("Done — the table moved too.", 5.7, MUTED)], ls=1.0)


def v_pdf(x, y, w, h):
    ph = mini_page(x + 12, y + 3, 32)
    px = x + 12 + 32
    ds.rect(s, px + 14, y + 16, 26, 11, fill=NAVY, radius=2)
    txt(px + 14, y + 18.2, 26, 10, [r("PDF", 5.6, "FAFAFA", bold=True)], ls=1.0,
        align=PP_ALIGN.CENTER)
    txt(px + 46, y + 18.2, w - (px - x) - 46, 10,
        [r("A4 · 100%", 5.6, CAP)], ls=1.0)


# ---------------------------------------------------------------- the content
CARDS = [
    ("Start a new chat", "On claude.ai. Any chat will do — a design canvas is "
     "something you ask for, not a different place to go.", v_newchat),
    ("Switch the design system on", "Click +, then Design system, then Vianova "
     "Brandbook. Set it as your default and you never do this again.", v_menu),
    ("Name the template", "VN-Minimal for a long paper. VN-Pager for one to "
     "three pages. VN-Premium when a photograph carries it.", v_templates),
    ("Ask, and hand over your content", "Your text. Every number with where it came "
     "from. Your images. And the one thing the reader should do at the end.",
     v_prompt),
    ("Say what is wrong, in plain words", "No design vocabulary needed. Keep going "
     "until it reads right — that is what the canvas is for.", v_bubbles),
    ("Print to PDF", "A4 · 100% · no margins · backgrounds on. "
     "Anything else and the brand bar is cropped off the top edge.", v_pdf),
]

# ---- eyebrow + title
txt(M, 24, CW, 12, [r("YOU HAVE THE DESIGN SYSTEM", 7.5, ACCENT, bold=True, spc=90)],
    ls=1.0)
txt(M, 41, CW, 30, [r("Six steps to a finished document", 18.5, INK, font=PS)],
    ls=1.08)

# ---- the six cards
VH = 54.0
worst = 0.0
for i, (lead, detail, visual) in enumerate(CARDS):
    col, row = i % 3, i // 3
    x = M + col * (CDW + GAP)
    y = ROW1 if row == 0 else ROW2
    ds.rect(s, x, y, CDW, CDH, fill=PAGE, radius=5, line=BORDER, line_w=0.6)
    visual(x + 11, y + 11, CDW - 22, VH)

    ds.ellipse(s, x + 11, y + 71.5, 13, ACCENT)
    txt(x + 11, y + 74.3, 13, 10, [r(str(i + 1), 7, "FFFFFF", bold=True)], ls=1.0,
        align=PP_ALIGN.CENTER)
    txt(x + 30, y + 71, CDW - 41, 14, [r(lead, 8.2, INK, bold=True)], ls=1.3)

    dh = ds.text_height(detail, CDW - 22, 7.5, 400, 1.38, family="Inter")
    txt(x + 11, y + 87, CDW - 22, dh + 4, [r(detail, 7.5, MUTED)], ls=1.38)
    worst = max(worst, 87 + dh)

# ---- footer
txt(M, 379.9, CW, 12,
    [r("Claude does the layout — you bring the words, the numbers and the "
       "pictures.", 7, MUTED),
     r("     No access yet? ask Miguel to share the design system; there is nothing "
       "to install.", 7, CAP)], ls=1.0)

OUT = os.path.join(HERE, "Vianova-document-in-six-steps.pptx")
prs.save(OUT)
assert worst <= CDH - 8, (
    "a card's body runs past its card: %.1f into a %.0fpt card. Shorten the "
    "text or grow CDH (and ROW2 with it)." % (worst, CDH))
assert ROW2 + CDH <= 379.9 - 8, "row 2 collides with the footer"
print("1 slide ->", OUT)
print("deepest card text ends at", round(worst, 1), "of", CDH, "card height")
print("row 2 bottom", ROW2 + CDH, "| footer ink 379.9")
