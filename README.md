# ML Atlas

ML Atlas is an interactive book about machine learning for readers who know the mathematical prerequisites and want to reason like researchers. It covers mathematical foundations, classical ML, deep networks, GPUs and frontier models. Chapters start with a problem, show why a first approach can fail, and work through the assumptions and evidence behind the next one. The map shows prerequisites and connections between ideas. The TinyCLIP tour puts those ideas to work in a model compression experiment.

Agents plan, research, write, check and maintain the book. The owner sets the learning goals and signs off after reading. The [roadmap](https://github.com/sushantpadha/ml-atlas/issues/31) sets the order of work. The [book-plan](book/book-plan.md) shows what the book teaches and how far each chapter has progressed.

## Run locally

Install Node.js 22 and run these commands in the checkout.

```sh
npm ci
npm run dev
```

Open the URL Vite prints. Search for a chapter, choose a part on the map, or turn on the TinyCLIP tour to follow its numbered stops.

Run `npm run check` to verify the types, graph, citations, generated plans, chapter examples and production build. For the Python examples, set `AIML_VENV_PATH` to a Python environment with NumPy and PyTorch. The checks use `.venv` when present and fall back to `python3`. Run `npm run browser` with Chrome installed to test the production build at phone and desktop widths.

Production builds cache the book after the first visit over localhost or HTTPS. Reading progress and notes are stored in the browser for that origin. Export a JSON backup before clearing site data.

## Where to change the agent workflow

| To change | Edit |
| --- | --- |
| What agents read first and which commands they run | [AGENTS.md](AGENTS.md) |
| Where agents find plans, sources, figures and code | [MAP.md](MAP.md) |
| The chapter workflow, model choices and handoffs | [docs/workflow.md](docs/workflow.md) and the relevant brief in [docs/steps/](docs/steps/) |
| The intended reader, writing voice and standards for claims, figures and exercises | [docs/style/](docs/style/), starting with [writing.md](docs/style/writing.md) |
| The next project task or field question | The [roadmap](https://github.com/sushantpadha/ml-atlas/issues/31) and [docs/fields.md](docs/fields.md) |
| What a chapter teaches or requires | Its file in [book/chapter-plans/](book/chapter-plans/). Run `npm run plans` to regenerate the book-plan and part-plans. |

[docs/decisions.md](docs/decisions.md) records decisions that apply across sessions. [docs/app.md](docs/app.md) describes the reader app. The repository ignores `library/`, where Research keeps local source copies.

## What a session looks like

Give the agent an outcome and a boundary. For a roadmap task, include the issue. For a known chapter step, give the step and chapter IDs. The coordinator reads [AGENTS.md](AGENTS.md) and uses [MAP.md](MAP.md) to find the entry point when the step is open. A worker with a named step starts with that step's brief and reads the files it names.

### Plan a field or part

> Plan a part on probabilistic modelling and inference. Bring back the teaching order and any decisions that change the book's scope.

The field planner reads [docs/fields.md](docs/fields.md), the [book-plan](book/book-plan.md) and the relevant part and chapter plans. It gives inexpensive workers bounded questions, such as where the book already teaches a shared proof or which failure best motivates the next method. The workers read the relevant plans, chapters or sources and return pointers. The planner proposes the questions, prerequisites and order, brings scope decisions to the owner, and hands the outline to [Scope](docs/steps/scope.md).

### Add or continue a chapter

> Add a chapter on a named topic, or run Check for `infonce`.

For a new chapter, Scope reads the book-plan, the relevant part-plan and neighbouring chapter-plans. For an existing chapter, the coordinator checks its plan status and review verdict to find the next step. Research reads the chapter-plan and sources and writes a pack. Draft reads the pack and writes the chapter. Check reads the plan, pack and text and verifies the derivations, sources and figures. Connect reads the text and part-plan for links and exercises. Review reads the finished chapter and verdict. The [workflow](docs/workflow.md) gives the exact reading list and output for each step.

Chapter workers commit on branches and hand back the files changed, checks run and open questions. The coordinator runs [Publish](docs/steps/publish.md) on `main`, applies shared source, glossary and notation updates, checks the book and pushes it. The owner marks a published chapter `done` after reading.

### Review existing work

> Review these chapters for gaps in their derivations and prerequisite links. Return findings with file and line references.

For a findings-only review, the agent reads the chapter plans, text and existing verdicts, then opens the scripts, packs and sources needed to check each finding. It leaves edits to a follow-up request. For the formal [Review](docs/steps/review.md) step, a fresh worker reads the style docs, notation, chapter-plan, text, exercises, check script and verdict. It checks whether the argument flows and the links and exercises help, preserves checked claims and records `PASS` or `FAIL` in the chapter's review file.
