---
title: "Relational distillation"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "Can we agree without sharing coordinates?"
essence: "Compare distances or angles between examples in each representation."
graph-edges:
  needs: [families]
  coveredBy: [fitnets]
research:
  pack: false
  sources: [rkd]
---

## Topics

- widths: Comparisons within one network
- distances: Normalised distances
- angles: Angles between triples
- invariance: Similarity transformations
- cost: Cost and degenerate batches

## Old plan, to trim

**Core.** Different widths rule out direct coordinate comparisons. A batch still gives corresponding pairs and triples whose relative geometry the student can reproduce.

**Form.** Heavy. Compare distance and angle losses on a rotated triangle.

**Math.** Divide each pair distance by the network's mean over distinct pairs, assumed positive. For triples take the dot product of unit displacements from the middle example, excluding zero edges. Compare teacher and student statistics with Huber loss. Prove invariance to translation, orthogonal maps and positive uniform scale. Count quadratic pairs and cubic triples.

**Resources.** [rkd](https://arxiv.org/pdf/1904.05068) pp. 3-4 secs. 3.2.1-3.2.2 Eqs. 5-10 for normalisers and penalties.

**Figures.** Draw two similar triangles and a shear with one changed angle.

**Boundaries.** Use families. Do not share a distance denominator across networks or assume a collapsed batch defines an angle.
