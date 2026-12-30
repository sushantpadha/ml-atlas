DRAFTED (needs Astra verification): Tier full, written at satellite length (about 1,800 words of prose without math, code, figures and hidden answers).

Sources checked against the saved texts in the main checkout's `.sources/` on 2026-12-30: Ba et al. (eq. 3, table 1, table 2, sections 3, 6.1 and 6.7), Wu and He (section 3.1, fig. 2, table 1), Zhu et al. (section 3, fig. 4, tables 1 and 7), Transformer section 3.1. PyTorch behaviour from the installed source.

Checks run: checks/layernorm.py passed, including the sample, the Jacobian and its spectrum for d = 2, 3, 7, the epsilon identity, the matrix example and the pre-LN scale and shift symmetry.

Checks not run: npm run check, npm run browser, page rendering.

Double-check:

- The radial-projection derivation of the Jacobian and the writer-scaling proposition are not from a published source. The pack records the proposition as its own.
- The sentence that most tests of competing explanations used batch normalisation on image classifiers comes from the pack, not from a source opened here.
- Links to batchnorm rely on that chapter stating the Jacobian and the effective step size.
- Both figures are credited quotation under arXiv's non-exclusive licence. Permission has not been obtained.
