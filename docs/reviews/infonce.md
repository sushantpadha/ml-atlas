PASS. CPC equations 4 and 5 count all K slots here. MoCo equation 1 and our MoCo chapter count K negatives. Checked the posterior by cancelling the shared product, the three-way gradient and the uniform baseline. Used "negatives" throughout and distinguished score updates from encoder updates. Derived the information bound from the list mixture and checked its KL gap by enumeration. A valid negative still incurs a penalty on that draw.

Sources opened: CPC (arXiv 1807.03748) pp. 3-4, section 2.3, equations 4-5. MoCo (arXiv 1911.05722) p. 2, equation 1. Both read from the PDF.

Figure: `posterior.svg` is our own, computed by `checks/infonce.py`.

The original SVG uses no third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/infonce.py` enumerates the Bayes rule on a 4-symbol example and tests that random score tables do no better. `npm run check` passes.
