PASS: every remaining claim is supported or listed below as minor and unverified.

Checked (2026-12-30): Grinstead and Snell (PDF pp. 240, 250-252), Blitzstein and Hwang (PDF pp. 169-170, 180, 188, 433, 442, 444), Durrett (PDF pp. 35-41, 73, 213, 216-220, 480), Vapnik (PDF pp. 2-3), Shalev-Shwartz and Ben-David (PDF pp. 46, 48), Boyd and Vandenberghe (PDF p. 92), TinyCLIP (PDF p. 3, eqs. 1-3); theorems, counterexamples, tables and answers rederived; `checks/expectation.py` passes.

Fixed: dominated convergence lacked X_n -> X; the mode always exists for a discrete law; conditions on the independence rule, batch unbiasedness and the general conditional expectation; Pascal's example stated concretely; Cauchy claim now cited.

Removed: "Statistical decision theory had used expected loss before" (untraced).

Unverified (minor): Jensen's 1906 paper (through Boyd and Vandenberghe); median and mode table rows are standard and uncited; CLIP Figure 3 and Durrett Figure 1.6 not reopened as images; reuse terms of the textbook and TinyCLIP figures.

Not run: `npm run check`, browser.

Where to look: "Where linearity stops", the summary table.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. Two titles now name their content. No claims changed.

Figure audit (#5, 2026-12-31): 4 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission). See `docs/figure-audit.md`.

Figure audit update (#5, Batch 1): replaced `expectation/jensen.webp` with original computed `jensen.svg` (`checks/figures_part0.py`).

Figure audit update (#5, Batch 2): replaced `expectation/grouping.webp` and `expectation/linearity-table.webp` with original illustrative diagrams `grouping.svg` and `linearity-table.svg` (`checks/figures_part0.py`).

Figure audit update (#5, Batch 3): replaced `expectation/tinyclip-batch.webp` with original schematic diagram `tinyclip-batch.svg` (`checks/figures_part0_batch3.py`).
