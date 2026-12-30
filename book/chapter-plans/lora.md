---
title: "LoRA"
part: 7
tier: standard
status: done
map-parent: sft
question: "How can we train a large layer with fewer gradients?"
essence: "LoRA freezes a pretrained weight matrix and trains a correction written as the product of two thin matrices, so the correction has rank at most their shared width. This trains far fewer numbers, but the frozen matrix must still be stored and a change of higher rank is out of reach."
graph-edges:
  needs: [low-rank, backprop]
  coveredBy: [rlhf]
  sameIdea:
    - { to: pca, why: "Both pass through a few directions. PCA finds them from a table and LoRA trains them on a task." }
    - { to: svd, why: "Both write a low-rank matrix as a product through a narrow middle. SVD finds the best factors for a known matrix, and LoRA trains them on a task's loss." }
    - { to: factorisation, why: "The same two factors can replace a dense layer or train an update while retaining the base." }
  makesPractical:
    - { to: sft, why: "Training two thin factors in place of every weight cuts the trainable numbers and optimiser state, so a large model can be fine-tuned in far less GPU memory.", source: lora }
research:
  pack: false
  sources: [lora]
---

## Topics

- cost: Training one dense layer
- factors: A rank limit on the update (main result)
- gradients: Gradients of the two factors
- start: Initialisation and the first step
- count: Parameters and memory saved
- merge: Merging the update

## Left to other chapters

- factorisation: replacing a deployed matrix by two factors
- low-rank: the best low-rank approximation of a known matrix
- sft: the loss that fine-tuning on conversations minimises
- backprop: gradients through a dense layer
- adam: the optimiser state kept for every weight
