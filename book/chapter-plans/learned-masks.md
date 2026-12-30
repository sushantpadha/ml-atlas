---
title: "Learnable masks"
part: 5
tier: full
status: reviewed
tour: true
map-parent: structured
question: "Can training choose which channels survive?"
essence: "Optimise gates under a size constraint, then remove the gated units."
graph-edges:
  needs: [structured, backprop]
  coveredBy: [redundancy]
research:
  pack: false
  sources: [concrete, tiny, repo]
---

## Topics

- together: Interactions between units
- gate: The hard-concrete gate
- count: The expected parameter count
- target: The size constraint
- cut: Compaction after training the gates

## Old plan, to trim

**Core.** A useful head depends on which other units survive. Train gates alongside weights under a size target, then convert the chosen structure into smaller dense matrices.

**Form.** Heavy. Derive one gate, count its shared costs and compare the paper with the implementation.

**Math.** For u uniform on (0,1) apply sigmoid to (logit(u)+a)/b with b>0. Stretch to [l,r] with l<0 and r>1, then clip to [0,1]. Solve the threshold for P(open)=sigmoid(a-b log(-l/r)). Sum expected active weights, multiplying probabilities only for independent gates. Define p as expected removed fraction and q as target. Compare the paper's linear and quadratic terms in p-q with the code's positive shortfall max(q-p,0).

**Resources.** [concrete](https://arxiv.org/pdf/1712.01312) pp. 4-6 Eqs. 10-12 and 16 for hard-concrete and groups. Tiny p. 4 Eqs. 4-8 for coupled masks. Repo src/open_clip/l0module.py 150-254 and src/training/train.py 260-283, 333-384 for pooled penalty and physical pruning.

**Figures.** Plot sampled gate against u and expected active count against a for l=-.1,r=1.1,b=2/3.

**Boundaries.** Recall backprop as differentiating the sampled path. Expected size need not equal the final deterministic mask count.
