---
title: "Progressive compression"
part: 5
tier: full
status: reviewed
tour: true
map-parent: inheritance
question: "Why shrink a model in stages?"
essence: "Intermediate students can recover useful features between pruning steps."
graph-edges:
  needs: [inheritance]
  coveredBy: [affinity]
research:
  pack: false
  sources: [tiny, tiny-supp, repo]
---

## Topics

- problem: Large single cuts
- schedule: Stages, checkpoints and teachers
- cost: Comparison at equal cost
- released: Differences between the released scripts and the paper

## Old plan, to trim

**Core.** A severe cut changes many representations before any can recover. Training between cuts can reduce that disruption, but spending epochs on larger intermediates also changes cost.

**Form.** Heavy. Trace checkpoints and compare equal-epoch with equal-compute controls.

**Math.** Define retained fraction relative to the original prunable count. For 100,75,50,25 percent retained, compute successive removed fractions of the current model as 1/4,1/3,1/2. Separate the teacher supplying targets from the checkpoint supplying weights. Sum per-stage steps times measured step cost. Contrast 47.0 and 49.0 top-1 at two total epochs.

**Resources.** Tiny pp. 4-5 sec. 3.3, Algorithm 1 and sec. 4.1 for abrupt failure, LAION 6/16/16 epochs and YFCC 100% to 50% to 10% retained over two 25-epoch stages, p. 8 Table 6 for the ablation. Repo script/auto_weight_inherit_{100to75,75to50,50to25}.sh lines 8-36 for synthetic six-epoch examples and cumulative sparsity.

**Figures.** Draw retained size against epochs with mask learning and recovery distinguished.

**Boundaries.** Recall inheritance. The 25 points are a schedule choice. The released example commands do not reproduce the paper's data or epoch budget unchanged.
