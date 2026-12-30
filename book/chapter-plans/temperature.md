---
title: "Temperature"
part: 4
tier: full
status: reviewed
tour: true
map-parent: infonce
question: "Why does the same ranking give different gradients?"
essence: "Dividing scores by a smaller temperature concentrates probability on the highest scores and changes the gradient scale."
graph-edges:
  needs: [infonce]
  sameIdea:
    - { to: kernel-regression, why: "The squared width divides the scores before the softmax." }
    - { to: scaling, why: "Both rescale score differences before softmax." }
    - { to: decoder-sampling, why: "Both divide scores before a softmax to control how sharp it is." }
research:
  pack: false
  sources: [simclr, clip, wang-liu]
---

## Topics

- sharpness: The gradient at a given temperature
- limits: Small and large temperatures
- choose: Choosing or learning the temperature

## Old plan, to trim

**Essence.** Multiplying fixed scores by $1/\tau>0$ preserves their order. The cross-entropy gradient depends both on this multiplier and on the probability mass remaining outside the winning class.

**Main result.** For $p=\mathrm{softmax}(s/\tau)$ and one-hot target $y$, differentiate the log normaliser to get $(p-y)/\tau$. With a unique correct winner and gap $\Delta>0$ to the runner-up, the gradient norm is $O(e^{-\Delta/\tau}/\tau)$ as $\tau$ decreases to zero. With a unique wrong winner its component grows as $1/\tau$. At high temperature the probabilities tend to uniform. Compare the first two possible labels for $(.8,.6,.1)$.

**Sections.** Temperature in contrastive learning. Score gaps and probability ratios. Gradient limits for correct and incorrect predictions. Fixed and learned scales. Transfer accuracy and calibration.

**Boundary.** Use SimCLR, pp. 2 and 7, Equation 1 and Table 5, and CLIP, p. 5, for learned scale. `soft-labels` varies both distributions. `affinity` uses inverse temperature 50, selected for an inherited ViT-40M/32 after one LAION epoch (`tiny-supp`, p. 1, Figure 7).
