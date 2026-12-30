# Part 7 findings

The owner decides on the first two lists. Where `book/packs/part-7-notes.md` holds a detail, the entry says "noted".

## Topics the text lacks

- `chinchilla`: a proof that the best split of a budget is unique. Noted.
- `rlhf`: the law for how far a learned and a true reward rise at a small KL distance, the KL bound for best-of-n, and what a reward fitted to disagreeing labellers ranks. Noted.
- `policy-gradients`: the variance-minimising baseline, and the improvement bound behind a KL limit. Noted.
- `grpo`: what a group update is in closed form, what division by the spread does to the weights of prompts, and how far a checker exploit can grow. Noted.
- `test-time-compute`: how to share a budget of samples between questions. A question's marginal gain from sample n+1 is p(1-p)^n.
- `agents-tools`: an evaluation of an agent has to state which tools the agent had.

## Proposed text changes

- `reasoning-after-r1.mdx:13`: say that the nine experts are distilled on-policy (Kimi K3, section 4.1.3). The `sameIdea` edge to `on-policy` rests on this.
- `ppo.mdx:52`: the sum is generalised advantage estimation. Name it and cite Schulman et al. (2015), p. 5.
- `ppo.mdx:9`: link Kakade and Langford (2002).
- `reward-models.mdx:7`: it names Bradley and Terry (1952), which was not opened. Open it and link it.

## Plans outside this part

- `mqa`, `gqa`, `mla` and `sliding-window` name `kv-cache` in `coveredBy`. The `kv-cache` text gives each of them one line.

## Open doubts

`coveredBy` edges. No edge of this kind was changed.

- The covering text has no link to `agents-tools` (under `long-context`), `lora` and `constitutional` (under `rlhf`), `pretraining-data` (under `chinchilla`), `process-rewards` (under `test-time-compute`), `o1-generation` (the same), or `algorithmic-progress` and `compute-milestones` (under `training-compute`). For `agents-tools` and `lora` the covering text does not treat the subject at all, so these two edges look wrong.
- `rag` is a long chapter and `long-context` gives it one paragraph. `kv-cache` holds only the decoding bound of `prefill-decode`.

Other edges.

- `speculative-decoding` has `sameIdea` with `monte-carlo` for rejection sampling. The `monte-carlo` text does not treat rejection sampling.
- `paged-attention` has `sameIdea` with `memory` for virtual memory. The `memory` text does not treat virtual memory.
- Three `needs` are marginal: `reward-models` on `sft` (the network is the SFT model), `reasoning-after-r1` on `r1-generation`, and `interpretability` on `attention` (one comparison of attention layers with MLP layers).

Kept or unchecked.

- `rlhf`: the old plan's formula for the true gain was right only when the two rewards have equal spread. The note has the corrected form. Please check it.
- `grpo`: the finite-group identity and the spread weights are ours. A limited search found no source.
- `kv-cache`: the decoding bound is probably published. The search for it is still open.

## Faults in cleaning.md

- Step 6 lets the cleaner add an edge, rewrite a `why` and remove a `needs`. It says nothing about a `coveredBy` or a `sameIdea` that the other text does not support. Both were left and are listed above.
- The keep rules do not cover warnings about research, such as a source not opened or a priority not to claim. They were kept under rule 4.
