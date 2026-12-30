---
title: "Vision-language models"
part: 4
tier: standard
status: published
map-parent: clip
question: "How does a decoder read an image?"
essence: "A vision-language model gives a text decoder vectors computed from an image and trains it to predict the answer tokens. LLaVA maps each patch vector of a frozen vision encoder into the decoder's input space with one learned matrix, so the decoder can use only what that encoder computed."
graph-edges:
  needs: [clip, gpt]
research:
  pack: false
  sources: [llava, llama]
---

## Topics

- problem: From ranking to generation
- connector: A projection as the connector (main result)
- queries: Learned queries as a visual bottleneck
- loss: The loss on answer tokens
- stages: Two-stage training and its limits

## Left to other chapters

- clip: the image-text score and how the vision tower is trained
- gpt: causal decoding and shifted targets
- vit: the patch vectors
- attention: cross-attention
