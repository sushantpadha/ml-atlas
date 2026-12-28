# Interview and design decisions

- Assume undergraduate ML familiarity. Rebuild rusty ideas where they matter. Intuition includes numbers, shapes and enough equations to reconstruct the argument.
- Aim for 8 to 15 minutes at Intuition and 20 to 35 minutes with math and code. Give foundational ideas full chapters across all parts.
- Use a stable left-to-right tree and an optional TinyCLIP tour. Start with the paired inputs. Visit the block before A0, the loss before A1, then the data, paper and resource budget.
- Keep inline notes in the browser. Export Markdown for Obsidian and JSON for recovery. No accounts or sync.
- Add prediction prompts and short revision bullets in a separate teaching pass. Leave the TinyCLIP implementation to the reader. Protect starter solutions, including in search and previews.
- Start with paper, dark ink, serif text and blue-green for the route. Refine the design after the first working slice.
- T3 already had an initial commit and a private ml2 origin. Keep both and track private ml-atlas as atlas/main.
- Part headings group the roots. Only needs imposes reading order. Split compound seed entries where each question has its own derivation, especially optimisers, probability, attention traffic and GPU execution. Split A0, A1 and Data for independent progress. Add a tour introduction, explicit representation learning, kernels and GPU foundations for prerequisite closure. Distinguish decoder sampling from probability sampling. Separate the contrastive batch caveat from accumulation.
- Source links on planned nodes are starting points by topic. Verify chapter claims against specific sections before drafting. Leave timeline dates unset until checked.

- Chrome caches the static build on first load. Match bundled URLs independently of Vary because the initial cache fetch and module requests use different headers. Keep the network fallback for unrelated requests.
- Use a Vite module for searchable chapter text. The MDX plugin also compiled raw imports, which broke the outline. Use AIML_VENV_PATH, a local .venv or python3 for PyTorch verification, in that order.
- The default tree highlights route nodes in teal and numbers them. Following the tour also dims other chapters. Keep that mode optional as requested in the interview. Label the action explicitly to avoid implying an unmarked route.

- Keep prediction prompts and revision bullets in src/revision.ts. They can be reviewed as a separate pass after the chapter derivations. Validate section links in the chapter check.

- Add dot products and matrix multiplication as gradient prerequisites. The derivation uses an angle to compare moves and a matrix product to predict all proposed changes. The tour already visits them first.

- 2026-12-29 priority override (from `docs/FEEDBACK.md`): Skip remaining Part 0 basic math, Part 1 classical ML, and Part 6 GPU/CUDA chapters for now (leave them as `planned` stubs so graph links stay valid). Write **Part 3 (Attention and transformers)** next, starting with `tokens`, `embeddings`, and `attention` (with `scaling` already done), followed by **Part 7 (Scale and frontier models)**. Bundle prediction prompts and linked revision bullets (`src/revision.ts`) into each chapter unit instead of deferring to a separate pass. The TinyCLIP tour and GPU chapters can resume later once the attention-to-modern-LLM spine is done.
- 2026-12-29 lean draft-first workflow (from `docs/FEEDBACK.md`): Draft clean, sourced chapters across Part 3 -> Part 7 first and deepen later. Do not edit unrelated app code, CSS, or already-finished chapters during chapter units. Batch fresh reviewers (5 chapters per reviewer; single-chapter reviews only for hard derivations) and run `npm run browser` once per batch of 5–10 chapters unless introducing a new complex widget. Reset threads every 4–6 chapters to keep context lean.
- 2026-12-29 phased roadmap (settled after merging Part 3 + Part 7 into `main` at `29b7d23`):
  1. Merge `duet/part6-gpus` straight into `main` when ready (append-only conflict resolution; 10 bare-basics GPU nodes remain `planned` stubs).
  2. Add first-principles **Part 1 (Classical ML)** drafting — intuition and basic math grounded from first principles — via Duet on its own branch (`duet/part1-classical`).
  3. Run one focused Opus UI cleanup session (lazy-load MDX chapters to shrink the 4.9 MB `index-*.js` bundle, add an "Attention -> Modern LLMs" view alongside the TinyCLIP tour, fix the `setProgress` closure). Hint it to draw layout/presentation ideas from `~/.agents/skills/big-report-*`.
  4. Run Astra batch verification (`drafted` -> `done`) with 5 chapters/reviewer, dedicated reviews for `rope`, `mla`, `linear-attention`, `policy-gradients`, `ppo`, `dpo`, `grpo`, plus one `npm run browser` pass at 390 px and 1440 px.
  5. Have Astra write a **whole-book spine / planner** (raw source summaries, intended topics, and sub-topic lists expanding `docs/CHAPTERS.md`) so cheaper models can deepen chapters cleanly on demand.
  6. Next drafting wave: Parts **4 (Contrastive/CLIP)**, **5 (Compression/Distillation)**, and **8 (TinyCLIP)**. Remaining Part 0 (basic math) and Part 2 (older deep nets) stay deferred until requested.
  7. Deepen only **`full`** chapters plus ones flagged in `docs/FEEDBACK.md`; keep `short` and `standard` chapters tight by default.
- 2026-12-29 order change: spine first, then Parts 4, 5 and 8, then review. This replaces steps 3 to 6 of the roadmap above. The spine settles sources and scope before cheaper models draft. The three phases run in sequence as separate Astra threads. See `docs/PROGRESS.md`.
- 2026-12-29 UI cleanup: The Attention → Modern LLMs view is a fixed list of 51 written chapters from Parts 3 and 7 in `src/views.ts`. It skips side branches such as sparse attention and leaves out earlier parts, because the priority override assumes ML familiarity. Its numbers and labels are ink. Teal still marks only the TinyCLIP tour, in every view. A saved `tour` value of true or false maps to the tour or to all chapters.
- 2026-12-29 chapter loading: A link shows the new page only after its chapter file has loaded, so scrolling and note anchors run against the full text. If an update removed the file from the cache, the page reloads once. Search loads the chapter text when the search box gets focus.
- 2026-12-29 voice, figures and sources: chapters use the formal `professor` voice, and may include figures extracted from papers, books, blogs and videos with full credit. This replaces "Do not copy figures from papers or blogs" in SPEC.md and the one-page limit on `short` chapters. Text is still paraphrased. The repo and book are private, so check figure licences before sharing either. Rules are in `docs/STYLE.md`.
