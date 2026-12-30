---
title: "Read the results"
part: 8
tier: full
status: done
tour: true
map-parent: experiment
question: "Was a gain worth the extra work?"
essence: "Whether a new training target helps is judged from the two runs that share each seed, and whether the student should replace the teacher from their quality and serving cost. Training the student pays off only if it is good enough, cheaper to serve and used for enough queries."
graph-edges:
  needs: [experiment, a1, metrics, variance]
research:
  pack: false
  sources: [tiny, clipkd]
---

## Topics

- question: What would make it worth it?
- record: Fill one column per run
- paired: Pair by seed (main result)
- read: Keep three kinds of number apart

## Left to other chapters

- experiment: the two arms and the memory budget
- a1: the class order, prompts and preprocessing for top-1
- metrics: recall at K, top-1 and the effect of gallery size
- variance: variance and covariance
- paper: the paper's reported numbers
- clip-kd: published comparisons of distillation losses
