# The app

A web app that is a book, organised around a map. One route through the map is optional: the parts I need for TinyCLIP.

## Limits

- It is a static site with no backend, no accounts and no API keys. It runs offline after the install.
- Leave out sync, an AI chat box, spaced-repetition scheduling, badges and streaks.
- An unwritten node shows its question, idea, sources and research status. Never fill one with placeholder prose.

## Source layout

- `src/main.tsx` starts the app and sets the stylesheet order.
- `src/core/` reads book data and owns routes and browser storage.
- `src/theme/theme.css` defines the light and dark colours. Canvas views read them through `src/theme/canvas.ts`.
- `src/views/` holds the app shell and each page with its styles.
- `src/figures/` holds the interactive figures that chapters import.

## The map

The map is a prerequisite graph drawn as a stable left-to-right tree. Each node has one primary parent, which gives the tree. Extra links appear as thin cross-links when I hover over or select a node. Navigation, reading order, search and progress are generated from `book/chapter-plans/` by `src/core/graph.ts`.

- **TinyCLIP tour.** An optional view with its own numbered order. Every prerequisite of a tour node is also on the tour.
- **How do I get there?** I pick any node and a small prerequisite DAG in the side panel shows its prerequisites (done vs unread without relying on colour alone), with an Expand button for a labelled full view.
- **Mega map.** A shared canvas constellation matching the welcome page with pan and zoom, soft pointer attention, two displayed link kinds (`Needs` and `Related`, merging the other seven while keeping the specific kind and explanation on the hover card). `src/core/graph.ts` keeps all eight kinds, and chapter Connections show `needs` and `sameIdea`. `coveredBy` is for planning, so the app does not show it.
- **State.** Unread, reading, done, and "has my notes" are visible without relying on colour alone. Dotted borders mark unwritten chapters. Dashed borders mark drafts through Connect. Solid borders mark chapters that passed Review.
- **Collapsing.** Any branch collapses and shows how many nodes it holds and how many are done. The other chapters keep their places.
- **URLs.** `/` always opens the welcome page. Brand `ML Atlas` links home. Tabs are `Map`, `Reading`, `Glossary`, `Notation`, `Bibliography`, and `Notes`, highlighting one tab on every page except welcome. Map view, mega, part, selected node, and "How do I get there?" live in the URL.

## The reader

- **Reading.** A single comfortable `74ch` text column (matched on Notation and Glossary), margin notes, a chapter outline, keyboard navigation, and hover previews on links to other nodes. Math and code are always visible. Each chapter shows its word count and reading time. Every chapter shows its [editorial status](workflow.md#status) separately from your reading progress.
- **Ticking.** I can tick sections and chapters. Progress rolls up to the map.
- **Tour chrome.** The map keeps the view switch with `Continue`. Chapters keep the top tour strip and bottom previous/next cards.
- **Bibliography and Glossary.** Bibliography shows each source's id and 3 citing chapters, and collapses the rest. The build makes its list and BibTeX from `book/sources.json` and the book's files, and uses the id as the BibTeX key. Each cited entry links to the chapter sections that cite it. A starting source that only appears in a chapter's Sources list links to that chapter. Glossary has no per-card draft tags.
- **Notes.** I can highlight any passage and attach a note in Markdown with LaTeX. A notes page collects and searches them. Notes export to one Markdown file per chapter for my vault, and notes and progress export together to JSON for backup and import.
- **Note anchors.** Notes must survive edits to the chapter text. Anchor each to its block id plus the quoted text and context. Reattach only unique matches, and list the rest for recovery.
- **Search.** Full text over titles, prose and my notes, offline.
- **Resume and links.** The `Reading` tab reopens the last chapter, and every section has a stable URL.

## Look and feel

It should feel like a beautiful atlas: the map is the chart and the chapters are the plates. Take cues from well-made printed science books, with strong typography, generous margins, precise figures and a restrained palette. Avoid the default AI look of purple gradients, rows of identical cards, emoji icons and glowing glass panels.

- Teal (`--accent`) appears only in the TinyCLIP tour. Other views use ink.
- Icons are the hairline inline SVGs in `src/views/shared/icons.tsx`. Add to that set instead of using Unicode glyphs.
- Keep equations next to the claim they explain, and annotations in the outer margin.
- Design light and dark themes separately with a softer palette, 13px minimum UI text, and spacing instead of row dividers (keeping only the header edge and table header lines). Keep text contrast at WCAG AA, respect reduced motion, and make the map usable by keyboard.
- It must work at 390 px and 1440 px wide. On a phone the map becomes a collapsible outline with the same states, and notes move below the passage.
- On the bibliography page, citation lines are strictly formal. Headings, blurbs and totals are short, plain and practical. Separate items with spacing and type hierarchy, without horizontal rules.
- For UI strings, use the `unslop` and `big-human-docs` skills.
