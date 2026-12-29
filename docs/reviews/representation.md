DRAFTED (needs review): Tier full.

Sources opened: SimCLR (arXiv 2002.05709) pp. 2-3 section 2 and evaluation protocol, p. 6 Figure 8, section 4.2 and Table 3, read from the PDF.

Figure: `pairing.svg` is our own, computed by `checks/representation.py` (no third-party licence).

Final edit: unslop and technical-writing passes done. Removed mid-sentence colons and figurative verbs.

Checks: `checks/representation.py` (rerun with `--figures` to regenerate) and `npm run check` pass.

Double-check:

- The "more than 10 points" and "3 points" figures are the paper's text for Figure 8, not read off the bars.
- The distance identity assumes two independent augmentations from one distribution.

Source figures added:
- `simclr-fig8-heads.webp`: SimCLR Figure 8, Chen et al., https://arxiv.org/pdf/2002.05709. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
