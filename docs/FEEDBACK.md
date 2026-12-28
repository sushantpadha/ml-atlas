# Feedback

## 2026-12-29 — Priority shift: skip basic math and GPUs, go straight to Attention -> Modern LLMs

- **Applied (2026-12-29):** Updated build priority in `docs/DECISIONS.md` and `docs/PROGRESS.md`. Dropped the uncommitted `random-variables` WIP (`docs/CHAPTERS.md` plan and `checks/random-variables.py`).
- **New direction:**
  - Assume intro-to-ML familiarity. Do **not** spend units on remaining Part 0 basic math (`random-variables`, `expectation`, `variance`, `sampling`, etc.), Part 1 classical ML, or Part 6 GPUs/CUDA for now. Keep those nodes as `planned` stubs so cross-links continue to work.
  - Go straight to **Part 3: Attention and transformers** (starting with `tokens`, `embeddings`, `attention`, skipping already-done `scaling`, then `heads`, `masks`, `positions`, `transformer-mlp`, `block`, `vit`, `bert`, `gpt`, `tokenisers`, `bpe`, `decoding`, `decoder-sampling`, `rope`, `rmsnorm`, `swiglu`, `mqa`, `gqa`, `mla`, `sliding-window`, `sparse-attention`, `linear-attention`, `state-space-models`, `hybrids`, `moe`).
  - After Part 3, move to **Part 7: Scale and frontier models** (scaling laws, post-training, `sft`, `reward-models`, `policy-gradients`, `ppo`, `rlhf`, `dpo`, reasoning/`chain-of-thought`/`rlvr`/`grpo`/`o1`/`r1`, inference/`kv-cache`/`prefill-decode`/`paged-attention`/`speculative-decoding`, evals, frontier).
  - Include **sources/references, cross-links (`sameIdeaAs` / `leadsTo`), prediction prompts, and revision bullets (`src/revision.ts`)** as part of each chapter unit rather than deferring them to a separate pass.
  - Keep already-finished chapters (`scaling`, `online-softmax`, `tour`, `shapes`, `dot`, `matmul`, `gradients`) intact.
  - **When picking up Claude Duet work:** Check `docs/reviews/` and the branch/PR notes for any chapter marked drafted/unverified. Only promote a chapter to `done` in `docs/status.json` after verifying its Python script on CPU, `npm run check`, browser layout at 390 px and 1440 px, and a fresh reviewer pass.
