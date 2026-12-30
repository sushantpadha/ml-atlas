---
title: "Kernels"
part: 1
tier: full
status: done
tour: true
map-parent: recipe
question: "How can a learner compare examples through implicit features?"
essence: "A valid kernel computes an inner product in a feature space without explicitly constructing those features."
graph-edges:
  needs: [dot, recipe]
  sameIdea:
    - { to: svm, why: "The support vector score uses the examples only inside dot products, so a kernel can replace them." }
research:
  pack: true
  sources: [mercer09, aronszajn50, hofmann08, aizerman64, kimeldorf71, boser92, kpca, shs01, argyriou09, ssbd, bishop, murphy, belkin18, bengio-curse]
---

## Topics

- fold: Nonlinear classification with linear models
- shortcut: Kernel functions and feature maps
- valid: Positive semidefinite kernels
- representer: The representer theorem
- solve: Kernel ridge regression and related methods
- bill: Computational cost
- local: Limitations of local kernels
- attention: Relation to attention and neural networks
- limits: Limits and open questions

## Old plan, to trim

Replace explicit feature expansion with pair comparisons. Kernel-regression uses similarities as weights.
