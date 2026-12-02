# Premium stat card

A number with a literal graphic above it. Four tones. Figma: `VN-Pager Premium / Stat card` 468:631.

```html
<div style="display:flex; gap:10pt">
  <div class="vnpx-stat" style="width:121pt">
    <div class="vnpx-stat-graphic"><svg viewBox="0 0 85 40"><g fill="#112e57"><rect x="0" y="0" width="9" height="40"/><rect x="19" y="0" width="9" height="40"/><rect x="38" y="0" width="9" height="40"/><rect x="57" y="0" width="9" height="40"/><rect x="76" y="0" width="9" height="40"/></g></svg></div>
    <div class="vnpx-stat-text">
      <p class="vnpx-stat-value">00</p>
      <p class="vnpx-stat-caption vnp-caption">What this number counts, in a short phrase</p>
    </div>
  </div>
  <div class="vnpx-stat vnpx-stat--dots" style="width:121pt">
    <div class="vnpx-stat-graphic"><svg viewBox="0 0 95 48"><g fill="#1b787a"><circle cx="4" cy="4" r="3"/><circle cx="19" cy="4" r="3"/><circle cx="34" cy="4" r="3"/><circle cx="49" cy="4" r="3"/><circle cx="64" cy="4" r="3"/><circle cx="79" cy="4" r="3"/><circle cx="4" cy="19" r="3"/><circle cx="19" cy="19" r="3"/><circle cx="34" cy="19" r="3"/><circle cx="49" cy="19" r="3"/><circle cx="64" cy="19" r="3"/><circle cx="79" cy="19" r="3"/><circle cx="4" cy="34" r="3"/><circle cx="19" cy="34" r="3"/><circle cx="34" cy="34" r="3"/><circle cx="49" cy="34" r="3"/></g></svg></div>
    <div class="vnpx-stat-text">
      <p class="vnpx-stat-value">00</p>
      <p class="vnpx-stat-caption vnp-caption">What this number counts, in a short phrase</p>
    </div>
  </div>
  <div class="vnpx-stat vnpx-stat--squares" style="width:121pt">
    <div class="vnpx-stat-graphic"><svg viewBox="0 0 95 40"><g fill="#b45309"><rect x="0" y="0" width="7" height="7"/><rect x="11" y="0" width="7" height="7"/><rect x="22" y="0" width="7" height="7"/><rect x="33" y="0" width="7" height="7"/><rect x="44" y="0" width="7" height="7"/><rect x="0" y="11" width="7" height="7"/><rect x="11" y="11" width="7" height="7"/><rect x="22" y="11" width="7" height="7"/><rect x="33" y="11" width="7" height="7"/><rect x="0" y="22" width="7" height="7"/><rect x="11" y="22" width="7" height="7"/><rect x="22" y="22" width="7" height="7"/></g></svg></div>
    <div class="vnpx-stat-text">
      <p class="vnpx-stat-value">00</p>
      <p class="vnpx-stat-caption vnp-caption">What this number counts, in a short phrase</p>
    </div>
  </div>
  <div class="vnpx-stat vnpx-stat--inverse" style="width:121pt">
    <div class="vnpx-stat-graphic"><svg viewBox="0 0 97 46"><rect x="0" y="4" width="97" height="12" fill="#ffffff"/><rect x="0" y="30" width="62" height="12" fill="#fc0061"/></svg></div>
    <div class="vnpx-stat-text">
      <p class="vnpx-stat-value">00</p>
      <p class="vnpx-stat-caption vnp-caption">What this number counts, in a short phrase</p>
    </div>
  </div>
</div>
```

121pt wide, padding 12pt, radius 6pt, graphic band 48pt, text gap 3pt. Value `Display / Stat value`; caption `Detail / Caption` in `text/secondary`.

| Tone | Ground | Value | Graphic means |
|---|---|---|---|
| `--stripes` (default) | `primary/tint` | `primary/default` | A count of discrete things |
| `--dots` | `secondary/tint` | `secondary/default` | A population or a sample |
| `--squares` | `caveat/tint` | `caveat/default` | A set that is configured or partial |
| `--inverse` | `primary/default` | `text/on-primary` | Before and after, one bar each |

**Pick the tone from what the number counts, not from the page rhythm.** The graphic is literal: five stripes means five, sixteen dots means sixteen. Do not use it as decoration, and do not put four different tones in one row because it looks livelier.
