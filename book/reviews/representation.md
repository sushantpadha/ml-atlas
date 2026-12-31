PASS. Verified SimCLR section 4.2 and Table 3, including the distinction between changing the head and probing different layers. Re-derived both variances under conditionally independent views and explained why rescaling defeats the raw gap.

Sources opened: SimCLR (arXiv 2002.05709) pp. 2-3 section 2 and evaluation protocol, p. 6 Figure 8, section 4.2 and Table 3, read from the PDF.

Figure: `pairing.svg` is our own, computed by `checks/representation.py` (no third-party licence).

Final edit: unslop and technical-writing passes done. Removed mid-sentence colons and figurative verbs.

Checks: `checks/representation.py` (rerun with `--figures` to regenerate) and `npm run check` pass.

Source figures added:
- `simclr-fig8-heads.webp`: SimCLR Figure 8, Chen et al., https://arxiv.org/pdf/2002.05709. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added the Siamese-network and Hadsell et al. (2006) origins, checked in the source texts, and an audio question. Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Replaced `representation/simclr-fig8-heads.webp` with original schematic SVG (`representation/simclr-fig8-heads.svg`); old `.webp` moved to Trash.
