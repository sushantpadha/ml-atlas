---
title: "Attention as a soft lookup"
part: 3
tier: full
status: reviewed
tour: true
map-parent: embeddings
question: "How can one token retrieve information from relevant tokens?"
essence: "A query scores keys, softmax turns scores into weights, and their weighted sum retrieves values."
graph-edges:
  needs: [embeddings, dot, matmul, softmax, kernel-regression]
  sameIdea:
    - { to: softmax, why: "The same shares. Attention uses them to blend values and has no target for them." }
    - { to: kernels, why: "Both start from a table of pairwise scores. Attention gives the two sides different features." }
    - { to: trees, why: "Both look up stored answers. A tree picks one leaf and attention blends all values." }
    - { to: kernel-regression, why: "Normalised similarities weight the values you retrieve." }
    - { to: bahdanau-attention, why: "Both return a softmax weighted sum, with a different score." }
research:
  pack: false
  sources: [bahdanau, brown93, koehn-knowles, luong, memn2n, kvmemnet, lstmn, decomposable, transformer, convexbook, velickovic-softmax, hahn, chiang-cholak, ntm, ssmax, hopfield-all, softmax-bottleneck, bhardwaj, bhojanapalli, bishop, pooling, tsai-kernel, sparsemax, linear, flash, seqvec, brunner, jain-wallace, wiegreffe, dong-rank, attn-sinks, lipschitz-attn, britz]
---

## Topics

- pronoun: Alignment and the fixed-vector encoding
- row: One query and three keys
- choice: Softmax as an entropy-regularised choice
- learning: Gradients of the scores and values
- roles: Query, key and value projections
- kernel: Attention as local regression
- use: Alternatives and their costs
- evidence: Evidence from translation
- interpret: Identifiability of the weights
- limits: Limits and open questions

## Old plan, to trim

Derive a weighted value lookup. Scaling controls score spread.
