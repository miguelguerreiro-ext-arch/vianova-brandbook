"""Vianova Brandbook — how to make a document. python-pptx, imported into Google Slides.

House style for decks (vianova-ds/references/house-decks.md): Poppins SemiBold
headlines, Inter for everything else, light "Pagers composition" tokens.
Real SemiBold survives a pptx import; the Times trap is Apps Script only.
Layout flows from MEASURED title height, never fixed offsets.
"""
import sys, os
sys.path.insert(0, os.path.expanduser(
    "~/Developer/AI Repositories/Random/slide-visuals/slides-ds"))
import ds
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")

# ---------------------------------------------------------------- tokens
PAGE   = "FFFFFF"
WASH   = "F4F8FA"
INK    = "0F1A40"
MUTED  = "52525B"
CAP    = "71717A"
ACCENT = "0F766E"
TINT   = "F0FDFA"
BORDER = "E4E4E7"
NAVY   = "0F1A40"
BRAND  = ["FC0061", "BA00C7", "6000F3", "004BD9", "00DC96"]

PS = "Poppins SemiBold"      # weight 600, named family + bold=False
PR = "Poppins"
IN = "Inter"

W, H   = 720.0, 405.0
M      = 44.0
CW     = W - 2 * M           # 632
EY_Y   = 32.4                # eyebrow ink top
T_Y    = 56.0                # title ink top
FOOT_Y = 379.9

prs = Presentation()
prs.slide_width, prs.slide_height = Pt(W), Pt(H)
BLANK = prs.slide_layouts[6]
N = [0]


def ribbon(slide):
    """The spectrum ribbon: five brand colours, full bleed, 3.5pt. Used whole."""
    seg = W / 5.0
    for i, c in enumerate(BRAND):
        ds.rect(slide, i * seg, 0, seg + 0.4, 3.5, fill=c)


def base(wash=True):
    s = prs.slides.add_slide(BLANK)
    ds.rect(s, 0, 0, W, H, fill=WASH if wash else PAGE)
    ribbon(s)
    return s


def eyebrow(s, text, color=ACCENT, y=EY_Y):
    tb = ds.textbox(s, M, y - 1.5, CW, 12)
    ds.write(tb.text_frame, [{"runs": [dict(t=text.upper(), size=7.5, bold=True,
                                            color=color, font=IN, spc=90)],
                              "line_spacing": 1.0}])
    return tb


def title(s, text, y=T_Y, size=22, width=CW, color=INK):
    h = ds.text_height(text, width, size, 600, 1.08, family="Poppins")
    tb = ds.textbox(s, M, y - size * 0.22, width, h + 6)
    ds.write(tb.text_frame, [{"runs": [dict(t=text, size=size, color=color, font=PS)],
                              "line_spacing": 1.08}])
    return y + h          # ink bottom, measured


def lead(s, text, y, width=CW, color=MUTED, size=9):
    h = ds.text_height(text, width, size, 400, 1.45, family="Inter")
    tb = ds.textbox(s, M, y, width, h + 4)
    ds.write(tb.text_frame, [{"runs": [dict(t=text, size=size, color=color, font=IN)],
                              "line_spacing": 1.45}])
    return y + h


def footer(s, runner):
    N[0] += 1
    tb = ds.textbox(s, M, FOOT_Y, CW - 40, 12)
    ds.write(tb.text_frame, [{"runs": [dict(t=runner, size=7, color=CAP, font=IN)],
                              "line_spacing": 1.0}])
    tb = ds.textbox(s, W - M - 40, FOOT_Y, 40, 12)
    ds.write(tb.text_frame, [{"runs": [dict(t=f"{N[0]:02d}", size=7.5, bold=True,
                                            color=ACCENT, font=IN)],
                              "line_spacing": 1.0, "align": PP_ALIGN.RIGHT}])


def pic(s, name, x, y, w=None, h=None):
    from PIL import Image
    p = os.path.join(IMG, name)
    iw, ih = Image.open(p).size
    if w is None:
        w = h * iw / ih
    if h is None:
        h = w * ih / iw
    s.shapes.add_picture(p, Pt(x), Pt(y), Pt(w), Pt(h))
    return y + h


def card(s, x, y, w, h, fill=PAGE, line=BORDER, radius=5):
    return ds.rect(s, x, y, w, h, fill=fill, radius=radius, line=line, line_w=0.6)


def stars(text, **kw):
    """Poppins has no U+2605, and the ★ is part of the Figma page name. An unsplit
       run falls back to Linux Libertine and the whole label exports as a serif —
       same trap as the arrow glyph. Each ★ becomes its own Inter run."""
    out, buf = [], ""
    for ch in text:
        if ch == "\u2605":
            if buf:
                out.append(dict(t=buf, **kw)); buf = ""
            out.append(dict(**{**kw, "t": ch, "font": IN}))
        else:
            buf += ch
    if buf:
        out.append(dict(t=buf, **kw))
    return out


def bullets(s, items, x, y, w, size=8.5, gap=5.0, color=MUTED, dot=ACCENT):
    """Accent-square bullets, one block per item, heights measured."""
    for t in items:
        ds.rect(s, x, y + size * 0.60, 3.2, 3.2, fill=dot)   # optical centre of the first line
        h = ds.text_height(t, w - 11, size, 400, 1.42, family="Inter")
        tb = ds.textbox(s, x + 11, y - 1, w - 11, h + 4)
        ds.write(tb.text_frame, [{"runs": [dict(t=t, size=size, color=color, font=IN)],
                                  "line_spacing": 1.42}])
        y += h + gap
    return y


def chev(s, cx, cy, size=7, color=ACCENT):
    """A step arrow drawn as a shape. Poppins has no arrow glyph and a text
       arrow silently falls back to a serif on export."""
    from pptx.enum.shapes import MSO_SHAPE
    sh = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
                            Pt(cx - size / 2), Pt(cy - size / 2), Pt(size), Pt(size))
    sh.rotation = 90
    sh.shadow.inherit = False
    ds.solid(sh, color); ds.no_stroke(sh)


def labelled(s, x, y, w, h, kicker, name, body, fill=PAGE, line=BORDER,
             kcol=ACCENT, ncol=INK, bcol=MUTED):
    card(s, x, y, w, h, fill=fill, line=line)
    tb = ds.textbox(s, x + 12, y + 11, w - 24, h - 22)
    ds.write(tb.text_frame, [
        {"runs": [dict(t=kicker.upper(), size=6.5, bold=True, color=kcol, font=IN, spc=80)],
         "line_spacing": 1.0},
        {"runs": [dict(t=name, size=11.5, color=ncol, font=PS)],
         "line_spacing": 1.12, "space_before": 5},
        {"runs": [dict(t=body, size=8, color=bcol, font=IN)],
         "line_spacing": 1.4, "space_before": 5},
    ])


# ============================================================ 01 · Cover
s = base(wash=False)
ds.rect(s, 0, 0, W, H, fill=WASH)
ds.rect(s, M, 74, CW, 212, fill=NAVY, radius=10)
ribbon(s)
tb = ds.textbox(s, M + 34, 104, 430, 24)
ds.write(tb.text_frame, [{"runs": [dict(t="VIANOVA BRANDBOOK  ·  HOW TO USE IT",
                                        size=7.5, bold=True, color="7DD3C8", font=IN, spc=100)],
                          "line_spacing": 1.0}])
tb = ds.textbox(s, M + 34, 126, 470, 90)
ds.write(tb.text_frame, [{"runs": [dict(t="Make a Vianova document", size=32,
                                        color="FAFAFA", font=PS)], "line_spacing": 1.06}])
tb = ds.textbox(s, M + 34, 176, 440, 60)
ds.write(tb.text_frame, [{"runs": [dict(
    t="Pick one of three templates in the Brandbook, hand your text and pictures to a "
      "Claude design canvas, and get a page that already looks like Vianova.",
    size=11, color="C7D0E4", font=PR)], "line_spacing": 1.42}])
tb = ds.textbox(s, M + 34, 240, 470, 30)
ds.write(tb.text_frame, [
    {"runs": [dict(t="Doc-Minimal   ·   Doc-Pager   ·   Doc-Premium", size=9,
                   bold=True, color="FAFAFA", font=IN)], "line_spacing": 1.3}])
tb = ds.textbox(s, M, 300, CW, 40)
ds.write(tb.text_frame, [
    {"runs": [dict(t="The Brandbook  ", size=8, color=CAP, font=IN),
              dict(t="figma.com/design/rBgYzyWoDFPc76K0mpuDaP  ·  node 129-141",
                   size=8, bold=True, color=INK, font=IN)], "line_spacing": 1.5},
    {"runs": [dict(t="Everything in this deck was read from that file and from the "
                     "published design system on 1 December 2026.",
                   size=8, color=CAP, font=IN)], "line_spacing": 1.5},
])

# ======================================================= 02 · Setup, once
s = base()
eyebrow(s, "Before you start")
y = title(s, "Set this up once")
y = lead(s, "The canvas needs to know what Vianova looks like. You point it at the "
            "published design system, and after that every canvas you open starts "
            "with the right colours, type and components.", y + 14, width=520)
cy = y + 20
cw = (CW - 2 * 14) / 3.0
steps = [
    ("Step 1", "Open the design system",
     "claude.ai/artifact/3AmZG5LnksFDL72uy5GA6F — the Vianova Brandbook design system. "
     "Open it once so it appears in your list."),
    ("Step 2", "Ask if it will not open",
     "It is private. If you get a sign-in wall or a 404, ask Miguel to share it with "
     "you. Nothing else in this deck works until it opens."),
    ("Step 3", "Make it the default",
     "Set it as your default design system so a new canvas picks it up without being "
     "told. Otherwise attach it each time."),
]
for i, (k, n, b) in enumerate(steps):
    labelled(s, M + i * (cw + 14), cy, cw, 118, k, n, b)
footer(s, "Setup  ·  once per person")

# ================================================ 03 · The shape of the job
s = base()
eyebrow(s, "The whole route")
y = title(s, "Three moves, and the document exists")
y = lead(s, "You are not drawing anything. You choose a template, say what the "
            "document is, and hand over the words and pictures.", y + 14, width=520)
bx, bw, bh, byy = M, 188.0, 108.0, y + 26
boxes = [
    ("In Figma", "Pick a template", "Open the Brandbook, look at the three ★ Doc- pages, choose one."),
    ("In Claude", "Open a design canvas", "With the Brandbook design system attached, name the template you picked."),
    ("Out", "Your document", "A page on the Vianova grid, in Poppins, with the real components."),
]
for i, (k, n, b) in enumerate(boxes):
    x = bx + i * (bw + 34)
    labelled(s, x, byy, bw, bh, k, n, b,
             fill=TINT if i == 1 else PAGE,
             line=ACCENT if i == 1 else BORDER)
    if i < 2:
        chev(s, x + bw + 17, byy + bh / 2)
tb = ds.textbox(s, M, byy + bh + 16, CW, 20)
ds.write(tb.text_frame, [{"runs": [
    dict(t="The canvas reads the design system, not this deck. ", size=8, bold=True,
         color=INK, font=IN),
    dict(t="If the two ever disagree, the design system and the Figma file are right.",
         size=8, color=MUTED, font=IN)], "line_spacing": 1.4}])
footer(s, "The shape of the job")

# ================================================== 04 · The three templates
s = base()
eyebrow(s, "What is in the Brandbook")
y = title(s, "Three document templates")
py = y + 14
pw = 132.0
gap = (CW - 3 * pw) / 2.0
tpl = [
    ("page-minimal.png", "Doc-Minimal", "Long documents",
     "White papers, tenders, concepts. Many pages, two columns, a contents page."),
    ("page-pager.png", "Doc-Pager", "One to three pages",
     "Product one-pagers. Stat tiles, comparison rows, a closing call to action."),
    ("page-premium.png", "Doc-Premium", "Photo-led",
     "Case studies and briefings. Full-bleed photo hero, quote band, screenshots."),
]
for i, (img, name, kick, body) in enumerate(tpl):
    x = M + i * (pw + gap)
    ds.rect(s, x, py, pw, pw * 842 / 596, fill=PAGE, line=BORDER, line_w=0.6)
    pic(s, img, x, py, w=pw)
    ty = py + pw * 842 / 596 + 10
    tb = ds.textbox(s, x, ty, pw, 60)
    ds.write(tb.text_frame, [
        {"runs": [dict(t=kick.upper(), size=6.5, bold=True, color=ACCENT, font=IN, spc=80)],
         "line_spacing": 1.0},
        {"runs": [dict(t=name, size=11.5, color=INK, font=PS)],
         "line_spacing": 1.1, "space_before": 4},
        {"runs": [dict(t=body, size=7.5, color=MUTED, font=IN)],
         "line_spacing": 1.38, "space_before": 3},
    ])
footer(s, "The three templates")

# =============================================================== 05 · Which one
s = base()
eyebrow(s, "Choosing")
y = title(s, "Which template, and why it matters")
y = lead(s, "The two page geometries are different and must never be mixed in one "
            "document. Choosing the template is choosing the grid.", y + 14, width=540)
ty = y + 24
cols = [210.0, 104.0, 104.0, 0]
cols[3] = CW - sum(cols[:3]) - 3 * 10
head = ["Use it for", "Pages", "Margin / measure", "What it gives you"]
rows = [
    ("A long document someone reads at a desk", "4 and up", "54 / 487.276pt",
     "Two-column prose, contents page, tables, schedules"),
    ("A product page someone is handed", "1–3", "36 / 513.276pt",
     "Stat tiles, Q&A, comparison and spec rows, a CTA"),
    ("A story with photographs and screens", "2–4", "36 / 513.276pt",
     "Photo hero, quote band, browser frames, step cards"),
]
names = ["Doc-Minimal", "Doc-Pager", "Doc-Premium"]
# head
ds.rect(s, M, ty, CW, 20, fill="EEF2F5")
cx = M + 10
for i, hh in enumerate(head):
    tb = ds.textbox(s, cx, ty + 6, cols[i] - 10, 12)
    ds.write(tb.text_frame, [{"runs": [dict(t=hh.upper(), size=6.5, bold=True,
                                            color=MUTED, font=IN, spc=65)],
                              "line_spacing": 1.0}])
    cx += cols[i] + 10
ry = ty + 20
for ri, r in enumerate(rows):
    hs = [ds.text_height(r[i], cols[i] - 10, 8, 400, 1.4, family="Inter") for i in range(4)]
    rh = max(hs) + 24
    ds.rect(s, M, ry, CW, 0.75, fill=BORDER)
    tb = ds.textbox(s, M + 10, ry + 7, cols[0] - 10, 14)
    ds.write(tb.text_frame, [{"runs": [dict(t=names[ri], size=9, color=INK, font=PS)],
                              "line_spacing": 1.0}])
    cx = M + 10
    for i in range(4):
        tb = ds.textbox(s, cx, ry + (23 if i == 0 else 9), cols[i] - 10, rh)
        ds.write(tb.text_frame, [{"runs": [dict(t=r[i], size=8, color=MUTED if i else CAP,
                                                font=IN)], "line_spacing": 1.4}])
        cx += cols[i] + 10
    ry += rh
ds.rect(s, M, ry, CW, 0.75, fill=BORDER)
tb = ds.textbox(s, M, ry + 10, CW, 16)
ds.write(tb.text_frame, [{"runs": [
    dict(t="Pager and Premium share a grid. ", size=8, bold=True, color=INK, font=IN),
    dict(t="Premium is a Pager variant that adds full-bleed elements, so a Premium "
           "document may use any Pager component.", size=8, color=MUTED, font=IN)],
    "line_spacing": 1.4}])
footer(s, "Choosing a template")

# ====================================================== 06 · Step 1, Figma
s = base()
eyebrow(s, "Step 1")
y = title(s, "Open the Brandbook")
iw = 162.0
pic(s, "brandbook-cover.png", M, y + 18, w=iw)
ds.rect(s, M, y + 18, iw, iw * 842 / 596, fill=None, line=BORDER, line_w=0.6)
tx = M + iw + 30
tw = CW - iw - 30
intro = ("One Figma file holds everything: the colours, the type, the mark, the grid "
         "and every component. You do not have to read it end to end — but open it "
         "once, so you know what the canvas is working from.")
ih = ds.text_height(intro, tw, 9, 400, 1.45, family="Inter")
tb = ds.textbox(s, tx, y + 18, tw, ih + 6)
ds.write(tb.text_frame, [{"runs": [dict(t=intro, size=9, color=MUTED, font=IN)],
                          "line_spacing": 1.45}])
by = y + 18 + ih + 14
tb = ds.textbox(s, tx, by, tw, 30)
ds.write(tb.text_frame, [
    {"runs": [dict(t="figma.com/design/rBgYzyWoDFPc76K0mpuDaP", size=8.5, bold=True,
                   color=ACCENT, font=IN)], "line_spacing": 1.3},
    {"runs": [dict(t="node-id=129-141 opens the cover, which lists the six pages.",
                   size=8, color=MUTED, font=IN)], "line_spacing": 1.4, "space_before": 2},
])
by += 34
by = bullets(s, [
    "Six Brandbook pages: Colour, Type, Logo, Grid, Components, Dense documents.",
    "A Components page with every component drawn at its real size.",
    "Three ★ Doc- pages, one per template, each showing finished pages.",
    "Two ★ VIP- pages for the app's exported reports. Not covered here.",
], tx, by, tw)
ds.rect(s, tx, by + 8, tw, 0.75, fill=BORDER)
tb = ds.textbox(s, tx, by + 18, tw, 40)
ds.write(tb.text_frame, [{"runs": [
    dict(t="The file is the master. ", size=8, bold=True, color=INK, font=IN),
    dict(t="Where the canvas, this deck and Figma disagree, Figma is right — the "
           "design system is generated from it.", size=8, color=MUTED, font=IN)],
    "line_spacing": 1.42}])
footer(s, "Step 1  ·  Open the Brandbook")

# ================================================ 07 · Step 2, the template page
s = base()
eyebrow(s, "Step 2")
y = title(s, "Look at the page for the template you picked")
y = lead(s, "Each ★ Doc- page shows the template as finished pages, not as parts. "
            "This is what you are asking for, so it is worth thirty seconds.",
         y + 14, width=560)
yy = y + 20
rows2 = [("master-pager.png", "★ Doc-Pager", "Three pages: stats, comparison, Q&A, closing CTA."),
         ("master-premium.png", "★ Doc-Premium", "Three pages: photo hero, evidence, quote band, screens.")]
iw2 = 268.0
cap_bottom = yy
for i, (img, name, body) in enumerate(rows2):
    x = M + i * (iw2 + 96)
    hh = pic(s, img, x, yy, w=iw2) - yy
    bh2 = ds.text_height(body, iw2, 8, 400, 1.4, family="Inter")
    tb = ds.textbox(s, x, yy + hh + 9, iw2, bh2 + 22)
    ds.write(tb.text_frame, [
        {"runs": stars(name, size=9.5, color=INK, font=PS), "line_spacing": 1.1},
        {"runs": [dict(t=body, size=8, color=MUTED, font=IN)],
         "line_spacing": 1.4, "space_before": 3},
    ])
    cap_bottom = max(cap_bottom, yy + hh + 9 + bh2 + 16)
tb = ds.textbox(s, M, cap_bottom + 12, CW, 30)
ds.write(tb.text_frame, [{"runs": [
    dict(t="\u2605 Doc-Minimal ", size=8, bold=True, color=INK, font=IN),
    dict(t="works the same way — eight pages, from the cover and contents through "
           "tables, figures and a schedule.", size=8, color=MUTED, font=IN)],
    "line_spacing": 1.4}])
footer(s, "Step 2  ·  Read the template page")

# ============================================= 08 · Step 3, the design canvas
s = base()
eyebrow(s, "Step 3")
y = title(s, "Open a Claude design canvas")
y = lead(s, "A design canvas is where the document gets built. It reads the Brandbook "
            "design system, so it already knows the colours, the type ladder, the two "
            "page grids and all 48 components.", y + 14, width=540)
dy = y + 22
dw, dh = 330.0, 168.0
ds.rect(s, M, dy, dw, dh, fill=PAGE, radius=6, line=BORDER, line_w=0.6)
ds.rect(s, M, dy, dw, 17, fill="EEF2F5", radius=6, line=BORDER, line_w=0.6)
for i in range(3):
    ds.ellipse(s, M + 10 + i * 8, dy + 6.5, 4.5, "D1D5DB")
tb = ds.textbox(s, M + 40, dy + 4.5, dw - 50, 10)
ds.write(tb.text_frame, [{"runs": [dict(t="Design canvas", size=6.5, color=CAP, font=IN)],
                          "line_spacing": 1.0}])
ds.rect(s, M + 1, dy + 17, 92, dh - 18, fill="FAFBFC")
tb = ds.textbox(s, M + 10, dy + 27, 76, 90)
ds.write(tb.text_frame, [
    {"runs": [dict(t="DESIGN SYSTEM", size=5.5, bold=True, color=CAP, font=IN, spc=70)],
     "line_spacing": 1.0},
    {"runs": [dict(t="Vianova\nBrandbook", size=8, color=INK, font=PS)],
     "line_spacing": 1.2, "space_before": 4},
    {"runs": [dict(t="48 components\n3 templates\n84 variables", size=6.5, color=MUTED,
                   font=IN)], "line_spacing": 1.45, "space_before": 6},
])
ds.rect(s, M + 104, dy + 30, 206, 96, fill="F7F9FB", radius=4, line=BORDER, line_w=0.5)
tb = ds.textbox(s, M + 114, dy + 42, 186, 76)
ds.write(tb.text_frame, [{"runs": [dict(t="your document\nappears here", size=8,
                                        color=CAP, font=IN)],
                          "line_spacing": 1.4, "align": PP_ALIGN.CENTER}])
tb = ds.textbox(s, M, dy + dh + 8, dw, 14)
ds.write(tb.text_frame, [{"runs": [dict(t="A diagram, not a screenshot.", size=6.5,
                                        color=CAP, font=IN, italic=True)],
                          "line_spacing": 1.0}])
rx = M + dw + 36
rw = CW - dw - 36
bullets(s, [
    "If you set the design system as your default in Step 3 of the setup, a new canvas "
    "already has it. If not, attach it before you ask for anything.",
    "Say which template you want by name. “Doc-Pager” is enough; the canvas knows the "
    "grid that goes with it.",
    "Ask for one document at a time. Two templates in one canvas is how the two page "
    "geometries get mixed.",
], rx, dy + 2, rw)
footer(s, "Step 3  ·  Open a design canvas")

# ============================================================ 09 · Step 4, the ask
s = base()
eyebrow(s, "Step 4")
y = title(s, "Ask for the document")
y = lead(s, "Four things make a request the canvas can act on. Leave one out and you "
            "will be asked for it, or worse, it will be guessed.", y + 14, width=540)
ay = y + 22
aw = (CW - 3 * 12) / 4.0
parts = [
    ("1", "The template", "“Build this as a Doc-Pager.” Name it. Do not describe a layout."),
    ("2", "What it is", "“A one-pager for transport authorities about harsh-braking data.”"),
    ("3", "The content", "Your text, your numbers with their sources, your images."),
    ("4", "The one action", "What the reader should do at the end. One, not three."),
]
for i, (n, name, body) in enumerate(parts):
    x = M + i * (aw + 12)
    card(s, x, ay, aw, 104, fill=PAGE)
    ds.ellipse(s, x + 12, ay + 12, 16, ACCENT)
    tb = ds.textbox(s, x + 12, ay + 15.5, 16, 12)
    ds.write(tb.text_frame, [{"runs": [dict(t=n, size=8, bold=True, color="FFFFFF", font=IN)],
                              "line_spacing": 1.0, "align": PP_ALIGN.CENTER}])
    tb = ds.textbox(s, x + 12, ay + 36, aw - 24, 60)
    ds.write(tb.text_frame, [
        {"runs": [dict(t=name, size=9.5, color=INK, font=PS)], "line_spacing": 1.12},
        {"runs": [dict(t=body, size=7.5, color=MUTED, font=IN)],
         "line_spacing": 1.4, "space_before": 4},
    ])
qy = ay + 118
ds.rect(s, M, qy, CW, 56, fill=TINT, radius=5, line=ACCENT, line_w=0.6)
ds.rect(s, M, qy, 2.5, 56, fill=ACCENT)
tb = ds.textbox(s, M + 16, qy + 11, CW - 32, 40)
ds.write(tb.text_frame, [
    {"runs": [dict(t="PASTE THIS", size=6, bold=True, color=ACCENT, font=IN, spc=80)],
     "line_spacing": 1.0},
    {"runs": [dict(t="Build a Doc-Pager from the Vianova Brandbook design system. It is a "
                     "one-pager about X for Y. Here is the text and the numbers; every "
                     "number carries its source. The closing action is Z.",
                   size=8.5, color=INK, font=IN)], "line_spacing": 1.42, "space_before": 4},
])
footer(s, "Step 4  ·  The ask")

# ================================================= 10 · Step 5, your content
s = base()
eyebrow(s, "Step 5")
y = title(s, "Have your content ready")
y = lead(s, "The canvas writes the layout, not the document. What you bring decides "
            "whether the result is usable.", y + 14, width=520)
gy = y + 22
gw = (CW - 2 * 16) / 3.0
groups = [
    ("Words", "Written, not bulleted",
     ["Real sentences. Placeholder copy produces placeholder layout.",
      "A title short enough for two lines at 25.5pt.",
      "One standfirst sentence saying what this is and who it is for."]),
    ("Numbers", "Each with its source",
     ["Every figure carries where it came from and when.",
      "A number with no source does not go on a Vianova page.",
      "Say what the number counts, in a short phrase."]),
    ("Pictures", "Real ones",
     ["Photographs for Doc-Premium's hero and quote band.",
      "Screenshots at full width, not cropped to fit.",
      "Charts as data, not as a picture of a chart."]),
]
for i, (name, kick, items) in enumerate(groups):
    x = M + i * (gw + 16)
    card(s, x, gy, gw, 150, fill=PAGE)
    tb = ds.textbox(s, x + 14, gy + 13, gw - 28, 34)
    ds.write(tb.text_frame, [
        {"runs": [dict(t=name, size=11.5, color=INK, font=PS)], "line_spacing": 1.1},
        {"runs": [dict(t=kick, size=6.5, bold=True, color=ACCENT, font=IN, spc=70)],
         "line_spacing": 1.0, "space_before": 3},
    ])
    bullets(s, items, x + 14, gy + 54, gw - 28, size=7.5, gap=6)
footer(s, "Step 5  ·  Your content")

# ===================================================== 11 · Step 6, check it
s = base()
eyebrow(s, "Step 6")
y = title(s, "Read it against the rules before you send it")
y = lead(s, "Five checks. They are the things the system cares about and the things a "
            "generated page gets wrong.", y + 14, width=540)
ky = y + 24
checks = [
    ("One grid", "Every sheet on the same margin and measure. A Doc-Pager page and a "
                 "Doc-Minimal page never sit in one document."),
    ("Every number sourced", "If a figure has no source under it, either find the source "
                             "or take the figure out."),
    ("Graphics are literal", "A bar means a quantity, a dot means a count. Nothing on the "
                             "page is there to fill space."),
    ("One action", "The document asks the reader to do one thing. If there are three, "
                   "two of them are decoration."),
    ("Nothing near the edge", "14pt clear of all four edges. An office printer cannot "
                              "print there, whatever the screen shows."),
]
for i, (name, body) in enumerate(checks):
    cyy = ky + i * 28
    ds.rect(s, M, cyy + 3.5, 10, 10, fill=TINT, radius=2, line=ACCENT, line_w=0.6)
    ds.rect(s, M + 3, cyy + 7.3, 4, 2.6, fill=ACCENT)
    tb = ds.textbox(s, M + 22, cyy, 150, 16)
    ds.write(tb.text_frame, [{"runs": [dict(t=name, size=9.5, color=INK, font=PS)],
                              "line_spacing": 1.1}])
    tb = ds.textbox(s, M + 182, cyy + 1, CW - 182, 26)
    ds.write(tb.text_frame, [{"runs": [dict(t=body, size=8, color=MUTED, font=IN)],
                              "line_spacing": 1.4}])
    if i < len(checks) - 1:
        ds.rect(s, M, cyy + 22, CW, 0.75, fill=BORDER)
footer(s, "Step 6  ·  Check it")

# ====================================================== 12 · Step 7, the PDF
s = base()
eyebrow(s, "Step 7")
y = title(s, "Get it out as A4")
y = lead(s, "The templates are built in points on a real A4 sheet, so a PDF only comes "
            "out right if the print settings leave the page alone.", y + 14, width=520)
sy = y + 24
settings = [("Paper", "A4", "595.276 × 841.89pt. Never Letter — the measure is cut."),
            ("Scale", "100%", "“Fit to page” resizes the type and breaks the grid."),
            ("Margins", "None", "The template owns its margins. The browser must add none."),
            ("Backgrounds", "On", "Off drops the brand bar, every tint and every photo.")]
cwid = (CW - 3 * 12) / 4.0
for i, (k, v, b) in enumerate(settings):
    x = M + i * (cwid + 12)
    card(s, x, sy, cwid, 96, fill=PAGE)
    tb = ds.textbox(s, x + 13, sy + 13, cwid - 26, 70)
    ds.write(tb.text_frame, [
        {"runs": [dict(t=k.upper(), size=6.5, bold=True, color=CAP, font=IN, spc=70)],
         "line_spacing": 1.0},
        {"runs": [dict(t=v, size=16, color=ACCENT, font=PS)],
         "line_spacing": 1.1, "space_before": 3},
        {"runs": [dict(t=b, size=7.5, color=MUTED, font=IN)],
         "line_spacing": 1.4, "space_before": 4},
    ])
ny = sy + 112
ds.rect(s, M, ny, CW, 0.75, fill=BORDER)
tb = ds.textbox(s, M, ny + 11, CW, 40)
ds.write(tb.text_frame, [{"runs": [
    dict(t="Check the last page. ", size=8, bold=True, color=INK, font=IN),
    dict(t="A document that runs one line onto an extra sheet is the most common fault, "
           "and the easiest to fix: cut a sentence rather than shrink the type. Body is "
           "9/14 and stays 9/14.", size=8, color=MUTED, font=IN)], "line_spacing": 1.42}])
footer(s, "Step 7  ·  Out as A4")

# ======================================================= 13 · Prompt library
s = base()
eyebrow(s, "Copy these")
y = title(s, "Three prompts that work")
y = lead(s, "Replace what is in brackets. Everything else earns its place.",
         y + 14, width=520)
py2 = y + 20
prompts = [
    ("Doc-Minimal", "A long document",
     "Build a Doc-Minimal document from the Vianova Brandbook design system. It is a "
     "[white paper] on [subject] for [audience], about [n] pages. Use two-column prose "
     "and a contents page. Here is the text; the numbers and their sources are marked. "
     "Section titles are mine — do not reword them."),
    ("Doc-Pager", "A product one-pager",
     "Build a Doc-Pager from the Vianova Brandbook design system. One page about "
     "[product or capability] for [audience]. Four stat tiles from the numbers below, "
     "each with its source. A comparison table of today versus with Vianova. Close with "
     "one call to action: [action]."),
    ("Doc-Premium", "A photo-led case study",
     "Build a Doc-Premium case study from the Vianova Brandbook design system, [n] pages, "
     "about [customer] and [what they did]. Photo hero with the title. Stat cards, then "
     "two study blocks with evidence rows. A quote band with [the quote and who said it]. "
     "End with the product screens as browser frames and step cards."),
]
for i, (name, kick, body) in enumerate(prompts):
    yy = py2 + i * 76
    ds.rect(s, M, yy, CW, 66, fill=PAGE, radius=5, line=BORDER, line_w=0.6)
    ds.rect(s, M, yy, 2.5, 66, fill=BRAND[i + 1])
    tb = ds.textbox(s, M + 16, yy + 12, 108, 40)
    ds.write(tb.text_frame, [
        {"runs": [dict(t=name, size=10, color=INK, font=PS)], "line_spacing": 1.1},
        {"runs": [dict(t=kick, size=7, color=CAP, font=IN)],
         "line_spacing": 1.3, "space_before": 2},
    ])
    tb = ds.textbox(s, M + 136, yy + 12, CW - 152, 46)
    ds.write(tb.text_frame, [{"runs": [dict(t=body, size=8, color=MUTED, font=IN)],
                              "line_spacing": 1.45}])
footer(s, "Prompt library")

# ======================================================= 14 · Not negotiable
s = base()
eyebrow(s, "The hard rules", color="FC0061")
y = title(s, "Five things the system will not forgive")
ry2 = y + 24
rules = [
    ("Never mix the two page geometries",
     "Doc-Minimal runs a 54pt margin on a 487.276pt measure. Pager and Premium run 36pt "
     "on 513.276pt. One document, one grid."),
    ("A number carries its source",
     "On the page, under the figure, with a date. This is an evidence company; an "
     "unsourced number costs more than a missing one."),
    ("Graphics are literal",
     "Bars, dots and squares count something real. No decorative chart, no shape added "
     "because a corner looked empty."),
    ("One hue, one meaning",
     "Navy is structure. Teal is what already exists. Amber is conditional. Red-pink is "
     "display only — it is 3.95:1 on paper and never sets body, caption or a pill."),
    ("DRO and DMI deliverables carry no Vianova branding",
     "No logo, no brand bar, no Vianova colours. If the document is for that consortium, "
     "none of this deck applies to it."),
]
for i, (name, body) in enumerate(rules):
    yy = ry2 + i * 44
    hot = i == len(rules) - 1
    ds.rect(s, M, yy, CW, 36, fill="FFF1F4" if hot else PAGE, radius=4,
            line="FC0061" if hot else BORDER, line_w=0.6)
    ds.rect(s, M, yy, 2.5, 36, fill="FC0061" if hot else INK)
    tb = ds.textbox(s, M + 16, yy + 7, 214, 24)
    ds.write(tb.text_frame, [{"runs": [dict(t=name, size=9, color=INK, font=PS)],
                              "line_spacing": 1.14}])
    tb = ds.textbox(s, M + 244, yy + 7, CW - 260, 26)
    ds.write(tb.text_frame, [{"runs": [dict(t=body, size=7.5, color=MUTED, font=IN)],
                              "line_spacing": 1.4}])
footer(s, "The hard rules")

# ========================================================== 15 · Out of scope
s = base()
eyebrow(s, "Not in this deck")
y = title(s, "Two templates this guide does not cover")
y = lead(s, "The Brandbook also holds the two report formats the Vianova app exports. "
            "They are generated by the product, not written by a person, and they are "
            "themed by the customer's brand rather than Vianova's.", y + 14, width=540)
oy = y + 24
outs = [("★ VIP-HTML-Report", "The interactive report the app exports as .html. Inter, "
                              "pixels, the customer's theme."),
        ("★ VIP-PDF-Report", "The A4 report the app exports as .pdf through WeasyPrint. "
                             "Same theme contract and card markup as the HTML one.")]
ow = (CW - 16) / 2.0
for i, (name, body) in enumerate(outs):
    x = M + i * (ow + 16)
    card(s, x, oy, ow, 76, fill="F7F8F9", line=BORDER)
    tb = ds.textbox(s, x + 16, oy + 15, ow - 32, 50)
    ds.write(tb.text_frame, [
        {"runs": stars(name, size=10.5, color=MUTED, font=PS), "line_spacing": 1.1},
        {"runs": [dict(t=body, size=8, color=CAP, font=IN)],
         "line_spacing": 1.42, "space_before": 4},
    ])
tb = ds.textbox(s, M, oy + 94, CW, 30)
ds.write(tb.text_frame, [{"runs": [
    dict(t="If you need one of those, ", size=8, color=MUTED, font=IN),
    dict(t="it comes out of the product, not out of a canvas.", size=8, bold=True,
         color=INK, font=IN)], "line_spacing": 1.4}])
footer(s, "Out of scope")

# =========================================================== 16 · Provenance
s = base()
eyebrow(s, "Where this comes from")
y = title(s, "The sources, and who to ask")
py3 = y + 24
srcs = [
    ("The Brandbook, in Figma", "figma.com/design/rBgYzyWoDFPc76K0mpuDaP",
     "Where the design is made. Colour, type, the mark, the grid, every component, and "
     "the three ★ Doc- template pages. Change the design here, nowhere else."),
    ("The design system, on Claude", "claude.ai/artifact/3AmZG5LnksFDL72uy5GA6F",
     "What a design canvas reads: 84 variables, 15 text styles and 48 component cards, "
     "generated from a capture of the Figma file. Private — ask to be let in."),
    ("The kits, in the repository", "vianova-brandbook  ·  kit/vn-minimal, vn-pager, vn-premium",
     "The same components as plain CSS, in points, for anyone building a page by hand "
     "rather than on a canvas."),
]
for i, (name, where, body) in enumerate(srcs):
    yy = py3 + i * 62
    ds.rect(s, M, yy, CW, 0.75, fill=BORDER)
    tb = ds.textbox(s, M, yy + 11, 196, 34)
    ds.write(tb.text_frame, [
        {"runs": [dict(t=name, size=9.5, color=INK, font=PS)], "line_spacing": 1.12},
        {"runs": [dict(t=where, size=7, bold=True, color=ACCENT, font=IN)],
         "line_spacing": 1.35, "space_before": 3},
    ])
    tb = ds.textbox(s, M + 214, yy + 12, CW - 214, 40)
    ds.write(tb.text_frame, [{"runs": [dict(t=body, size=8, color=MUTED, font=IN)],
                              "line_spacing": 1.44}])
ey = py3 + 3 * 62
ds.rect(s, M, ey, CW, 0.75, fill=BORDER)
tb = ds.textbox(s, M, ey + 12, CW, 30)
ds.write(tb.text_frame, [{"runs": [
    dict(t="Something wrong, or missing? ", size=8, bold=True, color=INK, font=IN),
    dict(t="Say so rather than working around it. A template that does not fit a real "
           "document is a gap in the system, not a reason to invent a layout.",
         size=8, color=MUTED, font=IN)], "line_spacing": 1.42}])
footer(s, "Provenance")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "Vianova-Brandbook-how-to-make-a-document.pptx")
prs.save(OUT)
print(f"{len(prs.slides.__iter__.__self__._sldIdLst)} slides -> {OUT}")
