---
title: "The pre-LN transformer block"
part: 3
tier: full
status: published
tour: true
map-parent: attention
question: "How do attention, an MLP, normalisation and residual paths fit together?"
essence: "A pre-LN block adds two updates to a table of token rows, attention that mixes rows with weights computed from them and an MLP that rewrites each row alone, each reading a layer-normalised copy. With the attention weights held fixed, h heads form a linear map that is a sum of at most h products of a map on tokens and a map on features."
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
- kronecker: Multi-head attention as a sum of Kronecker products (main result)
- mlp: The position-wise MLP
- wires: Residual updates and the placement of layer norm
- trace: One pre-LN block evaluated numerically
- fade: Signal scale and gradients at initialisation
- expressivity: Universal approximation by stacks of blocks
- count: Parameters, operations and activation memory
- variants: RMSNorm, gated MLPs and parallel sublayers
- evidence: Experimental evidence
- limits: Limits and open questions

## Appendix

- initial-gradient-bounds: Gradient bounds at initialisation
- selective-shift: The selective shift in Yun's construction
- memory: The MLP as a key-value memory

## Left to other chapters

- attention: one head, and the collapse of rows without residual paths
- heads: splitting the width into heads, and what trained heads do
- positions: how token order enters the rows
- masks: hiding future and padding keys
- redundancy: the arithmetic of one block, and the length at which attention costs more than the MLP
- layernorm: the norm, its gradient and its invariances
- checkpointing: which activations training stores and which it recomputes
- structured: pruning heads and hidden units
