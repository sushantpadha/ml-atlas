---
title: "Read the results"
part: 8
tier: full
status: done
tour: true
map-parent: experiment
question: "Was a gain worth the extra work?"
essence: "Compare held-out retrieval and classification alongside memory, time and variation across runs."
graph-edges:
  needs: [experiment, metrics]
research:
  pack: false
  sources: [tiny, clipkd]
---

## Topics

- question: What would make it worth it?
- record: Fill one column per run
- paired: Pair by seed
- read: Keep three kinds of number apart

## Old plan, to trim

**Core.** A smaller model can improve retrieval yet lose classification accuracy or cost more to train. Pair runs by seed and compare the quality changes against measured resources before choosing a checkpoint.

**Form.** Light. Supply an empty results sheet and a clearly synthetic arithmetic example.

**Math.** Record split, gallery, prompts, top-1, both R@1 and R@5 directions, peak allocated bytes, examples per second and total training time. For n paired runs compute differences d_i, mean and sample SD with denominator n-1 for n>1. Show each difference. Compare warmed inference latency at fixed hardware, dtype and batch separately.

**Resources.** Tiny p. 6 Table 1 for separate tower counts, compute and accuracy, p. 8 Fig. 6 for training cost. Clipkd p. 6 Table 3 for retrieval columns.

**Figures.** Draw a blank quality versus latency plot with preferred corner marked and attach run IDs to the example.

**Boundaries.** Use metrics and experiment. One seed gives no estimate of seed variation. Keep paper values, illustrative numbers and local measurements separate.
