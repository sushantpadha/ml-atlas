---
title: "Plan a small experiment"
part: 8
tier: full
status: done
tour: true
map-parent: paper
question: "Which comparison fits in laptop memory?"
essence: "Budget weights, optimiser state and saved activations before choosing a physical batch."
graph-edges:
  needs: [repository, a0, a1, data, precision, checkpointing, accumulation, roofline, adamw, decay, effective-batch]
research:
  pack: false
  sources: [tiny, tiny-supp, repo, mixed]
---

## Topics

- question: One question, one laptop
- arms: Two arms that differ in one place
- ledger: Count the bytes before choosing B
- measure: Measure one warmed update
- accumulate: Accumulation keeps the pool small

## Old plan, to trim

**Core.** A laptop run can test whether soft targets help a fixed student. Keep the physical candidate pool identical across arms and measure peak memory before choosing the batch, since accumulation changes the update without enlarging that pool.

**Form.** Heavy. Give a two-arm protocol, byte ledger and fallback order for the 6 GB laptop and a T4.

**Math.** Count FP32 student weights, gradients and two AdamW moments as 16P bytes for P trainable scalars. Add frozen teacher storage by dtype, saved activations, B squared scores per live matrix and workspace. Measure a full warmed update including optimiser state. Reduce B in both arms if needed. With k equal microbatches average gradients over kB examples but retain B candidates. Compare hard CE with affinity at scale 50 using the same initial weights, crops, split, order, steps and paired seeds.

**Resources.** Mixed pp. 2-3 sec. 3.1 for master-weight alternatives. Tiny p. 7 Table 2 for the intervention. Repo train.py under src/training lines 173-195 for the mixture.

**Figures.** Draw a memory worksheet with explicit unknowns and a B by B grid repeated k times.

**Boundaries.** Recap AdamW moments, decoupled decay, activation recomputation and the bandwidth limit. Freeze the teacher in both arms and report extra teacher time. Never promise a batch fits from parameter counts.
