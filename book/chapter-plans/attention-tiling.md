---
title: "Tile attention"
part: 6
tier: standard
status: reviewed
map-parent: attention-matrix
question: "How can attention avoid storing the full score matrix?"
essence: "Without the softmax, (Q K^T) V can be computed one block of scores at a time, so fast memory holds nothing that grows with the sequence length N. With square tiles of b queries by b keys the leading traffic is 2 N^2 d_h / b words in place of about 4 N^2, a saving when b exceeds half the head width d_h."
graph-edges:
  needs: [attention-matrix, shared-memory]
  coveredBy: [flashattention]
  sameIdea:
    - { to: memory, why: "Both reorder work so that data stay close until all their uses are done: a tile of queries meets a tile of keys before either leaves." }
    - { to: gpu-tiled-matmul, why: "Both load a tile of each input, combine them on chip and keep a running sum; attention chains two such products." }
    - { to: linear-attention, why: "Without the softmax, the product can be regrouped as Q (K^T V) and the square never appears; linear attention gives up the softmax to keep that." }
research:
  pack: false
  sources: [flash, flash2, ampere]
---

## Topics

- patch: Tiling without the softmax
- count: Memory traffic and space (main result)
- catch: Why the softmax does not yet fit

## Left to other chapters

- softmax-tiling-problem: why the softmax does not split into blocks
- online-softmax: the running maximum and sum
- flashattention: the full algorithm with softmax and its traffic bound
- gpu-tiled-matmul: tiling a single matrix product
- attention-io: the traffic without tiling
- linear-attention: replacing the softmax
