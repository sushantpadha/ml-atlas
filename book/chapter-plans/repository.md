---
title: "Trace the official code"
part: 8
tier: full
status: done
tour: true
map-parent: paper
question: "Where does a launch flag change a gradient?"
essence: "Follow the launch script through argument parsing into the loss and optimiser."
graph-edges:
  needs: [paper]
research:
  pack: false
  sources: [repo, tiny, tiny-supp, softloss]
---

## Topics

- question: Which loss is the student getting?
- flags: From flag to line
- objective: The objective before pruning
- update: One update, before and after pruning
- synthetic: What the example run cannot show

## Old plan, to trim

**Core.** A loss class alone cannot tell you which gradients the launch script uses. Trace one automatic run through the parser, frozen teacher, candidate gathering and optimiser to identify the objective the student actually sees.

**Form.** Heavy. Give a flag-to-line table and trace one update before and after pruning.

**Math.** With G workers and B local pairs form B by GB logits per direction. Weight each soft CE by w alpha/2 and the mean hard loss by w(1-alpha). Here w=alpha=1, both scales are 50, teacher gradients stop and there is no T squared. Track the separate sparsity term. Eq. 1 sums directions, so its relative scale differs.

**Resources.** Repo script/auto_weight_inherit_100to75.sh lines 1-35 for synthetic input, gathering and scale. Under src/training use params.py 399-429 for defaults, main.py 225-236 for freezing, train.py 173-195, 333-384, 408-409 and 527-530 for mixing, pruning and scale resets. Under src/open_clip use clip_soft_loss.py 29-43 and 70-88 for targets. Tiny p. 5 sec. 4.1 for tau=1/50.

**Figures.** Draw local anchor rows against two workers' keys and mark the detached branch.

**Boundaries.** Preview affinity and learned-masks. The example launch uses synthetic data and 8 x 1024 candidates across devices. Tiny-supp p. 1 Table 8 reports 32,768 for LAION. A parser default alone cannot establish an active loss.
