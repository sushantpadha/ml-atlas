---
title: "The DeiT distillation token"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "Can a transformer learn two readouts?"
essence: "Give a separate token the job of predicting the teacher's decision."
graph-edges:
  needs: [vit, families]
  coveredBy: [vit]
research:
  pack: false
  sources: [deit, vit]
---

## Topics

- disagree: Conflicting targets on one output
- tokens: The distillation token
- gradients: Gradient paths of the two losses
- eval: Readout at test time
- limits: Limits of a hard target

## Old plan, to trim

**Core.** The label and teacher may disagree on an image. Separate learned tokens give each target its own readout while gradients from both shape the shared transformer.

**Form.** Heavy. Follow one disagreement through training and evaluation.

**Math.** Append class and distillation tokens to N patches. Use half the sum of CE on the class head against y and CE on the second against the frozen teacher argmax. Trace which parameters receive both gradients. For the paper's late fusion add the two softmax outputs before argmax.

**Resources.** [deit](https://arxiv.org/pdf/2012.12877) pp. 6-8 sec. 4 Eqs. 2-3 and Fig. 2 for hard versus soft targets and token placement, p. 10 for head comparison.

**Figures.** Draw two labelled output paths through one shared block with conflicting target indices.

**Boundaries.** Use vit. Distinguish the single-head hard objective from the two-token variant. A hard teacher label carries no runner-up probabilities.
