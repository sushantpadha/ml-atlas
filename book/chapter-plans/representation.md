---
title: "Representation learning"
part: 4
tier: full
status: reviewed
tour: true
map-parent: null
question: "Which features should two views share?"
essence: "Train an encoder to preserve what predicts a match across views."
graph-edges:
  needs: [dot]
research:
  pack: false
  sources: [simclr]
---

## Topics

- nuisance: Invariance from pairs of views
- agreement: Agreement and collapse
- probe: Linear probing

## Old plan, to trim

**Essence.** A choice of positive pairs specifies which variations a representation should suppress. Agreement between views alone admits a constant representation, so evaluating the encoder requires a separate test of what it retains.

**Main result.** Write $h=f(x)$ and $z=g(h)$. For conditionally independent, identically distributed views of one image $X$ with finite second moments, expected squared distance between their projections equals twice the expected trace of the conditional covariance. Independent images add $2\operatorname{tr}\operatorname{Cov}(E[z\mid X])$ by total covariance. Both distances vanish under constant output. A shared watermark can separate images without predicting the class. Fit a linear classifier on frozen $h$ and compare held-out accuracy with a probe on $z$.

**Sections.** Metric learning and triplet margins. Positive pairs and augmentation. Within-image and between-image variation. SimCLR batches and MoCo queues. DINO and collapse. Linear evaluation before and after projection.

**Boundary.** Use FaceNet, pp. 3-4, SimCLR, pp. 2-4 and 6, Figure 8, MoCo, pp. 2-4, and DINO, pp. 3-4 and 9. `infonce` derives the loss. A linear probe measures linear accessibility.
