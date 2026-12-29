DRAFTED (needs review): Tier standard.

Sources opened: Agarwal et al., https://arxiv.org/pdf/2306.13649, pp. 3-6 (section 2 preliminaries, choice of divergence, section 4.1). Read from the PDF.

Figure: none. The spine asks for a table of per-outcome contributions, which is in the chapter.

Final edit: unslop and technical-writing passes done.

Checks: `checks/reverse-kl.py` verifies every table entry, the entropy split and both support conditions. `npm run check` passes. No browser pass.

Double-check:

- Page 3 says "reverse and forward KL results in mean and mode-seeking behavior", which read in order swaps the usual pairing and contradicts page 5. The chapter follows page 5.
- The note that reverse KL over a vocabulary needs no sampling at a fixed prefix is ours.

Source figure: `minillm-fig2.webp`, Gu et al., MiniLLM, Figure 2, from https://arxiv.org/abs/2306.08543. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).
