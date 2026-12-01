# Premium footer

Disclosure, author, copyright and folio, on the closing page. Figma: `VN-Pager Premium / Footer` 470:431.

```html
<div class="vnpx-footer">
  <p class="vnpx-footer-disclosure vnp-caption">A short disclosure or source note for the page, where one is needed.</p>
  <div class="vnpx-footer-credits">
    <p class="vnpx-footer-author vnp-caption"><b>Author Name</b>, Role, Vianova</p>
    <p class="vnpx-footer-copyright vnp-caption">&copy; Vianova &middot; Proprietary and Confidential &middot; Month 2026</p>
    <p class="vnpx-footer-folio vnp-eyebrow">03&nbsp;&nbsp;/&nbsp;&nbsp;03</p>
  </div>
</div>
```

0.75pt `border/default` above, 10pt of padding, gap 28pt. Disclosure 250pt `Detail / Caption` in `text/secondary`; author with the name in `Detail / Caption strong`; copyright and folio in `text/muted`.

Closing page only. Every other page carries the plain folio instead.
