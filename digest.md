# Vianova Brandbook — token digest

> **GENERATED** by `scripts/digest.ts` — do not edit by hand. Regenerate with `pnpm digest`.

| | |
|---|---|
| Figma file | `rBgYzyWoDFPc76K0mpuDaP` (name not readable via the Plugin API) |
| Captured | 2026-11-24 |
| Figma version | `UNVERIFIED` |
| Capture sha256 | `976f212a370f6a92…` |
| DS reference | digest 2026-09-29, repo `2eefc71` |

Three tiers, never skipping: **primitive → semantic**, with every semantic role aliasing a
primitive inside the Figma file. Roles marked *shared* are restated from the Vianova DS
because cross-file aliasing needs Organization/Enterprise and this team is on Professional;
`test/shared-values.test.ts` pins them.

## Colour

| Role | Value | Aliases | Shared | Contrast on paper |
|---|---|---|---|---|
| `primary/default` | `#112e57` | `navy/900` | — | 13.53 AA |
| `text/heading` | `#111827` | `gray/900` | — | 17.74 AA |
| `text/secondary` | `#4b5563` | `gray/600` | — | 7.56 AA |
| `text/muted` | `#6b7280` | `gray/500` | — | 4.83 AA |
| `text/body` | `#111827` | `gray/900` | — | 17.74 AA |
| `border/default` | `#e5e7eb` | `gray/200` | — | _surface — not text_ |
| `surface/page` | `#ffffff` | `neutral/white` | DS `background` | _surface — not text_ |
| `primary/tint` | `#eef7ff` | `navy/tint` | — | _surface — not text_ |
| `surface/raised` | `#f9fafb` | `gray/50` | — | _surface — not text_ |
| `text/on-primary` | `#ffffff` | `neutral/white` | DS `background` | — |
| `secondary/default` | `#1b787a` | `teal-artefact/700` | — | 5.23 AA |
| `secondary/tint` | `#e7fafa` | `teal-artefact/tint` | — | _surface — not text_ |
| `tertiary/default` | `#fc0061` | `brand/red-pink` | — | 3.95 AA-large — display only |
| `tertiary/tint` | `#fff1f2` | `red-pink/tint` | — | _surface — not text_ |
| `caveat/default` | `#b45309` | `amber/700` | — | 5.02 AA |
| `caveat/tint` | `#fff2ea` | `amber/tint` | — | _surface — not text_ |
| `brand/1` | `#fc0061` | `brand/red-pink` | — | _surface — not text_ |
| `brand/2` | `#ba00c7` | `brand/magenta` | — | _surface — not text_ |
| `brand/3` | `#6000f3` | `brand/violet` | — | _surface — not text_ |
| `brand/4` | `#004bd9` | `brand/blue` | — | _surface — not text_ |
| `brand/5` | `#00dc96` | `brand/teal` | — | _surface — not text_ |
| `cool/1` | `#004bd9` | `brand/blue` | — | _surface — not text_ |
| `cool/2` | `#00dc96` | `brand/teal` | — | _surface — not text_ |
| `hot/1` | `#fc0061` | `brand/red-pink` | — | _surface — not text_ |
| `hot/2` | `#1804e4` | `gradient-hot/end` | — | _surface — not text_ |
| `existing/surface` | `#e7fafa` | `teal-artefact/tint` | — | _surface — not text_ |
| `existing/text` | `#1b787a` | `teal-artefact/700` | — | 5.23 AA |
| `included/surface` | `#eef7ff` | `navy/tint` | — | _surface — not text_ |
| `included/text` | `#112e57` | `navy/900` | — | 13.53 AA |
| `configured/surface` | `#fff2ea` | `amber/tint` | — | _surface — not text_ |
| `configured/text` | `#b45309` | `amber/700` | — | 5.02 AA |
| `proposed/surface` | `#f9fafb` | `gray/50` | — | _surface — not text_ |
| `proposed/text` | `#4b5563` | `gray/600` | — | 7.56 AA |

## Shared with the product Vianova DS

Still bound: **2** role(s). Restated, not aliased —
cross-file aliasing needs Organization/Enterprise and this team is on Professional.

| Artefact role | DS role | Value |
|---|---|---|
| `surface/page` | `background` | `#ffffff` |
| `text/on-primary` | `background` | `#ffffff` |

**Severed 2026-10-08** — the artefact palette realigned to vianova.io, not the product DS.

| Was | DS value | Is now | New value |
|---|---|---|---|
| Artefact / Paper/rule -> DS primary | `#0f766e` | `primary/default` | `#112e57` |
| Artefact / Data/data-current -> DS primary | `#0f766e` | `secondary/default` | `#1b787a` |
| Artefact / Paper/ink -> DS foreground | `#09090b` | `text/heading` | `#111827` |
| Artefact / Paper/muted -> DS muted-foreground | `#52525b` | `text/secondary` | `#4b5563` |
| Artefact / Paper/line -> DS border | `#e4e4e7` | `border/default` | `#e5e7eb` |

## Brand colours, paper hues and gradients — Vianova DS is canonical

Restated from the [DS foundations page](https://vianova-io.github.io/vianova-ds/foundations/#brand-colours). When the two disagree, the DS page wins and Figma is changed to match. `test/shared-values.test.ts` pins every row.

| DS | Value | Brandbook variable |
|---|---|---|
| `--brand-red-pink` | `#fc0061` | `brand/red-pink` |
| `--brand-magenta` | `#ba00c7` | `brand/magenta` |
| `--brand-violet` | `#6000f3` | `brand/violet` |
| `--brand-blue` | `#004bd9` | `brand/blue` |
| `--brand-teal` | `#00dc96` | `brand/teal` |
| Navy | `#112e57` | `primary/default` |
| Navy tint | `#eef7ff` | `primary/tint` |
| Teal | `#1b787a` | `secondary/default` |
| Teal tint | `#e7fafa` | `secondary/tint` |
| Red-pink | `#fc0061` | `tertiary/default` |
| Red-pink tint | `#fff1f2` | `tertiary/tint` |
| Amber | `#b45309` | `caveat/default` |
| Amber tint | `#fff2ea` | `caveat/tint` |
| gradient/brand | `#fc0061` → `#ba00c7` → `#6000f3` → `#004bd9` → `#00dc96` | `brand/*` |
| gradient/cool | `#004bd9` → `#00dc96` | `cool/*` |
| gradient/hot | `#fc0061` → `#1804e4` | `hot/*` |

## Geometry

| Token | Value | Scopes |
|---|---|---|
| `page-width` | 595.276pt | WIDTH_HEIGHT |
| `page-height` | 841.89pt | WIDTH_HEIGHT |
| `safe-edge` | 14pt | GAP |
| `margin` | 36pt | GAP |
| `content-width` | 513.276pt | WIDTH_HEIGHT |
| `column-width` | 246.638pt | WIDTH_HEIGHT |
| `column-gap` | 20pt | GAP |
| `header-height` | 24pt | WIDTH_HEIGHT |
| `card-bar` | 3pt | WIDTH_HEIGHT |
| `hairline` | 0.75pt | STROKE_FLOAT |
| `margin-doc` | 54pt | GAP |
| `content-doc` | 487.276pt | WIDTH_HEIGHT |
| `baseline` | 15pt | GAP |
| `badge` | 24pt | WIDTH_HEIGHT |
| `topbar` | 3pt | WIDTH_HEIGHT |
| `accent-rule` | 60pt | WIDTH_HEIGHT |

## Type

| Token | Value | Scopes |
|---|---|---|
| `text-eyebrow` | 6.5pt | FONT_SIZE |
| `text-caption` | 7.5pt | FONT_SIZE |
| `text-body` | 9pt | FONT_SIZE |
| `text-lede` | 11pt | FONT_SIZE |
| `text-subhead` | 13pt | FONT_SIZE |
| `display-value` | 25.5pt | FONT_SIZE |
| `display-title` | 36pt | FONT_SIZE |
| `display-xl` | 51pt | FONT_SIZE |
| `display-hero` | 72pt | FONT_SIZE |
| `text-body-dense` | 8.5pt | FONT_SIZE |
| `text-table` | 8pt | FONT_SIZE |

## Font

| Token | Value | Scopes |
|---|---|---|
| `family-print` | Poppins | FONT_FAMILY |
| `weight-light` | Light | FONT_STYLE |
| `weight-regular` | Regular | FONT_STYLE |
| `weight-semibold` | SemiBold | FONT_STYLE |
| `weight-bold` | Bold | FONT_STYLE |
