---
title: "Position information"
part: 3
tier: full
status: reviewed
tour: true
map-parent: embeddings
question: "Why does attention need a way to distinguish token order?"
essence: "Content-only self-attention is permutation equivariant, so position signals let the model use order and distance."
graph-edges:
  needs: [embeddings, attention]
  sameIdea:
    - { to: kernels, why: "The dot product of two wave rows is a kernel that depends on the offset alone." }
research:
  pack: true
  sources: [transformer, gpt1, bert, vit, rope]
---

## Topics

- bites: Order ambiguity in content-only attention
- shuffle: Permutation equivariance and causal masks
- stamp: Learned absolute position embeddings
- waves: Sinusoidal position encodings
- limits: Limits of additive position encodings

## Old plan, to trim

**Essence.** Self-attention without a mask commutes with permutations of its tokens, so order must be supplied. If a bilinear score may depend on position only through the offset, position must act on queries and keys through powers of one matrix. Requiring lengths to be preserved makes that matrix a rotation, which is RoPE.

**Question.** What can attention not distinguish, and which ways of adding position give scores that depend on relative distance?

**Main result.** Let $P_m$ act on queries and $S_n$ on keys, with $P_0=S_0=I$, and require $P_m^\top S_n=G(n-m)$ for all integers. Setting $m=0$ and then $n=0$ gives $S_n=G(n)$ and $P_m^\top=G(-m)$. So $G(a+b)=G(a)G(b)$ and $G(n)=A^n$. If the maps preserve length, $A$ is orthogonal and splits into plane rotations and signs $\pm1$. The change of basis is absorbed by $W_Q$ and $W_K$, leaving only the frequencies to choose. Without length preservation, $A$ may also decay or grow, as in xPos.

**Sections.**
1. Introduction and history: recurrence and convolution had order built in.
2. Permutation equivariance: proof for attention and for the per-token MLP, hence for the stack.
3. What a causal mask reveals: one layer still ignores the order of earlier tokens, but prefix size leaks when the tokens differ. This limits the claim that position is always needed.
4. Absolute encodings: the learned table and sinusoids. The sinusoidal product $\sum_i\cos\omega_i(m-n)$ is a stationary kernel.
5. Cross terms: adding content destroys that property inside the score, and general $W_Q$ and $W_K$ destroy it even for the position terms alone.
6. Relative scores: an additive bias $b(n-m)$ (Shaw, T5, ALiBi), the simplest repair.
7. Rotary encoding: the main result, then the block form and its cost.
8. Choosing the frequencies: resolution, period and aliasing.
9. Length generalisation: extrapolation, interpolation, and evidence that disagrees.
10. Limits and open questions.

**Appendix.** NTK-aware scaling and YaRN, two-dimensional RoPE, pairing conventions in code.

**Neighbours.** Covers the core of `rope`, which needs no survey of its own. Its page keeps frequency scaling, two-dimensional forms and implementation. `kernel-approximation` owns Bochner's theorem. `long-context` owns usable context. `vit` owns grid interpolation. `kv-cache` uses the fact that rotated keys can be stored.

**Sources.**
- Murphy, PDF pp. 558-559, sec. 15.5.3: sinusoids. Nothing on RoPE, and no second textbook.
- `attention` p. 6, sec. 3.5: sinusoids and the learned tie. `shaw` pp. 2-5: relative terms.
- `rope` pp. 4-6, secs. 3.2 and 3.4.1: original derivation. P. 8, sec. 3.4.3: decay claim.
- `yun-universal` p. 4, theorems 2 and 3: what position adds to expressivity.
- `alibi` pp. 3-6: extrapolation. `haviv` pp. 3-5: no encoding. `kazemnejad` pp. 4-6: contrary evidence and theorem 1. `interpolation` pp. 4-5 and `yarn` pp. 4-6: extension.

**Packed.** `.sources/packs/positions.md` settles the open points, and `positions-check.py` beside it reproduces the numbers.
- The group argument is published (STRING 2025, theorems 3.2 and 3.4, with related forms elsewhere). Credit it. The version with separate query and key maps was not found in a limited search.
- For fixed content a rotation score cannot decay, since it returns arbitrarily close to earlier values. RoFormer bounds a factor of the score.
- ALiBi extrapolates in perplexity and mostly fails the tasks.
- `checks/positions.py` and `checks/rope.py` depend on code and figures of the current pages.

## Old frame lines that differ, to trim

3. What a causal mask reveals: one layer still ignores the order of earlier tokens, but prefix size leaks. This limits the claim that position is always needed.
5. Cross terms: adding content destroys that property inside the score.

**Open points.**
- RoFormer proves its two-dimensional solution and generalises by blocks. Search for a published version of the group argument before calling it ours.
- RoFormer's "long-term decay" bounds a sum. It does not make individual scores decay.
- Murphy says attention is permutation invariant. The layer is equivariant, and only a pooled output is invariant.
- ALiBi extrapolates well in perplexity, but does poorly on the tasks of Kazemnejad et al. Keep the two measures apart.
- T5 and xPos were not opened.
