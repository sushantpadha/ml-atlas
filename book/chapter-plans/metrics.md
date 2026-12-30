---
title: "Top-1 and recall at K"
part: 4
tier: full
status: reviewed
tour: true
map-parent: zero-shot
question: "What counts as success when several captions fit?"
essence: "Check the first class prediction for classification and look for a valid match among the first K retrievals."
graph-edges:
  needs: [zero-shot, generalisation]
  coveredBy: [clip]
  sameIdea:
    - { to: nearest-neighbours, why: "Recall at K asks whether the right match is among the K nearest." }
research:
  pack: false
  sources: [scan, clip]
---

## Topics

- problem: Relevance with several valid answers
- define: Top-1 accuracy and recall at K
- example: A small gallery in two directions
- report: Gallery size and reporting

## Old plan, to trim

**Core.** A class prediction has one reference index, while a retrieved caption can be one of several valid answers. Counting queries with a hit makes the retrieval direction and gallery part of the result.

**Form.** Light. Score one rectangular gallery by hand.

**Math.** Define top-1 as mean indicator of correct argmax. For nonempty relevance sets Rq average the indicator that min rank over Rq is at most K, using one-based ranks and a fixed tie rule. Reverse the relation and recompute over captions. State gallery size, split and averaging unit.

**Resources.** SCAN p. 9 sec. 4 and sec. 4.1 for the hit convention and splits, p. 10 Table 1 for directions. CLIP p. 7 Table 1 for classification.

**Figures.** Draw two images and five ranked captions with unequal reference counts.

**Boundaries.** Recall held-out evaluation. Data preserves IDs. One of five valid hits gives success here, not fractional set recall.
