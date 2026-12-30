---
title: "Zero-shot classification"
part: 4
tier: full
status: reviewed
tour: true
map-parent: clip
question: "How do you add a class without training a new head?"
essence: "Encode a description of the class and compare it with the image in the shared space."
graph-edges:
  needs: [clip]
  coveredBy: [clip]
  sameIdea:
    - { to: softmax, why: "A class row computed from a sentence needs no training of its own." }
    - { to: gda, why: "Both score an input against one stored row per class. Here the row is an average of examples." }
research:
  pack: false
  sources: [clip]
---

## Topics

- problem: Classifier weights from text
- weights: The zero-shot classifier
- prompts: Prompts and prompt ensembles
- example: A two-class example
- add: Adding a class and measured accuracy
- distribution-shift: Appendix: Robustness under natural distribution shift
- concept-frequency: Appendix: Concept frequency
- transfer-studies: Appendix: Transfer and scaling studies

## Old plan, to trim

**Core.** A new category usually needs fitted weights. A text encoder can supply that weight immediately, and a description can disambiguate a class name such as boxer.

**Form.** Heavy. Build a two-class classifier, then change one prompt.

**Math.** For C classes average unit template embeddings per class and normalise each nonzero mean to form C by d weights W. Score unit image rows by UW^T/tau. Prove equivalence to a bias-free linear head and show how adding a class changes probabilities even when old logits stay fixed.

**Resources.** CLIP p. 6 sec. 3.1.2 for cached weights and pp. 7-8 sec. 3.1.4 for prompt ensembles. Specify the averaging convention in the example.

**Figures.** Draw two prompt vectors, their mean and its unit direction for each class.

**Boundaries.** Leave CIFAR to a1. Zero-shot excludes fitting on target labels. Choosing templates on test scores leaks labels.
