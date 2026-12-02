# Photo hero

The full-bleed opening image, 236pt, carrying the logo and the title. Figma: `VN-Pager Premium / Photo hero` 467:276.

```html
<div class="vnpx-hero">
  <img class="vnpx-hero-photo" src="photo.jpg" alt="">
  <div class="vnpx-hero-overlay"></div>
  <img class="vnpx-hero-logo" src="…/vianova-logo-white.svg" alt="Vianova">
  <div class="vnpx-hero-title-block">
    <p class="vnpx-hero-eyebrow vnp-eyebrow">Document type &middot; Subject</p>
    <h1 class="vnpx-hero-title">A headline that says what the customer did</h1>
  </div>
</div>
```

Full bleed, 595.276 &times; 236pt, padding 30 / 46 / 34 / 36pt. Eyebrow `Detail / Eyebrow` in `primary/tint`; title `Display / Section title` in `text/on-primary`, block 262pt wide, gap 12pt. Logo 64pt, the white lockup.

**Replace the photograph; keep the overlay.** The gradient is what makes white type legible, and it is tuned to the navy. Without it the title fails contrast over any bright part of the image, and nothing in the file will warn you.
