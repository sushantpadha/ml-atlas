# Part 7 findings

The owner decides on the first two lists. Where `book/packs/part-7-notes.md` holds a detail, the entry says "noted".

## Topics the text lacks

- `chinchilla`: a proof that the best split of a budget is unique. Noted.
- `rlhf`: the law for how far a learned and a true reward rise at a small KL distance, the KL bound for best-of-n, and what a reward fitted to disagreeing labellers ranks. Noted. Also Plackett-Luce rankings.
- `policy-gradients`: the variance-minimising baseline, and the improvement bound behind a KL limit. Noted. Also pathwise gradients and the discounted infinite horizon.
- `grpo`: what a group update is in closed form, what division by the spread does to the weights of prompts, and how far a checker exploit can grow. Noted.

## Proposed text changes

- `reasoning-after-r1.mdx:13`: say that the nine experts are distilled on-policy (Kimi K3, section 4.1.3). The `sameIdea` edge to `on-policy` rests on this.
- `ppo.mdx:52`: the sum is generalised advantage estimation. Name it and cite Schulman et al. (2015), p. 5.
- `ppo.mdx:9`: link Kakade and Langford (2002).
- `reward-models.mdx:7`: it names Bradley and Terry (1952), which was not opened. Open it and link it.

## Plans outside this part

- `mqa`, `gqa`, `mla` and `sliding-window` name `kv-cache` in `coveredBy`. The `kv-cache` text gives each of them one line.

## Open doubts

None. The review settled them.

## Faults in cleaning.md

- Step 6 lets the cleaner add an edge, rewrite a `why` and remove a `needs`. It says nothing about a `coveredBy` or a `sameIdea` that the other text does not support. The review settled both.
- The keep rules do not cover warnings about research, such as a source not opened or a priority not to claim. They were kept under rule 4.
