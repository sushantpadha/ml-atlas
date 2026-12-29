PASS

Checked against the extracted text of Lightman et al. (sections 2.4 to 3, appendices B, C, F), Math-Shepherd (sections 3 and 4) and DeepSeek-R1 (section 2.2, supplement G.2). Products, labels and arithmetic are recomputed by checks/process-rewards.py.

Fixed:

- The product needs no independence. With labels only up to the first error it is the chain rule, so q_i now conditions on earlier steps being correct.
- The 72.4, 78.2 and 69.6 comparison has a stated test set and the training-data caveat.
- Math-Shepherd trained on hard labels (any of eight endings), which the chapter did not say.
- DeepSeek-R1 cites gaming and retraining cost.
- Removed the uncited claim about what teams and labelers can do.

Added claims in the rewrite: Uesato et al.'s comparison (abstract), supervision up to the first error (Lightman section 3), the active labelling strategy (section 2.4), product against minimum (appendix F), ranking by minimum in Math-Shepherd (section 3.4) and process models being useful for reranking (R1 supplement G.2).

Unverified (minor): browser layout of the figure. The step scores are invented.

Where to look: section labels.
