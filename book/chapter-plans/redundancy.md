---
title: "Where the parameters go"
part: 5
tier: full
status: reviewed
tour: true
map-parent: null
question: "Which parts of a block can we afford to shrink?"
essence: "Count the matrix entries and their uses separately before choosing a width or depth."
graph-edges:
  needs: [block]
research:
  pack: false
  sources: [transformer, tiny, repo]
---

## Topics

- two: Weights and multiplications
- ledger: Counting one block
- cross: Sequence length and the dominant cost
- towers: Checking the count on OpenCLIP ViT-B/32
- decisions: What each compression method changes

## Old plan, to trim

**Core.** A block can spend most of its weights in the MLP and most of its long-sequence arithmetic in attention. Count both before picking a dimension to shrink.

**Form.** Light. Work a per-block ledger and a crossover.

**Math.** For ordinary full multi-head attention of total width d and two-layer MLP width f, ignore norms and biases. Count 4d^2+2df weights. Multiply by BN for projection MACs, then add 2BN^2d for dense score and value products. At f=4d the latter equal all projections at N=6d. Include embeddings separately when comparing towers.

**Resources.** [attention](https://arxiv.org/pdf/1706.03762) pp. 4-5 secs. 3.2.2 and 3.3 Eq. 2 for map dimensions. Tiny p. 6 Table 1 for tower accounting.

**Figures.** Plot MACs by operation against N at d=512, f=2048.

**Boundaries.** Recall block. Structured handles slicing. Parameter share measures cost, never dispensability.
