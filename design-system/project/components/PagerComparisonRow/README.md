# Comparison row

Before and after, three columns. Stack to build the table. Figma: `VN-Pager / Comparison row` 237:247.

```html
<div>
  <div class="vnp-comp-row">
    <span class="vnp-cell-strong">&nbsp;</span>
    <span class="vnp-eyebrow">Today</span>
    <span class="vnp-eyebrow">With Vianova</span>
  </div>
  <div class="vnp-comp-row">
    <span class="vnp-cell-strong">Upfront investment</span>
    <span class="vnp-body">EUR 100&ndash;185k for a build, plus on-prem servers</span>
    <span class="vnp-cell-strong">None. No capex, no build</span>
  </div>
  <div class="vnp-comp-row">
    <span class="vnp-cell-strong">Time to first insight</span>
    <span class="vnp-body">Six to nine months of integration</span>
    <span class="vnp-cell-strong">Days</span>
  </div>
</div>
```

Columns 100pt / 195pt / fill, gap 12pt, padding 2pt vertical. Dimension `Table / Cell strong` in `text/muted`; today `Body / Default` in `text/secondary`; with-Vianova `Table / Cell strong` in `text/heading`.

The weight does the comparing: the right column is the only one set strong in ink. Do not add ticks, crosses or colour to make the point again.
