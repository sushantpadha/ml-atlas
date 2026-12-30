# Decisions in force

Replaced decisions live in git history. When a choice changes, edit its line here.

## Workflow

- `docs/next.md` holds the order and `docs/workflow.md` the model roles. Astra is kept for disputed or very technical topics because its limits run out. (2026-12-30)
- A full survey gets its own writing session, and up to three short pages share one, to keep the context lean. (2026-12-30)
- A chapter unit leaves unrelated app code, CSS and finished chapters alone.

## Content

- The book covers machine learning from the math and the classical methods, through AlexNet, to the frontier LLMs and reasoning models of today, with the GPU and compute story alongside.
- Part 4, Contrastive and multimodal learning, follows visual representation learning through contrastive losses, self-distillation and masked modelling to shared image-text representations and vision-language decoders.
- The reader knows undergraduate ML. Foundational ideas still get full chapters in every part.
- `needs` alone sets reading order. Part headings only group the roots. Compound topics are split where each question has its own derivation. A0, A1 and Data are separate so each can be ticked alone.
- The tour starts with the paired inputs, then visits the block before A0, the loss before A1, then the data, paper and resource budget.
- The reader writes the TinyCLIP implementation. Starter solutions stay protected, including in search and previews.
- Survey papers cover what the graph splits into several small chapters, so a chapter's plan names the anchor that covers its core under `coveredBy`. Strong models frame clusters and cheap ones collect the content before writing starts.
- Connect considers edges, prompts and exercises for each chapter, and may add none. Prompts and revision bullets live in `book/exercises/<id>.yaml`, so they can be reviewed separately.
- Source links on planned nodes are starting points by topic. Verify each claim against a specific section.
- Chapters may include figures from papers, books, blogs and videos with full credit, because the repo and book are private. Our own versions wait for issue #5. Check figure licences before sharing either.
- `npm run check` does not require pseudocode, code or a figure in every tier.

## App

- Notes stay in the browser, with Markdown export for Obsidian and JSON for recovery. No accounts or sync.
- The tour is optional, and following it dims other chapters. Its button names the action, so nobody mistakes the default tree for the tour.
- The Attention to Modern LLMs view is a fixed list of written chapters from Parts 3 and 7 in `src/views.ts`. It skips side branches and earlier parts, because it assumes ML familiarity.
- A saved `tour` value of true or false maps to the tour or to all chapters.
- Chrome caches the static build on first load. Bundled URLs match independently of `Vary`, because the first cache fetch and module requests send different headers. Other requests fall back to the network.
- Searchable chapter text comes from a Vite module. The MDX plugin also compiled raw imports, which broke the outline.
- A link shows the new page only after its chapter file has loaded, so scrolling and note anchors run against the full text. If an update removed the file from the cache, the page reloads once. Search loads the chapter text when its box gets focus.
- On a phone the map outline scrolls with the page, and the selected chapter shows its question and link in place. Touch targets are about 44px. A note on a passage opens over the text, because the notes list sits below the chapter.
- CSS counters number the sections, so titles, notes and search text stay free of numbers.
- Math and code are always visible, which replaced the Intuition, + Math and + Code switch.
- Status colours avoid the tour's teal and meet WCAG AA in both themes.
