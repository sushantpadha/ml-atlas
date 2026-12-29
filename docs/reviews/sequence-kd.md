DRAFTED (needs review): Tier standard.

Sources opened: Kim and Rush, https://arxiv.org/pdf/1606.07947, pp. 3-4 (sections 3.1-3.2, Eq. 3) and p. 7 (Table 1). Read from the PDF.

Figure: `tree.svg` is ours, computed by `checks/sequence-kd.py`. Original artwork, no third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/sequence-kd.py` verifies the tree, beam widths 1 and 2, the entropy split and the prefix regrouping of the expected NLL. `npm run check` passes. No browser pass.

Double-check:

- The paper writes q for the teacher and p for the student. The chapter swaps them.
- Table 1's 1.3% is for the teacher's greedy output (beam 1). The text calls it that.
- The paper's section 3.2 names its pairs German to English while Table 1 says English to German. The chapter follows Table 1.
- The spine lists the ledger source `seqkd`, which `src/sources.json` does not have yet.

Source figure: `fig1-levels.webp`, Figure 1, first two panels, stacked, from https://arxiv.org/abs/1606.07947. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).
