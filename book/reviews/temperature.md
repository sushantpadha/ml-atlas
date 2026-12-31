PASS. Verified SimCLR Table 5 against the four normalised rows and the 100-epoch default, CLIP section 2.5 and Wang and Liu Figure 3. Checked the probability ceiling, both gradient limits and the ratio of two negative derivatives. The two plots distinguish total magnitude from allocation.

Sources opened: SimCLR pp. 2 and 7 (equation 1, Table 5). CLIP (arXiv 2103.00020) p. 5, section 2.5. Read from the PDF.

Figure: `gradient-norm.svg` is our own, computed by `checks/temperature.py`.

The original SVG uses no third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/temperature.py` compares the gradient formula with autograd and tests both limits. `npm run check` passes.

Source figures:

- `ratio.webp`: Wang and Liu, Figure 3, https://arxiv.org/abs/2012.09740. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added a question on reported scales. Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Replaced `temperature/ratio.webp` with original schematic SVG (`temperature/ratio.svg`); old `.webp` moved to Trash.
