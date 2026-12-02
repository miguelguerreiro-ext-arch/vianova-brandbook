# Evidence row

One measured row: a label, a quantity drawn literally, and the figure. Figma: `VN-Pager Premium / Evidence row` 468:665.

```html
<div style="display:flex; flex-direction:column; gap:3pt; width:247pt">
  <div class="vnpx-ev-row">
    <span class="vnpx-ev-label vnp-caption">Braking events</span>
    <span class="vnpx-ev-dots"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>
    <span class="vnpx-ev-value vnp-caption">24</span>
  </div>
  <div class="vnpx-ev-row">
    <span class="vnpx-ev-label vnp-caption">Collisions</span>
    <span class="vnpx-ev-bar"></span>
    <span class="vnpx-ev-value vnp-caption">~5 years</span>
  </div>
</div>
```

Label 78pt `Detail / Caption` in `text/secondary`; value 36pt `Detail / Caption strong` in `text/heading`; the measure fills between them, gap 7pt.

Two types. **Dots** are countable &mdash; 3.4pt each, `primary/default`, one per thing, so delete the dots you do not need rather than resizing them. **Bar** is a proportion: a 4.8pt gradient track; move the stop to show how much. A dot row whose count does not match its value is worse than no graphic.
