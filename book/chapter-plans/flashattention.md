---
title: "FlashAttention"
part: 6
tier: full
status: reviewed
map-parent: online-softmax
question: "How does exact attention avoid quadratic intermediate traffic?"
essence: "Tile Q, K and V, update online softmax statistics, and write the final output without materialising N by N probabilities."
graph-edges:
  needs: [online-softmax, attention-tiling]
  sameIdea:
    - { to: gpu-tiled-matmul, why: "Load input tiles once, combine them on chip and keep a running sum." }
    - { to: online-softmax, why: "Both change the reference maximum without discarding earlier contributions." }
  makesPractical:
    - { to: attention, why: "Tiling Q, K, and V in fast SRAM avoids materialising the quadratic attention matrix in HBM so long sequences fit in memory.", source: flash }
research:
  pack: false
  sources: [flash, flash2, online, ampere, torchmha, sdpa]
---

## Topics

- assemble: One kernel for scores, softmax and values
- budget: Loading and arithmetic within one step
- measured: Traffic, time and memory
- run: Exactness, masks and limits

## Appendix

- attend: FlashAttention as a Triton tile program

## Old plan, to trim

**Essence.** Attention has small inputs and a small output but a quadratic intermediate, and the intermediate need never leave the chip. Softmax seems to forbid this, because each weight needs its whole row. A running maximum and sum per query remove the obstacle exactly, so traffic falls while arithmetic stays quadratic.

**Question.** Can exact attention run without storing its $N\times N$ matrix, and how little data can it move?

**Main result.** For one head of width $d$ and $M$ words of fast memory.
- *Exactness.* After any set of keys, keep $m=\max_j s_j$, $\ell=\sum_j e^{s_j-m}$ and $u=\sum_j e^{s_j-m}v_j$. Two such states merge by rescaling to the larger maximum. The merge is associative, so $u/\ell$ is the softmax output for every tiling (induction).
- *Traffic.* Holding $b$ queries and their outputs while all keys and values stream past reads about $2N^2d/b$ words. With $b\approx M/2d$ this is $\Theta(N^2d^2/M)$.
- *Optimality.* For $M\ge d^2$, no schedule using ordinary matrix products does better by more than a constant (Saha and Ye). A segment with $O(M)$ words sees $O(M/d)$ whole rows, so it completes $O(M^2/d^2)$ scores. Partial scores add only $O(M)$.

**Sections.**
1. Introduction and history: approximate attention cut arithmetic but often not time.
2. Traffic of materialised attention: about $4N^2$ words forward.
3. Tiling two chained products: possible at once without softmax.
4. Online softmax: the first result removes the obstacle.
5. The algorithm and its traffic: second result.
6. The lower bound: third result. Attention beats the matrix-product bound $N^2d/\sqrt M$ by $\sqrt M/d$, because the scores are never output.
7. The backward pass: rebuild scores from $m$ and $\ell$. More arithmetic, less time.
8. Measured gains.
9. After traffic: versions 2 and 3 attack non-matrix work, warp partition and idle units. The bottleneck moved, as the roofline predicts.
10. Limits: quadratic arithmetic, short sequences, no returned weights.

**Appendix.** Backward derivation, block-sparse variant, fast-multiplication bound, FlashAttention-4.

**Neighbours.** Covers `attention-io`, `attention-matrix`, `attention-tiling`, `softmax-tiling-problem`, `online-softmax`, `flashattention-backward`, `-2`, `-3`, `-later`. `linear-attention` changes the function. `checkpointing` owns recomputation. A0 is multi-head attention, so stay with one head and give no module, head reshaping or mask plumbing.

**Sources.**
- No textbook on hand covers it. `caqa-6e` pp. 139-141 gives blocking.
- `flash` pp. 5-6, 23-24: algorithm, theorem 2, figure 2. `online` pp. 3-4: the merge.
- `attention-io-lb` pp. 3, 8-10: optimality.
- `flash2` pp. 1-5, `flash3` pp. 1-6 and 9: later bottlenecks. `flash4`.

**Open points.**
- The original's proposition 3 only excludes improvement for *all* $M$ at once, from the size of the input and output. Credit optimality to Saha and Ye.
- Theorem 2 gives materialised attention $\Theta(Nd+N^2)$ for all $M\ge d$. For $M<d^2$ this conflicts with the matrix-product bound. State $M\ge d^2$.
- Figure 2's 66.6 GFLOPs is below one dense $QK^\top$ for the stated batch (137). Quote traffic and time, and flag the count.
- "Exact" means in real arithmetic.
- Our loop holds queries, as in version 2. Algorithm 1 holds keys. Traffic has the same order.
