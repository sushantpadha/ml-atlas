PASS. Recomputed the tree, both beams, the entropy split and the prefix decomposition, and compared Table 1 and sections 3.1 to 3.3 with the PDF. The exchange of sum and expectation now states nonnegativity. The chapter now compares the mode with a sampled string, which is unbiased, and says that the word-level student also trains on the data. The paper writes q for the teacher and p for the student; the chapter swaps them. Section 3.2 calls the 1.3% figure German to English, Table 1 lists it under English to German, and the chapter follows Table 1.

Sources opened: Kim and Rush, https://arxiv.org/pdf/1606.07947, pp. 3-4 (sections 3.1-3.2, Eq. 3) and p. 7 (Table 1). Read from the PDF.

Figure: `tree.svg` is ours, computed by `checks/sequence-kd.py`. Original artwork, no third-party licence.

Checks: `checks/sequence-kd.py` verifies the tree, beam widths 1 and 2, the entropy split and the prefix regrouping of the expected NLL. `npm run check` passes. The browser checks passed at 390 and 1440 px in both themes.

Source figure: `fig1-levels.webp`, Figure 1, first two panels, stacked, from https://arxiv.org/abs/1606.07947. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `fig1-levels.webp` -> `fig1-levels.svg` (Original schematic adapted from Kim and Rush (2016), Figure 1.) No third-party artwork remains for these figures.
