# Stat tile

A number, what it counts, and where it came from. Figma: `VN-Pager / Stat tile` 237:270.

```html
<div style="display:flex; gap:12pt">
  <div class="vnp-stat" style="width:163pt">
    <p class="vnp-stat-value">00</p>
    <p class="vnp-stat-label vnp-caption">What this number counts, in a short phrase</p>
    <p class="vnp-stat-source vnp-source">Source &middot; where this comes from</p>
  </div>
  <div class="vnp-stat vnp-stat--highlight" style="width:163pt">
    <p class="vnp-stat-value">00</p>
    <p class="vnp-stat-label vnp-caption">What this number counts, in a short phrase</p>
    <p class="vnp-stat-source vnp-source">Source &middot; where this comes from</p>
  </div>
</div>
```

Padding 12 / 13pt, radius 6pt, 0.75pt `border/default` on `surface/page`. Value `Display / Stat value` (Poppins Bold 25.5/28) in `primary/default`; label `Detail / Caption` in `text/secondary`; source `Detail / Source` in `text/muted`, gaps 3pt.

`.vnp-stat--highlight` tones the card to `secondary/tint` with a `secondary/default` border. One highlighted tile per row at most, and only when one figure is the point of the row. Every tile carries a source; a number without one does not go on the page.
