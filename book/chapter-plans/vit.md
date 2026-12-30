---
title: "Vision Transformer"
part: 3
tier: full
status: published
tour: true
map-parent: block
question: "What does a convolutional network know about images in advance, and what does it cost a transformer to learn it instead?"
essence: "ViT cuts an image into patches, projects each to a token row and runs an unmasked transformer encoder, reading one added class row to classify. With pixels as tokens, relative position scores and enough heads and width, one attention layer can approximate any convolution on bounded inputs as closely as wanted, which says nothing about what training on patches finds."
graph-edges:
  needs: [block, embeddings, positions]
  replaced:
    - { to: convolution, why: "ViT dropped convolutions for global attention over patches, and in its paper matched or passed strong convolutional networks when pre-trained on very large data.", source: vit }
research:
  pack: true
  sources: [vit, clip, tiny, bishop, nonlocal, bello19, ramachandran19, cordonnier-conv, convstem, howtotrainvit, li-patchconv, deit, convit, swin, convnext, convnets-scale]
---

## Topics

- borrow: Image tokenisation and the encoder
- shapes: Patch projection and encoder cost
- reader: Class-token readout and image embeddings
- habits: Locality and translation equivariance
- attention-convolution: Convolution as a limit of self-attention (main result)
- resize: Position information and image resolution
- evidence: Data, training recipes and architectural alternatives
- limits: Limits of the comparisons

## Appendix

- finite-scores: Error and exactness at finite scores
- patch-convolution: Convolution on patch tokens
- permutation: Relabelling a patch grid

## Left to other chapters

- block: the encoder block
- positions: position encodings and their limits
- embeddings: the patch projection as an input map
- deit: the distillation token
- clip: training an image encoder from text
- convolution: the convolution operation
