DRAFTED (needs Astra verification): Tier full. Anchor for `activations` and `residual` (sections `#/initialisation/activations` and `#/initialisation/residual`).

Written from `.sources/packs/initialisation.md`. No source was reopened for the draft, so page anchors and quoted results are as the pack records them. The six figures were viewed.

Checks run: `checks/initialisation.py` passed with the aiml environment. All parts a to h of the pack's simulation script were rerun and matched the pack.

Checks not run: `npm run check` (the shared source entries are not yet applied), `npm run browser`, the light style review.

Verified here: Propositions 1 to 3, Theorem 1, the variance 5/n of the layer ratio, the orthogonal variance 3/(n+2), the ReLU correlation expansion, the all-ones factor for a ReLU-output branch, the activation and tanh tables, and the arithmetic in the text.

Double-check:

- Every paper result and table (Glorot and Bengio, He, ResNet, De and Smith, GELU, Xiao, Balduzzi, Veit, Yang, Pennington) is quoted from the pack and was not compared with the source.
- The batch-norm factor pi/(pi-1) is Yang et al.'s Theorem 3.10, whose text extracted poorly. The heuristic and the pack's simulation (part h, not in the check) agree with it.
- Hochreiter 1991 and Bengio et al. 1994 were not opened. The chapter says "commonly credited" and cites Pascanu et al.
- The rhw86 quotation was read by OCR in the pack. The link is the publisher page.
- The simulation claims for the average-pooling head (part g), the ReLU-output residual branch (part f) and layer-wise batch-norm growth (part h) come from the pack script, not from `checks/initialisation.py`.
- The spine says He et al. show "Glorot scaling" stalling at 30 layers. Their baseline is n Var[w] = 1, the forward condition only, and the chapter says so.
- Figure licences are unverified (credited quotations).
- The 390 px layout of the wide tables and of `trainable-depth.webp` needs a look.
