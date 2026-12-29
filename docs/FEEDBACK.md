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

## 2026-12-29 — Draft-first workflow and tight context limits

- **Applied (2026-12-29):** Updated `docs/WORK.md` and `docs/DECISIONS.md`.
- Write clean, accurate **drafts first** and deepen later. Strictly respect chapter tiers (`short` stays one page).
- **Do not touch unrelated app code, CSS, or finished chapters** during chapter units — keep diffs and context small. Reuse existing figure helpers.
- **Batch verification to save quota:** One fresh reviewer per **5 chapters** (single-chapter review only for hard derivations like `rope`, `mla`, `policy-gradients`, `dpo`, `grpo`, `linear-attention`). Run `npm run browser` once per batch of 5–10 chapters unless adding a new complex widget.
- Start a fresh thread every **4–6 chapters**; rely on repo state for recovery.

## 2026-12-29 — Phased plan after merging Parts 3 & 7

- **Applied (2026-12-29):** Updated `docs/PROGRESS.md`, `docs/DECISIONS.md`, and `docs/WORK.md`.
- Work in planned phases (see `docs/PROGRESS.md`): merge `duet/part6-gpus`, draft first-principles Part 1 (Classical ML) via Duet, run one Opus UI cleanup session (using ideas from `big-report-*` skills), run Astra batch verification + whole-book spine/planner, then Parts 4/5/8, then on-demand deepening.
- Keep Part 0 (remaining basic math) and Part 2 (older deep nets) deferred until explicitly requested.
- Deepening targets `full` chapters plus any explicitly requested here; keep `short` and `standard` drafts tight.

## 2026-12-29 — Formal voice, real diagrams and official sources

- **Applied to the rules (2026-12-29):** `docs/STYLE.md`, `docs/DECISIONS.md` and `docs/WORK.md`. New chapters follow them now. Existing chapters wait for the tone pass in issue #4.
- Most chapters read as bland, too constrained and too distilled. Use more formal and mathematical text, with basic abstractions and technical terms.
- Use more proper diagrams, extracted from papers, videos and blogs.
- The spine must name every resource to use, download what it can and check the books folder. Use and cite official sources, important chapters first.

## 2026-12-29 — Intuition first, and let the idea decide the form

- **Applied to the rules (2026-12-29):** `docs/STYLE.md` and `docs/briefs/`.
- Give rich top-down intuition with emphasis on motivation, then exact math and pseudocode to drive it in. Precise, technical and readable.
- Chapters omit parts they do not need. A simple idea can be an observation, its derivation, the result and its limits.

## 2026-12-29 - Pilot chapter `kernels`

- **Applied to the rules (2026-12-29):** `docs/STYLE.md`. Applied to `kernels`, whose last part became the chapter `ntk`.
- The content is great and the writing is good, but poor in some places. The introduction packs sentences so tightly that they lose continuity, flow and readability.
- Use technical titles, as "The price of comparing every pair" and "The spectrum decides" are written for laymen. Go deeper into the tone of a mathematics professor.
- A long introduction is fine if it gives proper context. Highlight the one or two core lines that hold the whole idea.
- About 30 minutes is the right length for a large chapter.
- Use the books more often, and use efficient tools for OCR. This became `tools/sources.py` and the Sources rules.

## 2026-12-29 - Gather content first

- **Applied (2026-12-29):** `docs/STYLE.md` trimmed to what a writer needs, `docs/briefs/gather.md` and `docs/briefs/write.md`.
- Analyse the spine, then gather high quality content for the important chapters from papers and books. For each: the essence in one or two lines, the sections, and what goes in an appendix, all in `docs/SPINE.md`. Use Opus and Astra judiciously for this.
- Length matters less for now, since chapters can be shortened with appendices later.
- Writers need only the chapter context and slim style rules. Cheap subagents write, and separate ones check the style. The owner reviews by hand for the next few rounds, and a deep review follows later.

## 2026-12-29 - Rules from the owner's own notes

- **Applied (2026-12-29):** `docs/STYLE.md`, `docs/briefs/gather.md`, and the `logistic` and `em` entries in `docs/SPINE.md`.
- The owner approved three habits found in their notes: build a model from its assumptions, separate notions that are easily confused, and say when to use each method.
- Their playful headings, shorthand and "I believe" stay in the notes.
