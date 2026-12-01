# Premium page header

Logo left, document reference right. Light and dark. Figma: `VN-Pager Premium / Page header / Light` 467:302, `/ Dark` 467:323.

```html
<div style="display:flex; flex-direction:column; gap:0">
  <div style="padding:14pt 18pt 14pt 36pt; background:var(--paper)">
    <div class="vnpx-header">
      <img src="…/vianova-logo.svg" alt="Vianova">
      <span class="vnpx-header-label vnp-eyebrow">Document type &middot; Subject</span>
    </div>
  </div>
  <div style="padding:14pt 18pt 14pt 36pt; background:var(--navy)">
    <div class="vnpx-header vnpx-header--dark">
      <img src="…/vianova-logo-white.svg" alt="Vianova">
      <span class="vnpx-header-label vnp-eyebrow">Document type &middot; Subject</span>
    </div>
  </div>
</div>
```

513.276 &times; 20pt, logo 64pt, label `Detail / Eyebrow`. Light uses `text/muted` and the full-colour lockup; dark uses `primary/tint` and the white one.

Pick by what is behind it, not by the page number. A dark panel that starts mid-page still takes the dark header.
