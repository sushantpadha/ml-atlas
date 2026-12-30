---
title: "Trace the official code"
part: 8
tier: full
status: done
tour: true
map-parent: paper
question: "Where does a launch flag change a gradient?"
essence: "Reading TinyCLIP's first example script and its defaults shows that the student learns from the teacher's probabilities alone, plus a size penalty until pruning, because a flag the script never sets leaves the ordinary CLIP loss off. The script's data repeats one image and caption, so a run of it teaches nothing about which image goes with which text."
graph-edges:
  needs: [paper, adamw]
research:
  pack: false
  sources: [repo, tiny, tiny-supp, softloss]
---

## Topics

- question: Which loss is the student getting?
- flags: From flag to line
- objective: The objective before pruning (main result)
- update: One update, before and after pruning
- synthetic: What the example run cannot show

## Left to other chapters

- affinity: why the teacher's probabilities are the target, and the gradient
- learned-masks: how the masks choose what to remove
- stages: how the released scripts differ from the paper's schedule
- t-squared: the squared temperature factor
- experiment: a comparison that fits one laptop GPU
