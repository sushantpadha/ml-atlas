---
title: "The matrix that does not fit"
part: 6
tier: standard
status: reviewed
map-parent: attention-io
question: "Which intermediate makes long attention costly in fast memory?"
essence: "The N by N score or probability matrix grows quadratically with sequence length."
graph-edges:
  needs: [attention-io]
  sameIdea:
    - { to: checkpointing, why: "Throw away something large that a small input can rebuild." }
    - { to: low-rank, why: "The scores factor through strips only d_h wide." }
research:
  pack: false
  sources: [flash, ampere]
---

## Topics

- fit: On-chip capacity
- grow: Growth with sequence length
- need: The score matrix as an intermediate

## Old plan, to trim

Compare score storage with on-chip capacity. Attention-tiling avoids storing the square.
