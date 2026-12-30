---
title: "The matrix that does not fit"
part: 6
tier: standard
status: published
map-parent: attention-io
question: "Which intermediate makes long attention costly in fast memory?"
essence: "The N by N score matrix of one attention head outgrows the fast memory of one streaming multiprocessor at a few hundred tokens, and grows as N^2 while its inputs grow as N. It is only an intermediate, so exact attention can compute it block by block and never store it."
graph-edges:
  needs: [attention-io]
  sameIdea:
    - { to: checkpointing, why: "Both discard something large that smaller inputs can rebuild: activations between layers there, blocks of scores inside one operation here." }
    - { to: low-rank, why: "The score matrix is a product of two strips of width d_h, so its rank is at most d_h; the softmax does not keep this." }
research:
  pack: false
  sources: [flash, ampere]
---

## Topics

- fit: On-chip capacity
- grow: Growth with sequence length
- need: The score matrix as an intermediate (main result)

## Left to other chapters

- attention-io: the reads and writes of dense attention
- attention-tiling: computing the products block by block
- softmax-tiling-problem: normalising a row that arrives in pieces
- flashattention-backward: recomputing the weights in the backward pass
- sparse-attention: keeping only part of the matrix
- linear-attention: replacing the softmax
