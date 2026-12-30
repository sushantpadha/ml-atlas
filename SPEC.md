# App and project spec

`docs/STYLE.md` and `docs/briefs/` set how chapters are written. `src/graph.ts` holds the map's contents.

## The book

A web app that is a book, organised around a map. It covers machine learning from the math and the classical methods, through AlexNet, to the frontier LLMs and reasoning models of today, with the GPU and compute story alongside. One route through the map is optional: the parts I need for TinyCLIP.

Part 4, Contrastive and multimodal learning, follows visual representation learning through contrastive losses, self-distillation and masked modelling to shared image-text representations and vision-language decoders.

I am a third-year CS student at IIT Bombay. I am strong in systems and C++ and comfortable with math. I am reimplementing TinyCLIP as a winter project, on an RTX 4050 laptop (6 GB of GPU memory) and Kaggle T4s.

I want to end up knowing this field as if I had always known it. Every chapter should train five things:

1. Say what problem forced each idea to exist, and what people did before it.
2. Rebuild the math from a small picture instead of recalling it.
3. See that two ideas with different names are the same idea.
4. Estimate shapes, parameters, memory and FLOPs before running anything.
5. Predict what breaks when one piece is removed.

## Limits

- It is a static site with no backend, no accounts and no API keys. It runs offline after the install.
- The site and the repo stay private. Copied figures block sharing until issue #5 is done.
- Leave out sync, an AI chat box, spaced-repetition scheduling, badges and streaks.
- An unwritten node shows its question, idea and sources and is marked as planned. Never fill one with placeholder prose.

## The map

The map is a prerequisite graph drawn as a stable left-to-right tree. Each node has one primary parent, which gives the tree. Extra links appear as thin cross-links when I hover over or select a node. Navigation, reading order, search and progress are generated from `src/graph.ts`.

- **TinyCLIP tour.** An optional view with its own numbered order. Every prerequisite of a tour node is also on the tour.
- **How do I get there?** I pick any node and the map lights up its unread prerequisites in order.
- **Zoom.** Zooming in adds detail, from parts to chapters to each node's question and idea.
- **State.** Unread, reading, done, and "has my notes" are visible without relying on colour alone.
- **Collapsing.** Any branch collapses and shows how many nodes it holds and how many are done. The other chapters keep their places.
- **Not built.** A timeline view places the same nodes by year, above a log-scale chart of training compute and a row of the GPUs of each period. Each part opens with a two-page overview that gives its whole story before any detail.

## The reader

- **Reading.** A comfortable text column, margin notes, a chapter outline, keyboard navigation, and hover previews on links to other nodes. Math and code are always visible. Each chapter shows its word count and reading time.
- **Ticking.** I can tick sections and chapters. Progress rolls up to the map.
- **Notes.** I can highlight any passage and attach a note in Markdown with LaTeX. A notes page collects and searches them. Notes export to one Markdown file per chapter for my vault, and notes and progress export together to JSON for backup and import.
- **Note anchors.** Notes must survive edits to the chapter text. Anchor each to its block id plus the quoted text and context. Reattach only unique matches, and list the rest for recovery.
- **Search.** Full text over titles, prose and my notes, offline.
- **Resume and links.** The book reopens where I stopped, and every section has a stable URL.

## Look and feel

It should feel like a beautiful atlas: the map is the chart and the chapters are the plates. Take cues from well-made printed science books, with strong typography, generous margins, precise figures and a restrained palette. Avoid the default AI look of purple gradients, rows of identical cards, emoji icons and glowing glass panels.

- Teal (`--accent`) appears only in the TinyCLIP tour. Other views use ink.
- Icons are the hairline inline SVGs in `src/icons.tsx`. Add to that set instead of using Unicode glyphs.
- Keep equations next to the claim they explain, and annotations in the outer margin.
- Design light and dark themes separately. Keep text contrast at WCAG AA, respect reduced motion, and make the map usable by keyboard.
- It must work at 390 px and 1440 px wide. On a phone the map becomes a collapsible outline with the same states, and notes move below the passage.
- For UI strings, use the `unslop` and `big-human-docs` skills.

## TinyCLIP facts to teach correctly

These were checked on 28 Dec 2026 against `github.com/wkcn/TinyCLIP` and the ICCV 2023 paper (arXiv 2309.12314). Recheck each at the source and cite the file or section.

- Affinity mimicking is a cross-entropy between the student's and the teacher's image-text softmax distributions over the batch. It is computed in both directions and averaged. See `src/open_clip/clip_soft_loss.py`.
- The paper's default temperature is 1/50. The repo's scripts pass `--logit-scale 50`, which sets both student and teacher.
- `--distillation-alpha` defaults to 1.0 and the scripts do not change it, so the ordinary hard-label CLIP loss is off by default. There is no T-squared factor in the code. Explain why Hinton needs it and why this setup does not carry it.
- Manual inheritance keeps evenly spaced layers of the text encoder and the first k channels of the image encoder. Automatic inheritance learns masks over heads, FFN neurons and embedding dimensions.
- Compression runs in stages of about 25% because one large jump trains badly.
- Teach the tension with CLIP-KD (arXiv 2307.12732). Training ViT-T/16 students, it found plain feature MSE (34.2% ImageNet zero-shot) ahead of its contrastive-distribution loss CRD (31.9%), over a 30.6% baseline. FD, ICL and CRD together reached 34.9%. CRD looks close to affinity mimicking, so discuss why the papers could disagree: inherited weights, data and student size.

My starter tasks are A0 (multi-head attention and a pre-LN ViT block, checked against `torch.nn.MultiheadAttention`), A1 (zero-shot CIFAR-10 and CIFAR-100 with OpenCLIP ViT-B/32) and Data (a COCO and Flickr30k `Dataset`). I want to write these myself. Give me the spec, the shapes, the tests and graded hints. Keep any solution behind a reveal that asks me to confirm.
