# Study block

A numbered study: heading, location, prose, and the evidence strip under it. Figma: `VN-Pager Premium / Study block` 469:422.

```html
<div class="vnpx-study" style="width:247pt">
  <div class="vnpx-study-head">
    <div class="vnpx-study-title-row">
      <span class="vnp-badge">1</span>
      <span class="vnpx-screen-cap-heading vnp-subhead">Understand a collision</span>
    </div>
    <p class="vnpx-study-location vnp-eyebrow">Avenue des Fr&egrave;res-Lumi&egrave;re, Lyon 8e</p>
  </div>
  <p class="vnpx-study-body vnp-body">Four or five sentences on what was asked, what the data showed and what the team did next. Plain description, no adjectives, and every figure in it appears in the strip below.</p>
  <div class="vnpx-study-evidence">
    <p class="vnpx-study-evidence-title vnp-eyebrow">What the graphic measures</p>
    <div class="vnpx-study-rows">
      <div class="vnpx-ev-row">
        <span class="vnpx-ev-label vnp-caption">Braking events</span>
        <span class="vnpx-ev-dots"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>
        <span class="vnpx-ev-value vnp-caption">12</span>
      </div>
    </div>
  </div>
</div>
```

One column, 246.638pt. Badge and `Heading / Subsection` on a row, location `Detail / Eyebrow` in `text/muted` indented 25pt to clear the badge, body `Body / Default` in `text/body`. The strip is divided by a 0.75pt `border/default` rule, 9pt above, and titled in `text/muted`.

**Place studies in pairs and set both to the same height**, so the two evidence strips line up across the gutter. They are the thing the eye compares; a 6pt offset reads as sloppiness.
