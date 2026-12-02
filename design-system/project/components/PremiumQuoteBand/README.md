# Quote band

The full-bleed quote over a photograph, at the foot of a page. Carries the folio. Figma: `VN-Pager Premium / Quote band` 470:404.

```html
<div class="vnpx-qband">
  <img class="vnpx-qband-photo" src="photo.jpg" alt="">
  <div class="vnpx-qband-overlay"></div>
  <span class="vnpx-qband-mark">&ldquo;</span>
  <div class="vnpx-qband-quote">
    <p class="vnpx-qband-text">Two to four sentences in the speaker&rsquo;s own words, kept as they said them, about something they did rather than about the product.</p>
    <div class="vnpx-qband-attr-row">
      <span class="vnpx-qband-attr vnp-caption">Role, Organisation &middot; On the subject of the quotation</span>
      <span class="vnpx-qband-folio vnp-eyebrow">02&nbsp;&nbsp;/&nbsp;&nbsp;03</span>
    </div>
  </div>
</div>
```

Full bleed, 595.276pt wide, 120pt minimum, padding 32 / 46 / 26 / 36pt. Mark is Poppins Bold 76/62 in `tertiary/default` &mdash; the one place red-pink appears in a Premium document, and it qualifies as display. Quote 13/18 italic in `text/on-primary`; attribution and folio in `primary/tint`.

Keep the overlay, as on the hero. One band per document, at the foot of a page, never mid-column.
