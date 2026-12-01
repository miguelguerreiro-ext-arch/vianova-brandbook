# Spec row

A product or data row: name, scope and cadence, then what it tells you. Figma: `VN-Pager / Spec row` 237:251.

```html
<div>
  <div class="vnp-spec-row">
    <span class="vnp-body">Item name</span>
    <span class="vnp-body">Scope &middot; Cadence</span>
    <span class="vnp-body">What it tells you, in one or two sentences of plain description.</span>
  </div>
  <div class="vnp-spec-row">
    <span class="vnp-body">Second item</span>
    <span class="vnp-body">City &middot; Monthly</span>
    <span class="vnp-body">What it tells you, in one or two sentences of plain description.</span>
  </div>
</div>
```

Columns 130pt / 100pt / fill, gap 12pt. Name `Body / Default` in `text/heading`; scope in `text/muted`; description in `text/secondary`. All three are `Body / Default` &mdash; the colour separates them, not the size.
