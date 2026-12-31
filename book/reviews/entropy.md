PASS

Checked: the additivity argument, extremes and equality cases, chain rule, conditioning, concavity, the entropy rate and every number on the page (`checks/entropy.py` passes, and the page's sample is verbatim in it). Opened the Hartley, Shannon 1948 and 1951, Csiszar, Paninski, Polyanskiy and Wu and TinyCLIP supplement passages behind the cited claims.

Fixed: Shannon's bounds of 3.19 to 4.03 bits with no preceding letters come from letter-frequency tables, not from human guesses, and all the bounds were computed after smoothing. Added the missing unit on the binary entropy in the message example and the dataset (LAION-400M) for the batch of 32,768. The core statement now says that joint uncertainty is a sum of conditional uncertainties.

Added claims: none beyond those corrections. Added to the check script: the mean plug-in estimate of 8.6 bits in Paninski's figure 1.

Unverified, minor: the MacKay equation and Bishop section are confirmed only through the pack (MacKay 2.34 by search); Murphy's figure and the remark that three variables can give a negative region likewise. Figure reuse permissions and the 390 px layout were not checked.

Where to look: the Shannon paragraph in the sequences section.

Shared entries: none. Sources, the source list and the revision entry are already in the tree.

Strict review for issue #9 (2026-12-30): read in full. Murphy figure 6.4 (CC BY-NC-ND, cropped) is replaced by our own drawing of the same identities.

Figure audit (#5, 2026-12-31): 3 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission); 2 unreferenced `.webp` file(s) in `public/figures/entropy/` (`mackay-surprisal-entropy.webp`, `shannon51-english-bounds.webp`). See `docs/figure-audit.md`.

Figure audit update (#5, Batch 1): replaced `entropy/shannon-binary-entropy.webp` with original computed `shannon-binary-entropy.svg` (`checks/figures_part0.py`); removed unreferenced `mackay-surprisal-entropy.webp` and `shannon51-english-bounds.webp`.

Figure audit update (#5, Batch 2): replaced `entropy/shannon-grouping.webp` with original diagram `shannon-grouping.svg` (`checks/figures_part0.py`).

Figure audit update (#5, Batch 3): replaced `entropy/paninski-plugin-bias.webp` with reproducible simulated `paninski-plugin-bias.svg` (`checks/figures_part0_batch3.py`).
