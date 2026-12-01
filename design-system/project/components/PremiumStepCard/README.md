# Step card

A small screen with a number, title and one line. Three across. Figma: `VN-Pager Premium / Step card` 470:425.

```html
<div style="display:flex; gap:16pt">
  <div class="vnpx-step" style="width:160pt">
    <img src="photo.jpg" alt="">
    <div class="vnpx-step-caption">
      <span class="vnpx-step-number vnp-eyebrow">01</span>
      <p class="vnpx-step-title vnp-strong">Step title</p>
      <p class="vnpx-step-desc vnp-caption">One sentence on what this screen shows.</p>
    </div>
  </div>
  <div class="vnpx-step" style="width:160pt">
    <img src="photo.jpg" alt="">
    <div class="vnpx-step-caption">
      <span class="vnpx-step-number vnp-eyebrow">02</span>
      <p class="vnpx-step-title vnp-strong">Step title</p>
      <p class="vnpx-step-desc vnp-caption">One sentence on what this screen shows.</p>
    </div>
  </div>
  <div class="vnpx-step" style="width:160pt">
    <img src="photo.jpg" alt="">
    <div class="vnpx-step-caption">
      <span class="vnpx-step-number vnp-eyebrow">03</span>
      <p class="vnpx-step-title vnp-strong">Step title</p>
      <p class="vnpx-step-desc vnp-caption">One sentence on what this screen shows.</p>
    </div>
  </div>
</div>
```

160.4pt wide, screen 0.75pt `border/default` radius 4pt, caption 10pt below, gap 3pt. Number `Detail / Eyebrow` in `secondary/default`; title `Body / Strong` in `text/heading`; description `Detail / Caption` in `text/secondary`.

Three across the measure. Two looks unfinished and four will not hold a legible screen.
