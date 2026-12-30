---
title: "Weight inheritance"
part: 5
tier: full
status: reviewed
tour: true
map-parent: structured
question: "Must the smaller tower start from scratch?"
essence: "Copy a compatible subset of teacher layers and channels before fitting the student."
graph-edges:
  needs: [learned-masks, affinity]
  coveredBy: [affinity]
  sameIdea:
    - { to: gqa, why: "Both start a smaller model from a trained larger one and train it a little further." }
research:
  pack: false
  sources: [tiny, tiny-supp, repo]
---

## Topics

- problem: Initialising from the teacher
- manual: Fixed selection rules
- automatic: Learned selection
- limits: Effects of slicing

## Old plan, to trim

**Core.** A compatible teacher already contains trained filters and layers. Extracting a consistent subset gives the smaller student a starting function, while affinity supplies a way to repair what the cut changed.

**Form.** Heavy. Trace manual and learned selection through one residual block.

**Math.** For teacher depth D and student depth L<=D the released manual rule selects j floor(D/L) for 0<=j<L. Compute 12 to 6 and 12 to 9 explicitly. Keep leading image channels, slice Q,K,V separately and propagate width indices through residuals, norms and projections. Automatic selection gates heads, FFN neurons and shared embedding coordinates before compaction.

**Resources.** Tiny pp. 3-4 sec. 3.2 Fig. 3 for the uniform-layer description, p. 7 Tables 3-4 for controls. Repo src/open_clip/weight_inherit.py 54-61, 81-86 and 101-131 for manual indices, model.py 139-206 and 648-649 for automatic groups.

**Figures.** Draw the two depth selections and matching channel cuts on both sides of a skip.

**Boundaries.** Use structured and learned-masks. The first nine layers survive 12 to 9. A sliced model need not preserve the old outputs, especially when normalisation width changes.
