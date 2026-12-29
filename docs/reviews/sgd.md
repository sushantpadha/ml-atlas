Drafted, not reviewed. `checks/sgd.py` checks the sampling variances, the exact and bounded errors of the noisy quadratic, both decay schedules, the batch scaling table and step counts, the 1/(k+1) identity, one case of the inverse-time bound, the 691 and 93 step counts, the heavy-ball stationary losses, the averaging identity, the three-point cycle and the check-yourself arithmetic.

A later style pass had changed several claims. The affected paragraphs were restored from commit 8762e93. The other style edits stay.

Not checked:

- The proofs have had no independent review.
- The numbers quoted from Goyal et al., Shallue et al., McCandlish et al., SGDR, Keskar et al. and the other papers were not re-read against the papers in this step. The source pack records their pages.
- The originals of the perceptron, least mean squares, Polyak 1964, Nesterov 1983 and Polyak-Juditsky work were not opened. SVRG and SAGA rest on Bottou, Curtis and Nocedal and on Murphy.

Figures. All are crops from the source PDFs. Apart from Shallue et al., the copies read show no open reuse licence, so these crops are for private review.

- `sg-vs-lbfgs.webp`, `halving-steps.webp`: Bottou, Curtis and Nocedal, figures 3.1 and 4.1, https://arxiv.org/pdf/1606.04838
- `error-vs-batch.webp`: Goyal et al., figure 1, https://arxiv.org/pdf/1706.02677
- `optimal-rate-vs-batch.webp`: McCandlish et al., figure 5, left panel, https://arxiv.org/pdf/1812.06162
- `steps-vs-batch.webp`: Shallue et al., four panels of figure 1, rearranged, https://arxiv.org/pdf/1811.03600, CC BY 4.0
- `heavy-ball-cycle.webp`: Lessard, Recht and Packard, figure 7, https://arxiv.org/pdf/1408.3595
