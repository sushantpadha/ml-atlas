---
title: "LoRA"
part: 7
tier: standard
status: done
map-parent: sft
question: "How can we train a large layer with fewer gradients?"
essence: "Freeze the base matrix and learn a low-rank update through two narrow factors."
graph-edges:
  needs: [sft, low-rank, backprop]
  coveredBy: [rlhf]
  sameIdea:
    - { to: pca, why: "Both pass through a few directions. PCA finds them from a table and LoRA trains them on a task." }
    - { to: svd, why: "A narrow intermediate dimension bounds the rank of a product." }
    - { to: factorisation, why: "The same two factors can replace a dense layer or train an update while retaining the base." }
  makesPractical:
    - { to: sft, why: "Low-rank adapter updates cut trainable parameters and optimizer state so full-model fine-tuning fits on far fewer GPUs.", source: lora }
research:
  pack: false
  sources: [lora]
---

## Topics

- cost: Training one dense layer
- factors: A rank limit on the update
- gradients: Gradients of the two factors
- start: Initialisation and the first step
- count: Parameters and memory saved
- merge: Merging the update

## Old plan, to trim

**Core.** Fine-tuning a dense layer normally allocates gradients and optimiser state for every entry. Restricting the update to a low-rank product leaves the base frozen and allows the final update to merge into it.

**Form.** Heavy. Derive both gradients, count state and check merged predictions.

**Math.** In column notation let W be m by n, A be r by n and B be m by r. Set W_eff=W+cBA with c=alpha/r. Rank of the change is at most r. For G=dL/dW_eff derive cB^T G and cG A^T for A and B. With A random and B zero only B can move on the first loss gradient. Compare r(m+n) with mn and merge for fixed adapters at evaluation.

**Resources.** [lora](https://arxiv.org/pdf/2106.09685) p. 4 sec. 4.1 Eq. 3 and the initialisation and inference paragraphs on pp. 4-5 for factors, scaling and merge.

**Figures.** Draw the frozen map and parallel rank-r path with counts for m=n=512,r=8.

**Boundaries.** Recall low-rank factorisation and the chain rule. B names a factor locally. The base matrix can remain full rank and still occupies memory.
