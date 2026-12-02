# Alert-Email

The transactional e-mail the Vianova app sends when a stream alert fires, and the four
unsubscribe pages behind its link. The app's **outbound notification** surface:

1. The gradient bar, then the lockup on the page ground, then a white card on the stage.
2. The org's accent on the eyebrow, the links and the totals box. Neutrals are DS light,
   fixed for every org.
3. **Inter throughout, no Poppins.** This is the deliberate break from VIP-HTML-Report.
   That report is a document someone presents, so it takes the house display split. An
   alert is read in five seconds on a phone and is mostly a table — Poppins headlines
   would dress up a worklist.
4. At most 10 rows and 6 columns, then a line naming what the CSV holds. Geometry columns
   never appear; they go to the CSV, where they are useful.
5. One unsubscribe block, in three variants by recipient.

Product underneath, not Evidence: the e-mail recedes so the table can speak. Nothing here
earns attention — the subject line already did that.

Its sibling is [VIP-HTML-Report](../vip-html-report/README.md). Same neutrals, same accent
contract, same `#da2777` trap (see below). Different type, different job.

**Source.** Structure and copy from the VIA-1924 renders (2 Dec 2026) — eight real
production alerts across de, en, sv and fr, plus the operator and zero-row variants.
Values from Vianova DS (digest of 2026-09-29). px.

**Figma.** Page **★ Alert-Email** in the Brandbook file (`rBgYzyWoDFPc76K0mpuDaP`).
Imported from this template, so the template is upstream — as it is for the `vip-*` kits.
Do not read a value off the frame.

## Files

| File | What it is |
|---|---|
| `template.html` | The e-mail, every block filled, styles inlined. Standalone — open it in a browser. |
| `alert-email.css` | The **authored** stylesheet. Not what ships: clients drop custom properties, so the service inlines it and substitutes the theme hexes literally. Keep the two in step; the template is the proof. |
| `unsubscribe.html` | The four unsubscribe states, stacked as a specimen. The service renders one `<main>` per request and drops the `.specimen` labels. |

Only three rules stay in `<style>` in the head, because they cannot be inlined: the width
query, the `prefers-color-scheme` block, and `:hover` on the unsubscribe pages.

The template shows four table rows, not ten, so the whole e-mail fits one screen while
you work on it. Production sends ten.

**Images are absolute URLs**, as they must be in e-mail. The template points at the
canonical DS brand exports; **the service re-hosts them on its own origin** rather than
hotlinking GitHub Pages. The canonical source is
`https://vianova-io.github.io/vianova-ds/brand/` — `vianova-logo@2x.png` and
`vianova-logo-white@2x.png`, the 1602×420 lockup, which is 122×32 at 32px tall. Never a
re-export of a re-export: the first build served a 200×53 PNG with a baked light ground
and no right-hand clearspace, which is what made the logo a white block in dark mode.

## Theme contract

The service substitutes these per org, from the same values VIP-HTML-Report takes on
`<body>`. There is no `--band`, `--deep-start` or `--deep-end`: this surface has no deep
ground to carry them.

| Property | Used for | Rule |
|---|---|---|
| `--accent` | Eyebrow, links, totals label | 4.5:1 on white **and** on `--accent-soft`; the app darkens a light logo colour until it passes, as it does for the report |
| `--accent-soft` | Totals box ground | Always carries accent type |
| `--accent-ink` | Type on an accent fill (Undo, Support) | White unless the accent is light |

**The unsubscribe button is not themed, and it does not change between schemes.**
It carries the DS destructive role, fixed for every org, because it marks one
specific action rather than the org's identity — and it is the only role in the kit
with no dark variant:

| Role | Both schemes | Source |
|---|---|---|
| `--danger` | `#e7000b` | DS `feedback/destructive`, light half |
| `--danger-ink` | `#ffffff` | **Local.** The DS ships `#fafafa`; the kit already uses `#ffffff` for ink on a fill, and it measures 4.77:1 against 4.57:1 |
| `--danger-hover` | `#c10007` | **Derived.** No red ramp in the digest, so there is no `destructive-hover` to take |

**Why there is no dark red.** The DS flips destructive to `#ff6467` with near-black
`#09090b` ink. White type cannot sit on that: `#ffffff` on `#ff6467` is 2.89:1, and
no red light enough to read as bright red on a dark card will carry white — AA needs
the fill at `#e7000b` or darker. Taking the light fill into dark mode costs
separation from the card, 3.71:1 where `#ff6467` gave 6.13:1, which still clears the
3:1 minimum for a control boundary. What it buys is a warning colour that means the
same thing in both schemes. Both numbers are pinned.

`#ffffff` on `#e7000b` is 4.77:1. That is the thinnest text margin in the kit — the
accent button is 5.47:1 — and it is the same contrast neighbourhood as the `#da2777`
the first build used and this kit rejects (4.63:1). The pink was wrong for being
marketing colour in a product surface, not for its ratio, but the red has no
headroom either: if the destructive fill ever gets a tint behind it, re-check it
against the tint rather than against white.

**Do not fall back to `#da2777`.** The report export does, and it is wrong there for the
same two reasons it would be wrong here: it fails AA on its own tint, and it puts
marketing colour in a product surface. The first build of the unsubscribe pages used it
as the primary button. Vianova's own default is `#0f766e`.

**Neutrals** are Vianova DS light, fixed for every org:

| Role | Value | Used for |
|---|---|---|
| Ink | `#09090b` | — (the card uses Secondary) |
| Secondary | `#18181b` | Title, count, cells, prose |
| Muted | `#52525b` | Scope line, column headers, attachment line, **the whole footer** |
| Caption | `#71717a` | The two notes under the table, and the swipe hint. **Type on white only** |
| Border | `#e4e4e7` | Header rule, header-row rule |
| Stage | `#f4f4f5` | Page ground, cell rules |
| Page | `#fafafa` | The header band behind the lockup |

Radii are 10px (totals box, button) and 14px (the card). The card loses its radius under
480px.

### Why the footer is Muted and not Caption

The footer sits **outside** the card, on the stage. That is what broke the first build:

| | On `#ffffff` | On `#f4f4f5` |
|---|---|---|
| `#71717a` Caption | 4.83:1 — passes | **4.40:1 — fails** |
| `#a1a1aa` | 2.53:1 | **2.33:1 — fails badly** |
| `#52525b` Muted | 7.17:1 | 6.52:1 |

`#a1a1aa` is not a role in this kit. Nothing in the footer is Caption, ever.

## Subject and sender

```
[<scope>] <alert name>: N <results>
Vianova Alerts <compliance@vianova.io>
```

**Drop the bracket when the alert name already begins with the scope.** Clients name their
own alerts and often put the city in front, so the plain rule produced
`[Nürnberg] Nürnberg: Dott Verstöße…` and `[Marseille] Marseille x Vianova - …` — two of
the five live alerts in the VIA-1924 set. The body then said it a third time. The card
carries the scope once, on its own line, as `Ausgelöst in Nürnberg` with no colon.

A null in the name reaches the inbox: `[Brussels] Daily None Fleet Size bill in detail in
€` shipped in the renders. The subject builder must not stringify a missing field.

**`List-Unsubscribe` + `List-Unsubscribe-Post`** on every copy that carries a link, so
one-click works from the client's own chrome. Operator copies carry neither, because
there is no link to offer.

## Blocks

| Block | Markup | Rules |
|---|---|---|
| Preheader | hidden `div`, first in `<body>` | The line the inbox shows after the subject. Without it clients scrape the eyebrow and every alert previews as "WARNUNG WURDE AUSGELÖST". |
| Gradient bar | `td.topbar` | 4px, first in the card. Outlook renders no gradient — the inline `background` declares the solid accent first, then the gradient, so Word falls back to the accent instead of a white gap. |
| Header | `td.header` | The lockup only, left, 122×32 on the page ground. **No org logo and no co-branding** — an alert is Vianova's machine speaking, not a document prepared for anyone. A second white lockup, hidden, swaps in under `prefers-color-scheme: dark`. |
| Masthead | `.eyebrow`, `.title`, `.scope`, `.count` | Eyebrow in the accent; title is the alert name with the scope stripped; scope line; then the count in semibold. |
| Table | `div.scroll > table.grid` | 10 rows, 6 columns. Numerals mono with `tabular-nums`, right-aligned; text left. Last row has no rule. |
| Overflow hint | `td.scroll__hint` | Hidden above 480px, shown below. See below. |
| Notes | `td.note` ×2 | "and N more in the attached CSV", then "Showing 6 of N columns". The second names the CSV as holding the geometry. |
| Totals box | `table.totals` | Only when the query returns a total. Accent label, 20px mono figure, period under it. |
| Message | `td.message` | The alert's own message field, when set. |
| Attachment | `td.attachment` | One line. Muted. |
| Sign-off | `td.signoff` | Greeting, then **Team Vianova** in semibold. One string per locale — see below. |
| Footer | `table.footer` | Outside the card. Unsubscribe row, support row, legal line. Rows are 44px tall. |

### The overflow hint

Six columns do not fit 640px, let alone 375px. `overflow-x: auto` carries it in iOS Mail
and the Gmail app; Outlook's Word engine ignores it and clips.

**There is no gradient fade over the cut edge.** An overlay inside a scrolling box needs
`position: absolute`, which no client honours, so the fade lands as a grey rectangle in
the middle of the table in exactly the clients that need the hint most. Words instead: a
phone-only line saying the table swipes, and the column count under it for everyone. Both
are plain table rows.

### Unsubscribe, three variants

The **button on the page is destructive red**; the **link in the e-mail footer stays
the accent**. Deliberate, and the split is the point: the footer link is navigation
among other links, and a red one there reads as a broken state sitting next to the
support link. The button is the moment the action happens.

The case against red, recorded because it is a real one and the decision may get
revisited: unsubscribing is reversible here — the kit ships an Undo state and a
re-subscribed state — so destructive colour promises an irreversibility that does
not exist; it is the page's only action and the recipient already asked for it by
clicking through; and making unsubscribe look dangerous is a recognised dark
pattern, which matters more than usual for a compliance product under CAN-SPAM and
GDPR/ePrivacy.

To revert: drop `class="btn--danger"` from state 1's button. The variant and the
three `--danger` properties can stay — nothing else uses them.

Every other action on these pages keeps the accent. Undo is `.btn--quiet` and
Support is a solid `.btn`, so the red marks one action and not "a button".

| Recipient | Footer row |
|---|---|
| Manages their own subscription | "…nicht mehr erhalten? **Abmelden**" → the token URL |
| Operator mailbox | "Um diese E-Mails abzubestellen, wenden Sie sich an **&lt;scope org&gt;**." No link — the city owns the list, not us |
| VIP preview | No row at all. The preview is not sent, so there is nothing to leave. The first build printed the literal string "Unsubscribe link" here. |

## Locale

One string per locale, and the strings are shared with other notification e-mails — so a
fix here changes their reference files too. Check before editing.

- **French puts a space before `: ; ? !`** (narrow no-break). The machine translation got
  `?` right and `:` wrong throughout — `Déclenché dans:`, `Montant total:`. This kit
  avoids the problem where it can: the scope line has no colon at all.
- **Thousands separators are locale-dependent.** `19038 €` shipped; fr and de both want
  `19 038 €`. The template shows the formatted form.
- **Dates** are `YYYY-MM-DD HH:MM` in the zone's own time inside the table, where they are
  data and sort. In prose — the totals period — they take the locale's format and an en
  dash.
- Known open: the Swedish sign-off is `Med vänlig hälsningar` with a byte-order mark, and
  should be `Med vänliga hälsningar`. English signs "Vianova team" against German's "Team
  Vianova"; pick one per locale and keep it.

## What the app has to change

1. **Inline `alert-email.css`** and substitute the theme hexes. Keep only the width query
   and the dark-mode block in `<style>`.
2. **Footer to Muted.** `#71717a` → `#52525b` on both link rows; `#a1a1aa` → `#52525b` on
   the legal line. This is the whole of the accessibility fix.
3. **Declare the colour scheme** (`color-scheme` + `supported-color-schemes` meta) and ship
   the dark-mode block. Without the declaration clients invert the e-mail themselves.
4. **Re-host the canonical lockup** at 122×32, plus the white variant for dark mode. Drop
   the 200×53 PNG with the baked ground.
5. **Add the preheader**, 1 line, from the count and the scope.
6. **Strip the scope from the title** when the alert name already starts with it, and stop
   stringifying nulls into the subject.
7. **44px rows** on the two footer links and on the unsubscribe button.
8. **Rebuild the unsubscribe pages** from `unsubscribe.html`. The first build shared
   nothing with the e-mail: Arial, `#DA2777`, the gray ramp. Add the support link to the
   expired-token state, which currently ends with nowhere to go. The unsubscribe button
   takes `--danger`, **not** the org accent and not `--accent-ink`, and keeps the same
   red in dark mode rather than the DS's `#ff6467`. The dark-mode hover still has to be
   restated after the generic one or the button turns teal on hover.

## Checking a change

**Run it:** serve the folder (`python3 -m http.server`) and open `template.html` at 640 and
375px wide, then `unsubscribe.html`. Opened over `file://`, the Google Fonts link still
works but the remote logos may not — serve it.

**Look for:**
- The gradient bar square across the card's top corners at 640, flat at 375.
- Six column headers present; the swipe hint appearing only under 480px.
- The footer legible against the stage — it is the thing that was broken.
- No sideways scroll on the page itself at 375px, only inside `.scroll`.
- In dark mode: the white lockup, a `#18181b` card, and the eyebrow at `#2dd4bf`.
- Tap the two footer links on a phone — 44px, not 18px.
- On the unsubscribe pages: state 1's button red with white type **in both schemes**,
  states 2 and 4 still accent. Hover each one in both schemes — the dark-mode danger
  hover is the rule most likely to be lost in a refactor.
- On the dark card, check the red button still reads as a button. It is the one place
  the kit trades shape contrast for type contrast, and 3.71:1 is not generous.

**Check the contrast** of any new accent against both white and `--accent-soft`, and of
any new neutral against **the stage**, not white. On white nearly everything passes; the
stage is where this kit's failures were.
