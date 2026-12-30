---
title: "Attention as a soft lookup"
part: 3
tier: full
status: published
tour: true
map-parent: embeddings
question: "How can one token retrieve information from relevant tokens?"
essence: "Attention scores each key against a query, turns the scores into weights with a softmax and returns the weighted average of the values. These weights alone maximise expected score plus entropy, so if the scores stay in a fixed range, even the best key's weight shrinks towards zero as keys are added."
graph-edges:
  needs: [embeddings, dot, matmul, softmax]
  sameIdea:
    - { to: softmax, why: "Both turn scores into shares with a softmax. Attention uses the shares to blend values and has no target for them." }
    - { to: kernels, why: "Both start from a table of pairwise scores. Attention gives the two sides different features." }
    - { to: trees, why: "Both look up stored answers. A tree picks one leaf and attention blends all values." }
    - { to: kernel-regression, why: "Both average stored values with weights that are normalised similarities to a query." }
    - { to: bahdanau-attention, why: "Both return a softmax weighted sum, with a different score." }
research:
  pack: false
  sources: [bahdanau, brown93, koehn-knowles, luong, memn2n, kvmemnet, lstmn, decomposable, transformer, convexbook, velickovic-softmax, hahn, chiang-cholak, ntm, ssmax, hopfield-all, softmax-bottleneck, bhardwaj, bhojanapalli, bishop, pooling, tsai-kernel, sparsemax, linear, flash, seqvec, brunner, jain-wallace, wiegreffe, dong-rank, attn-sinks, lipschitz-attn, britz]
---

## Topics

- pronoun: Alignment and the fixed-vector encoding
- row: One query and three keys
- choice: Softmax as an entropy-regularised choice (main result)
- learning: Gradients of the scores and values
- roles: Query, key and value projections
- kernel: Attention as local regression
- use: Alternatives and their costs
- evidence: Evidence from translation
- interpret: Identifiability of the weights
- limits: Limits and open questions

## Left to other chapters

- scaling: why the scores are divided by the square root of the head width
- masks: excluding keys from the softmax
- heads: running several heads in parallel
- softmax: the rank limit known as the softmax bottleneck
- kernel-regression: the regression estimator and how to choose its width
- linear-attention: avoiding pairwise scores by factorising the similarity
- flashattention: computing exact attention without storing the score matrix
- block: attention stacked with residual paths
