# Pull quote

One sentence in the speaker's words, against a 2pt accent rule. Figma: `VN-Pager / Pull quote` 217:474.

```html
<figure class="vnp-quote">
  <div class="vnp-quote-body">
    <p class="vnp-quote-text">&ldquo;One sentence of quotation, short enough to read in a glance and strong enough to be worth the room.&rdquo;</p>
    <figcaption class="vnp-quote-attr vnp-caption">Name &middot; Role, Organisation &middot; Source, 2026</figcaption>
  </div>
</figure>
```

Rule 2pt `primary/default`, full height, 12pt from the text. Quote is `Body / Quote` (Poppins **Medium Italic** 13/18) in `text/heading`; the attribution is `Detail / Caption` in `text/secondary`, gap 6pt.

`Body / Quote` is the only style in the system that uses Poppins Medium and the only one set in italic. Medium is not among the four weights shipped in `fonts/`, so load it where you render this, or the browser will synthesise it and the quote will sit heavier than the master.
