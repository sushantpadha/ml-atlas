---
title: "Vision-language models"
part: 4
tier: standard
status: reviewed
map-parent: clip
question: "How does a decoder read an image?"
essence: "A connector maps visual features into inputs the language model can use."
graph-edges:
  needs: [clip, gpt]
research:
  pack: false
  sources: [llava, llama]
---

## Topics

- problem: From ranking to generation
- connector: A projection as the connector
- queries: Learned queries as a visual bottleneck
- loss: The loss on answer tokens
- stages: Two-stage training and its limits

## Old plan, to trim

**Core.** A retrieval score can select a sentence but cannot generate a missing one. Projecting patch features into the decoder's input space lets each answer token depend on local visual evidence and earlier words.

**Form.** Heavy. Follow the original LLaVA connector and both training stages.

**Math.** Map N by d_v visual features through a d_v by d matrix in row notation. Insert the N vectors into the prompt. Factor answer likelihood into causal conditionals and sum negative log probabilities on answer positions. Trace gradients with only the projection trainable, then with the language model trainable too.

**Resources.** LLaVA pp. 4-5 secs. 4.1-4.2 Eqs. 1-3 for the projection, dialogue layout and training schedule.

**Figures.** Draw an image, two prompt tokens and two answer tokens with separate attention and loss masks.

**Boundaries.** Recall GPT shifting. CLIP supplies the vision backbone. A pooled similarity scalar cannot substitute for the patch sequence.
