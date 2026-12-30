---
title: "The pre-LN transformer block"
part: 3
tier: full
status: reviewed
tour: true
map-parent: attention
question: "How do attention, an MLP, normalisation and residual paths fit together?"
essence: "A pre-LN block applies layer norm before attention and before its MLP, adding each output back to its input."
graph-edges:
  needs: [attention, scaling, heads, masks, positions, transformer-mlp, residual, layernorm]
  sameIdea:
    - { to: boosting, why: "Each stage adds a correction to a running sum." }
research:
  pack: true
  sources: [prenorm, transformer, dong-rank, yun-transformers, gpt2, vit, gpt3, nguyen19, palm, vit22b, takase22, olsson22, elhage21, resnet, layernorm, rmsnorm, glu, llama, ffnmemory, prunedheads, voita19]
---

## Topics

- stack: Composing attention and feed-forward layers
- axes: Token mixing and feature mixing
- kronecker: Multi-head attention as a sum of Kronecker products
- mlp: The position-wise MLP
- wires: Residual updates and the placement of layer norm
- trace: One pre-LN block evaluated numerically
- fade: Signal scale and gradients at initialisation
- expressivity: Universal approximation by stacks of blocks
- count: Parameters, operations and activation memory
- variants: RMSNorm, gated MLPs and parallel sublayers
- evidence: Experimental evidence
- limits: Limits and open questions
- initial-gradient-bounds: Appendix: Gradient bounds at initialisation
- selective-shift: Appendix: The selective shift in Yun's construction
- memory: Appendix: The MLP as a key-value memory

## Old plan, to trim

**Essence.** A transformer block alternates two kinds of update to a table of tokens by features. Attention mixes rows with weights computed from the data, the MLP changes each row by one shared nonlinear function, and both add their result to a running sum.

**Question.** Why these parts, in this arrangement, and what fails when one is removed?

**Main result.** With its attention weights held fixed, a head maps $X$ to $A_mXW_V^mW_O^m$, a Kronecker product of a token map and a feature map. A layer of $h$ heads is therefore a linear map of Kronecker rank at most $h$, and the MLP acts as the same function on every row. Proof: split $W_O$ into strips and vectorise. This fixes the role of each part. One head uses the same weights for every feature, several heads relax this, and the nonlinearity lies in the MLP, the norms and the computation of the weights. Yun et al. (theorem 2) show the combination is enough: such stacks, without normalisation, approximate any continuous permutation-equivariant map on a compact set in $L^p$, $p<\infty$.

**Sections.**
1. Introduction and history: the 2017 encoder layer, then what changed.
2. Token mixing and feature mixing: the two axes and notation.
3. Multi-head attention as a sum of Kronecker products: main result, parameter and operation counts.
4. The position-wise MLP: why averages of values are not enough, with an example. Width and gating.
5. Residual updates: unrolling gives a sum of all updates. The collapse theorem in `attention` no longer applies, though nothing proves that rows stay distinct.
6. Placement of normalisation: pre-LN keeps an identity path, post-LN rescales it. Xiong et al. give the gradient orders.
7. Expressive power: Yun's theorem and the roles in its proof.
8. Parameters, operations and activation memory: $12d^2$ per standard block.
9. Variants: RMSNorm, SwiGLU with the $2/3$ width rule, parallel sublayers.
10. Evidence: ablations, head pruning, norm placement. Limits.

**Appendix.** Sketch of Yun's construction, MLPs as key-value memories.

**Neighbours.** Covers `heads`, `transformer-mlp`, `rmsnorm`, `swiglu`. Move the core of `masks` to `gpt`, with a paragraph on padding here. `heads` needs no survey: `attention` has the rank limit and head-count experiment, this chapter has the algebra, `vit` the convolution theorem and `structured` the pruning. Its page keeps the reshape and what trained heads do, including induction heads. `initialisation` owns residual gradients and layer norm.

**Sources.**
- Murphy, PDF pp. 557-561, secs. 15.5.2-15.5.5: block and comparison with CNNs and RNNs. P. 481, sec. 13.4.4: residuals.
- `attention` pp. 3-5 and 9: original and ablations.
- `yun-universal` pp. 4-8: theorem and proof. `dong-rank` p. 6: what skips prevent.
- `prenorm` p. 5, theorem 1. `glu` pp. 2-3. `rmsnorm` pp. 3-4. `ffnmemory` pp. 2-6.
- `prunedheads` pp. 3-7: heads after training.

**Packed.** `.sources/packs/block.md` settles the open points.
- The Kronecker form is credited to Elhage et al. (2021). The rank is exactly h when the token maps and the feature maps are each linearly independent.
- Section 4 proves that attention with residuals is linear on identical tokens, so it cannot compute XOR there. Keep the condition, since one different token removes the limit.
- Yun's construction has no normalisation, unbounded weights and exponential depth.
- Xiong's theorem gives upper bounds at initialisation. Some translation studies prefer post-LN at 6 layers or fewer.
- `attention.mdx` says that skip connections stop the collapse (claim 3.1). The claim only shows that some weights avoid it. Correct that sentence.

## Old frame lines that differ, to trim

**Main result.** With its attention weights held fixed, a head maps $X$ to $A_mXW_V^mW_O^m$, a Kronecker product of a token map and a feature map. A layer of $h$ heads is therefore a linear map of Kronecker rank at most $h$, and the MLP acts as the same function on every row. Proof: split $W_O$ into strips and vectorise. This fixes the role of each part. One head uses the same weights for every feature, several heads relax this, and the nonlinearity lies in the MLP, the norms and the computation of the weights. Yun et al. (theorem 2) show the combination is enough: such stacks approximate any continuous permutation-equivariant map on a compact set in $L^p$, $p<\infty$.
5. Residual updates: unrolling gives a sum of all updates, which prevents the collapse proved in `attention`.

**Appendix.** Sketch of Yun's construction, MLPs as key-value memories, head reshape test.

**Open points.**
- The Kronecker form appears in Elhage et al. (2021), not opened. Credit it. We checked the identity numerically.
- Kronecker rank concerns fixed weights. The whole layer is not linear.
- Check which normalisation and depth Yun's construction assumes. It proves existence at impractical depth and says nothing about training.
- Theorem 1 of Xiong et al. is at initialisation, for the last layer, under strong assumptions.
- GPT-2 did not invent pre-LN. Xiong et al. (p. 5) list earlier systems.
