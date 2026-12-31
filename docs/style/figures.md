# Figures

- Check the licence before reusing a figure in the public book. Credit the source and record the evidence in the [figure audit](../figure-audit.md).
- Use the original diagram when it shows an architecture, mechanism or result better than ours would. A `full` chapter has at least one, unless no source has a suitable one. Draw our own for computed examples and for ideas no source draws well, and plot only computed data.
- Give each figure one idea, discuss it in the text and map its notation to ours. The caption says what to see and credits the authors, figure number and link. Write alt text that describes the content. Make a figure interactive only when moving something teaches the idea.
- Color inline SVG with `var(--ink)`, `var(--line)` and `var(--link)`. Teal, `var(--accent)`, belongs to the TinyCLIP tour.
- A pack has four to six source figures. Crop each into `public/figures/<id>/` as `.webp`, under 300 KB and legible at 390 px.
- `src/figures/` holds the interactive figures, such as `src/figures/Projection.tsx`. A chapter imports them above its abstract.
