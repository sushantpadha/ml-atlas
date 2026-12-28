DRAFTED (needs review): Tier full.

Sources opened: CPC (arXiv 1807.03748) pp. 3-4, section 2.3, equations 4-5. MoCo (arXiv 1911.05722) p. 2, equation 1. Both read from the PDF.

Figure: `posterior.svg` is our own, computed by `checks/infonce.py`.

The original SVG uses no third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/infonce.py` enumerates the Bayes rule on a 4-symbol example and tests that random score tables do no better. `npm run check` passes.

Double-check:

- K counts all candidates here and only negatives in the MoCo chapter. Both say so.
