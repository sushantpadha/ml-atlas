---
title: "Top-1 and recall at K"
part: 4
tier: full
status: reviewed
tour: true
map-parent: zero-shot
question: "What counts as success when several captions fit?"
essence: "Top-1 accuracy is the share of images whose highest-scored class is correct, and recall at K is the share of queries with at least one relevant item among their first K results. Recall figures can be compared only when the query direction, the gallery, the relevance labels and the tie rule all agree."
graph-edges:
  needs: [zero-shot, generalisation]
  coveredBy: [clip]
  sameIdea:
    - { to: nearest-neighbours, why: "Both look at the K items closest to a query. Nearest neighbours lets their labels vote, and recall at K asks only whether one of them is relevant." }
research:
  pack: false
  sources: [scan, clip]
---

## Topics

- problem: Relevance with several valid answers
- define: Top-1 accuracy and recall at K (main result)
- example: A small gallery in two directions
- report: Gallery size and reporting

## Left to other chapters

- zero-shot: building the classifier from text
- generalisation: why test images are held out from all choices
- data: keeping image identities when captions become pairs
- noise: valid captions that training marks as wrong
- nearest-neighbours: prediction from the closest stored examples
