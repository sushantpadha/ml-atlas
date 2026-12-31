PASS. Shortened the table header to fit at 390 px and limited the gradient comparison to one step on the logits. Corrected the reverse KL of the narrow student to 0.623 (0.623486). Recomputed the other table entries, the entropy split and both support conditions. Added the logit gradients of both divergences, checked by autograd, and a reason why a small student has to choose. Compared the MiniLLM and GKD statements with the PDFs. Page 3 of GKD pairs mean- and mode-seeking with the wrong directions, and the chapter follows its page 5 and Figure 4.

Sources opened: Agarwal et al., https://arxiv.org/pdf/2306.13649, pp. 3-6 (section 2 preliminaries, choice of divergence, section 4.1). Read from the PDF.

The table gives each token's contribution to both divergences. The MiniLLM figure shows how each fits a single Gaussian to a distribution with three peaks.

Checks: `checks/reverse-kl.py` verifies every table entry, the entropy split and both support conditions. `npm run check` passes. The browser checks passed at 390 and 1440 px in both themes.

Source figure: `minillm-fig2.webp`, Gu et al., MiniLLM, Figure 2, from https://arxiv.org/abs/2306.08543. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `minillm-fig2.webp` -> `minillm-fig2.svg` (Original illustrative plot of forward KL (mean-seeking) vs reverse KL (mode-seeking) on a 3-component Gaussian mixture.) No third-party artwork remains for these figures.
