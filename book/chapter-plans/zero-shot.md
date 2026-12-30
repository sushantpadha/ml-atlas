---
title: "Zero-shot classification"
part: 4
tier: full
status: published
tour: true
map-parent: clip
question: "How do you add a class without training a new head?"
essence: "A zero-shot classifier takes the text embedding of a sentence about each class as that class's weight row in a shared image-text space, so a new class needs a sentence and no labelled images. Its probabilities are relative to the classes listed, and the wording is part of the classifier."
graph-edges:
  needs: [clip]
  coveredBy: [clip]
  sameIdea:
    - { to: softmax, why: "Zero-shot classification is softmax regression whose class rows are text embeddings of sentences, so no row is fitted to labelled examples." }
    - { to: gda, why: "Both set each class's weights from an average, without gradient descent on a classifier. GDA averages the labelled examples of a class, and zero-shot classification averages the text embeddings of its prompts." }
research:
  pack: false
  sources: [clip]
---

## Topics

- problem: Classifier weights from text
- weights: The zero-shot classifier (main result)
- prompts: Prompts and prompt ensembles
- example: A two-class example
- add: Adding a class and measured accuracy

## Appendix

- distribution-shift: Robustness under natural distribution shift
- concept-frequency: Concept frequency
- transfer-studies: Transfer, scaling, written words and the modality gap

## Left to other chapters

- clip: the two encoders and how they are trained
- softmax: the softmax map and linear classifiers
- metrics: top-1 accuracy and recall at K
- a1: checking class order and preprocessing on CIFAR
- gda: class weights from averages of examples
