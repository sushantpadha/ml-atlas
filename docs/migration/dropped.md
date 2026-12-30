# Lines that did not move into a chapter-plan

Issue #13 moved `docs/SPINE.md` and `.sources/frames/` into `book/chapter-plans/`. This page lists every line that stayed out, copied exactly. Blank lines are not listed.

## Notes that explain the old plans

They apply to many plans at once, so no single plan holds them. Whoever trims the plans of Parts 4, 5 and 8 needs them.

~~~text
These plans for Parts 4, 8 and 5 were made for shorter chapters. Their math, page references and boundaries still help. Page numbers count PDF sheets from 1. Each lowercased paper id names a copy at `.sources/<id>/paper.pdf`. Use ledger ids `kd` for hinton and `transformer` for attention.
Use [SimCLR](https://arxiv.org/pdf/2002.05709), [FaceNet](https://arxiv.org/pdf/1503.03832), [CPC](https://arxiv.org/pdf/1807.03748), [MoCo](https://arxiv.org/pdf/1911.05722), [CLIP](https://arxiv.org/pdf/2103.00020), [SCAN](https://arxiv.org/pdf/1803.08024), [debiased](https://arxiv.org/pdf/2007.00224), [SigLIP](https://arxiv.org/pdf/2303.15343) and [LLaVA](https://arxiv.org/pdf/2304.08485).
Use [tiny](https://arxiv.org/pdf/2309.12314), [clipkd](https://arxiv.org/pdf/2307.12732), [vit](https://arxiv.org/pdf/2010.11929) and [mixed](https://arxiv.org/pdf/1710.03740). Code paths start at [repo ad981bf](https://github.com/wkcn/TinyCLIP/tree/ad981bf308f007c4a47c1b34786cc90bbfd2c43c), cached in `.sources/repo/TinyCLIP`. These are source readings. No training results have been measured here.
~~~

The frames opened with a note on their conventions. It is in each plan that took lines from such a frame. These two notes belong to frames whose lines were all in `SPINE.md` already. Their plans use "ours" and "not opened" in the same sense.

~~~text
Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a step or number computed for this frame. "Not opened" marks a source named from memory.
Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a step or number computed for this frame. "Not opened" marks a source named from memory. Results shared between these chapters are proved in the first one listed.
~~~

## Anchor table

Each satellite in this table now has a `coveredBy` edge to its anchor. The edges do not keep these details:

- The qualifiers "in part" and "then", and the prose about the order of the hardware chapters.
- The `flashattention` row names most of its chapters in words, so only `online-softmax` got an edge. The attention tiling chapters, `triton` and the later FlashAttention versions have none.
- An anchor with nothing to cover, such as `mle`, has no edge.

~~~text
| Cluster | Anchor | Covers the core of |
| --- | --- | --- |
| Optimisation and information | `gradients` | `curvature` |
| | `cross-entropy` | `entropy` in part, `kl`, `priors-map` |
| | `mle` | |
| | `sgd` | `momentum`, `decay` |
| | `adam` | `adamw`, `warmup` |
| | `backprop` | `chain`, `checkpointing` |
| | `initialisation` | `activations`, `residual` |
| | `batchnorm` | `layernorm` |
| Classical learning | `linear` | `projections`, `least-squares`, `ridge`, `lasso` |
| | `logistic` | `discriminative-generative`, `gda` |
| | `softmax` | |
| | `svm` | |
| | `kernels`, `kernel-approximation`, `ntk` | |
| | `generalisation` | `recipe`, `bias-variance-tradeoff`, `double-descent`, `regularisation` in part |
| Transformers | `attention` | `scaling`, `bahdanau-attention`, `kernel-regression` |
| | `embeddings` | `tokens`, `tokenisers`, `bpe`, `word2vec` |
| | `positions` | `rope` |
| | `block` | `heads`, `transformer-mlp`, `rmsnorm`, `swiglu` |
| | `gpt` | `bert`, `masks` |
| | `decoding` | `decoder-sampling` |
| | `vit` | `deit` |
| | `kv-cache` | `mqa`, `gqa`, `mla`, `prefill-decode`, `sliding-window` in part |
| | `linear-attention` | `state-space-models`, `hybrids`, `sparse-attention`, `sliding-window` in part |
| | `moe` | `expert-parallel` |
| Scale and reinforcement | `chinchilla` | `pretraining-data`, `kaplan-scaling`, `scaling-after-chinchilla` |
| | `evaluation` | `contamination`, `emergence`, `frontier-today` |
| | `training-compute` | `algorithmic-progress`, `compute-milestones`, `flops-dollar`, `power` |
| | `policy-gradients` | `ppo` |
| | `rlhf` | `sft`, `lora`, `reward-models`, `constitutional`, `dpo` in part |
| | `test-time-compute` | `chain-of-thought`, `self-consistency`, `verifiers`, `process-rewards`, `search`, `o1-generation` in part |
| | `grpo` | `rlvr`, `r1-generation` in part |
| Serving | `long-context` | `rag`, then `agents-tools` |
| Contrastive and multimodal learning | `infonce` | `infonce-bound` and `noise` |
| | `representation` | `triplet`, `metric-learning`, `simclr`, `moco`, `dino`, `masked-image`, `augmentation` |
| | `temperature` | |
| | `clip` | `zero-shot`, `metrics`, `siglip`, `noise` |
| Change the student | `redundancy` | `magnitude`, `lottery`, `structured`, `learned-masks`, `factorisation` |
| Teach the student | `soft-labels` | `t-squared`, `families`, `decoupled` |
| | `fitnets` | `transfer`, `relational`, `crd`, `patient` |
| | `on-policy` | `sequence-kd`, `reverse-kl`, `traces` |
| Combine the choices | `affinity` | `clip-kd`, `inheritance`, `stages`, `mobileclip` |
| Store and run it | `ptq` | `formats`, `qat`, `precision` |
| GPUs and memory | `profiling` | Time a step through `throughput`, `cpu-gpu`, `simt`, `warps`, `memory`, `bandwidth`, `arithmetic-intensity`, `roofline` and `cuda-kernel`. |
| | `gpu-tiled-matmul` | `naive-matmul`, `cache-tiled-matmul`, `shared-memory`, `tensor-cores`, `cuda-blocks`, `synchronisation`, `coalescing` and `occupancy` |
| | `flashattention` | The attention tiling chapters, `online-softmax`, the Triton worked example and the later versions |
| | `precision` | Fit a step with `loss-scaling`, `checkpointing`, `accumulation` and `effective-batch`. |
| | `zero` | Scale a step through `interconnects`, `collectives`, `data-parallel`, `zero` and `fsdp`, then choose `tensor-parallel`, `pipeline-parallel` or `expert-parallel` by what needs to move. |
~~~

## Introduction to the spine

It explained anchors, satellites and where to find packs and statuses. `docs/migration/map.md` describes the new layout.

~~~text
# Chapter spine
The plan for what each chapter contains. `docs/briefs/gather.md` says how entries are made.
## How the book is organised
The graph splits subjects finely, and a survey paper covers what several graph chapters share. So the plan has two kinds of chapter:
- An **anchor** is a full survey paper. It holds the shared argument, the main proof and the history.
- A **satellite** keeps its page, and its anchor covers the core of it. It is written later, as a short paper on what is specific to it, and links back for the rest.
Each fact has one home. When two anchors need the same result, the one listed first in the table proves it, and the other states it and links.
A pack, when there is one, is `.sources/packs/<id>.md`. `docs/status.json` holds each chapter's status.
Part 8, the TinyCLIP project, follows the starter tasks and keeps its own plan below.
~~~

## Headings

They grouped the entries. Each plan now has its own file and names its part.

~~~text
## Anchor entries
<!-- anchors -->
## Older entries
### Part 4. Contrastive and multimodal learning
### Batch 1. What counts as a match?
### Batch 2. Language as supervision
### Part 8. TinyCLIP
### Batch 3. Evidence and starter tasks
### Batch 4. A reproducible comparison
### Part 5. Model compression
### Batch 5. What can a teacher transmit?
### Batch 6. Relations, targets and views
### Batch 7. Who chooses the next prefix?
### Batch 8. Removing weights
### Batch 9. Compressing two towers together
### Batch 10. Representing weights and updates
## Other chapters
## Part 0. Mathematics
## Part 1. Classical ML
## Part 2. Deep networks
## Part 3. Attention and transformers
## Part 6. GPUs and memory
## Part 7. Scale and frontier models
## Existing Part 8 opening
# Foundations frames, second part
# Foundations frames
# Generation frames
# Scale and reinforcement frames
# TinyCLIP
~~~

## Remarks on the order of old work

They described how the entries were batched or packed, and that work is finished.

~~~text
The five entries below are already packed, so they give the framing only. History, proofs, numbers and sources are in `.sources/packs/<id>.md`.
Finish this batch with redundancy at the start of Part 5.
**Batch 4 concludes with this chapter.**
One line of scope for each chapter that has no entry.
~~~
