DRAFTED (needs review): Tier full.

Sources opened: SimCLR (arXiv 2002.05709) pp. 2-3 section 2 and evaluation protocol, p. 6 Figure 8, section 4.2 and Table 3, read from the PDF.

Figure: `pairing.svg` is our own, computed by `checks/representation.py` (no third-party licence).

Final edit: unslop and technical-writing passes done. Removed mid-sentence colons and figurative verbs.

Checks: `checks/representation.py` (rerun with `--figures` to regenerate) and `npm run check` pass. No browser pass.

Double-check:

- The "more than 10 points" and "3 points" figures are the paper's text for Figure 8, not read off the bars.
- The distance identity assumes two independent augmentations from one distribution.
