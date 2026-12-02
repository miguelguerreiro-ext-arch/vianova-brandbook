# Pager section header

A numbered or icon badge, a tracked label, and the sub-headline under it. Figma: `VN-Pager / Section header` 332:262.

```html
<div class="vnp-section">
  <div class="vnp-section-row">
    <span class="vnp-badge">1</span>
    <span class="vnp-section-label vnp-eyebrow">Section label</span>
  </div>
  <h3 class="vnp-section-title vnp-subhead">Bold sub-headline sits here</h3>
</div>
```

Badge 18pt, `primary/default`, the digit `Poppins SemiBold 9/9` in `text/on-primary`. Label is `Detail / Eyebrow` in `primary/default`; the sub-headline is `Heading / Subsection` in `text/heading`. Row gap 7pt, stack gap 4pt.

The badge takes a number or a Lucide icon, never both. An icon goes in at 10pt and must be white: swap only from `Icon on-accent / *`, whose strokes are already bound to `text/on-primary`. A glyph pulled from the main 2,134-icon set keeps its dark stroke and disappears into the navy.
