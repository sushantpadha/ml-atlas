---
title: "Triplet loss"
part: 4
tier: standard
status: reviewed
map-parent: representation
question: "How far away should a wrong match be?"
essence: "A margin asks the negative to sit farther from the anchor than the positive does."
graph-edges:
  needs: [representation]
  coveredBy: [representation]
  sameIdea:
    - { to: svm, why: "A margin that switches the loss off once a match is good enough." }
    - { to: metric-learning, why: "The same loss, one match and one stranger with a margin between them." }
research:
  pack: false
  sources: [facenet]
---

## Topics

- margin: Ordering with a margin
- two: Active and satisfied triplets
- mining: Selecting triplets and measured accuracy

## Old plan, to trim

**Core.** A nearest neighbour can win by an arbitrarily narrow gap. Requiring a margin gives a training signal until the positive wins by enough, so sampling decides how often learning occurs.

**Form.** Light. Work one active and one inactive triplet.

**Math.** For anchor a define Dp and Dn as squared distances to positive p and negative n. Expand max(0,Dp-Dn+m) for m>0 on unit vectors into max(0,2a dot (n-p)+m). Semi-hard means Dp<Dn<Dp+m. Show the zero gradient outside the hinge.

**Resources.** FaceNet pp. 3-4 secs. 3.1-3.2 Eqs. 1-4 for the constraint and mining rule.

**Figures.** Plot loss against Dn with Dp=.4 and m=.2, marking both breakpoints of the semi-hard region.

**Boundaries.** Recall the SVM hinge. Metric-learning covers neighbours. Squared and ordinary distance margins differ.
