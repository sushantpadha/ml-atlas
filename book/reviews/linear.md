PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: every number and derivation (`python3 checks/linear.py` passed); Bishop 3.1.2 and figure 3.2; CS229 1.2; Boyd appendix C flop counts; `torch.linalg.lstsq` drivers (torch 2.16 docs); Stigler 1981 and Gauss art. 186 for the history.

Fixed: cost units made floating-point operations (gradient step 4Bd); "one valley" now requires independent columns and a step limit; outlier, random-feature and ferry-capacity claims narrowed; prose rewritten to STYLE.

Added claims: projection theorem with proof, Gauss-Markov with proof, convergence limit, minimum-norm limit (Hastie et al., Proposition 1), omitted-feature identity, short history, duplicated-rows question, Bishop figure 3.2 (licence unchecked).

Unverified (minor): Legendre's 1805 date and translation were not reopened (from the pack); Hastie Proposition 1 was taken from the pack.

Where to look: the chapter is well short of the full tier. The pack's survey (conditioning, misspecification, leverage, interpolation, five more figures) is unwritten and needs a writing pass.

Strict review for issue #9 (2026-12-30): read in full. The hidden questions now have their own "Check yourself" section. No claims changed.

Figure audit (issue #5 pilot):
- `projection.svg`: original schematic replacing `projection.webp` (Christopher Bishop, PRML, fig. 3.2 — licence unchecked, copyrighted textbook figure). No third-party artwork remains.
