DRAFTED (needs verification): graph tier `full`, written as a short page as the pack directs.

Steps 1 and 3 of `docs/briefs/write.md`. The light style review (step 2) was not run.

Sources read on 2026-12-30: Bishop pp. 226-230 (PDF text), Murphy sections 13.2.1, 13.2.2 and 13.2.5 (PDF text), Goodfellow, Bengio and Courville section 6.1 (text extracted from the authors' web page).

Checks run: `checks/mlp.py` passed.

Checks not run: `npm run check`, `npm run browser`. The figure `public/figures/mlp/xor-features.webp` belongs to another session and was not opened, so its match with the alt text and caption is unchecked. `npm run check` fails until the file is committed.

Proved in the chapter (ours):

- Mean squared error of an affine fit to XOR is at least 1/4, from the mixed difference and Cauchy-Schwarz.
- A thresholded affine readout cannot compute XOR.
- A polynomial activation of degree r with L hidden layers gives degree at most r^L, so uniform approximation fails for a function such as exp(x_1).

Not opened: Minsky and Papert 1969, Cybenko 1989, Hornik, Stinchcombe and White 1989, Hornik 1991. They are cited through Bishop or Murphy.
