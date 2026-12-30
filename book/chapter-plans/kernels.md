---
title: "Kernels"
part: 1
tier: full
status: done
tour: true
map-parent: recipe
question: "How can a learner compare examples through implicit features?"
essence: "A kernel is a function that equals the inner product of two inputs in some feature space, which a symmetric function does exactly when it is positive semidefinite, so a linear method can work in that space without computing the features. With a strictly increasing penalty on the norm, every best predictor is a weighted sum of kernels at the training points, however large the space is."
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
- representer: The representer theorem (main result)
- solve: Kernel ridge regression and related methods
- bill: Computational cost
- local: Limitations of local kernels
- attention: Relation to attention and neural networks
- limits: Limits and open questions

## Left to other chapters

- kernel-approximation: a few explicit features in place of the Gram matrix
- kernel-regression: a weighting function that averages nearby targets
- ntk: the kernel that the gradients of a wide network define
- svm: the hinge loss and the margin
- ridge: the squared penalty on the original features
- attention: a softmax over scores between queries and keys
- mlp: features learned from the data
- linear-attention: feature maps that avoid scoring all pairs
