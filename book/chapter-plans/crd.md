---
title: "Contrastive representation distillation"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "How can the student identify its teacher counterpart?"
essence: "Score paired features against mismatches with a contrastive objective."
graph-edges:
  needs: [families, infonce]
  coveredBy: [fitnets]
  generalises:
    - { to: soft-labels, why: "Contrastive representation distillation aligns intermediate features across modalities and layers, beyond output logits alone.", source: crd }
research:
  pack: false
  sources: [crd, crd-code, clipkd]
---

## Topics

- basis: Matching without coordinates
- pairs: The matched-pair classification problem
- optimum: The optimal critic
- student: A lower bound on mutual information
- critic: A critic built from two projections
- bank: The memory bank
- limits: Evidence and limits

## Old plan, to trim

**Core.** Teacher and student coordinates may differ even when they identify the same input. A classifier trained to distinguish paired features from independently drawn ones supplies a signal without prescribing a common basis.

**Form.** Heavy. Derive the binary critic and trace a negative bank.

**Math.** Let P be the joint feature law and Q the product of marginals. With K negatives per positive maximise E_P log h + K E_Q log(1-h). Differentiate pointwise to get h=P/(P+KQ) where defined. Show how a projected similarity parameterises the critic and why cached negatives approximate Q.

**Resources.** [crd](https://arxiv.org/pdf/1910.10699) pp. 3-4 sec. 3.1 Eqs. 4-7, 10 and 18-19 for class priors, objective and critic, p. 6 Table 1 for evaluation.

**Figures.** Plot optimal h against P/Q for K=1 and 16.

**Boundaries.** Contrast infonce's single index with this binary task. CLIP-KD uses CRD for a different distribution loss.
