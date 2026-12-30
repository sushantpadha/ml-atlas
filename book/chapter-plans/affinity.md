---
title: "Affinity mimicking"
part: 5
tier: full
status: published
tour: true
map-parent: families
question: "When the classes change with every batch, what can a smaller pair of encoders imitate?"
essence: "Affinity mimicking trains a small image encoder and text encoder to match a frozen teacher's probabilities over the captions of a batch for each image, and over its images for each caption. At finite scores both sets match exactly when, and only when, the student's table of scores is the teacher's plus one constant, even if their embedding widths differ."
graph-edges:
  needs: [clip, soft-labels, t-squared]
  sameIdea:
    - { to: soft-labels, why: "Both train a student on a teacher's whole distribution. Soft labels range over a fixed set of classes, while affinity targets range over the captions or images that happen to be in the batch." }
  fixes:
    - { to: clip, why: "CLIP's targets give zero probability to every unrecorded pair, even a second caption that fits. A frozen teacher's distributions give such a pair the probability the teacher assigns it." }
research:
  pack: true
  sources: [tiny, tiny-supp, repo, clip, kd, pkt, albef, dime-fm, bishop, clipkd, clipkd-code, mobileclip]
---

## Topics

- problem: Hard targets for image-text retrieval
- loss: Bidirectional cross-entropy
- example: Row and column probabilities for three pairs
- gradient: Gradient and identifiability of the logits (main result)
- temperature: Temperature and gradient scale
- alternatives: Feature regression and cached targets
- inheritance: Weight inheritance in both towers
- stages: Progressive compression and recovery
- evidence: Loss ablations
- limits: Limits and open questions
- appendix: Replay costs and the initialisation experiment

## Left to other chapters

- clip: the two-direction contrastive loss and its optimum
- clip-kd: comparing affinity with feature regression and other losses
- mobileclip: storing teacher embeddings for reuse
- inheritance: copying weights from the teacher
- stages: cutting the model in several steps
- paper: the loss, starting weights and schedule read side by side
- temperature: how a temperature on the scores changes the gradient
- t-squared: the squared temperature factor in distillation
