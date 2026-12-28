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
