---
title: "Linear attention"
part: 3
tier: standard
status: reviewed
map-parent: attention
question: "When can attention avoid materialising every query-key score?"
essence: "A factorised positive kernel lets the model aggregate keys and values before applying each query, with a different normalisation from softmax attention."
graph-edges:
  needs: [attention, kernel-regression]
  sameIdea:
    - { to: kernel-approximation, why: "Both replace a kernel by a finite dot product of features so that a sum is computed once." }
    - { to: kernel-regression, why: "Kernels with a short list of features let the sums be prepared before the query arrives." }
    - { to: kernels, why: "A kernel that is a finite dot product of features lets you sum the keys first." }
    - { to: rnn, why: "The causal form carries a fixed state from token to token." }
research:
  pack: false
  sources: [linear]
---

## Topics

- order: Factorising the similarity
- hand: Two orders of summation
- price: What a finite feature map gives up
- evidence: Measured speed and quality

## Old plan, to trim

**Essence.** Softmax attention must keep every past key, because its similarity has no finite exact factorisation. Replace the similarity by $\phi(q)^\top\phi(k)$ and the past collapses into a matrix of fixed size, updated once per token. The layer becomes a recurrent network, with both its speed and its limited memory.

**Question.** Can attention avoid the $N^2$ comparisons, and what must it give up?

**Main result.** With $S_t=S_{t-1}+\phi(k_t)v_t^\top$ and $z_t=z_{t-1}+\phi(k_t)$, causal kernel attention is $y_t^\top=\phi(q_t)^\top S_t/\phi(q_t)^\top z_t$, provided the denominator is positive. Cost is $O(N)$ in length with constant state. The price: a model whose state takes $|\mathcal S|$ values copies a uniform string of length $L$ over $D$ symbols with probability at most $|\mathcal S|/D^L$, since each state yields one output (Jelassi et al., theorem 2.7). The exponential kernel escapes because its Gram matrix on $N$ distinct points has rank $N$.

**Sections.**
1. Introduction and history: fast weights (1990s), sparse patterns (2019), linear attention (2018-2020), state space models.
2. Restricting the pairs: the natural first proposal. Windows reach $L(w-1)$ tokens back after $L$ layers. Strides and global tokens shorten paths.
3. Exchanging the order of summation: what associativity needs, and why softmax blocks it.
4. Linear attention as a recurrence: first half of the main result.
5. Choosing the feature map: ELU+1, and Performer's positive random features with their variance.
6. The capacity of a fixed state: second half, plus interference between keys.
7. Forgetting: a decay $S_t=\gamma S_{t-1}+\cdots$, then data-dependent decay.
8. State space models: the same recurrence reached from linear systems. Selection, and the duality of Mamba-2.
9. Hybrids: a few exact layers restore recall.
10. Evidence, table and limits, including the hardness of approximating softmax.

**Appendix.** HiPPO, S4 kernels and discretisation, the Performer variance proof, BigBird's theorems.

**Neighbours.** Covers `state-space-models`, `hybrids`, `sparse-attention` and the reach of `sliding-window`. `state-space-models` deserves a longer satellite for discretisation, S4 and parallel scans, though not a survey. `kernel-approximation` owns random features. `flashattention` keeps softmax exact. `attention` already shows the reordering, so start from the recurrence.

**Sources.**
- Murphy, PDF pp. 563-567, sec. 15.6: taxonomy. Bishop, sec. 13.3: linear dynamical systems.
- `linear-kath` pp. 3-5, secs. 3.2-3.4. `shen-efficient` pp. 3-5: earlier factorisation. `schlag` pp. 2-6: fast weights and capacity.
- `performer` pp. 3-6, lemmas 1-2. `alman-song` p. 3, theorems 1.3-1.4.
- `jelassi` p. 4, theorem 2.7. `zoology` pp. 4-8: recall in practice.
- `mamba` pp. 5-7; `mamba2` pp. 13-18 (recheck: its page numbers were shifted when this was written); `s4` pp. 3-6.
- `sparse` pp. 3-5, `longformer` pp. 3-4, `bigbird` pp. 5-6. `lra`: an early benchmark.

**Open points.**
- Credit is shared: Schmidhuber (1992) for the update, Shen et al. for the reordering, Katharopoulos et al. for the causal RNN form.
- Theorem 2.7 bounds states, so real-valued state needs a precision assumption.
- The hardness result assumes SETH, $d$ of order $\log n$ and entries of order $\sqrt{\log n}$. It is not unconditional.
- Mamba-2's duality does not cover every state space model. State its restriction.
- Asymptotic linear cost can be slower at ordinary lengths. Require wall-clock evidence.

## Old frame lines that differ, to trim

- `mamba` pp. 5-7; `mamba2` pp. 13-18; `s4` pp. 3-6.
