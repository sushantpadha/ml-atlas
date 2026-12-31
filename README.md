<img src="assets/icon.svg" alt="" width="48" height="48">

# ML Atlas

ML Atlas is an interactive book about machine learning, organised as a map from mathematical foundations and classical methods to deep learning, transformers and GPU computing.

It started as a way to learn the ideas behind a TinyCLIP reimplementation and see how they fit together. The goal is to understand why a method was needed, rederive it from a small example, and recognise the same idea in another setting. That also means being able to estimate what it costs to run and predict what breaks when an assumption changes.

The map shows what to read first and where ideas recur. The TinyCLIP tour follows one route through the book and puts those ideas to work in a model compression experiment.

The book is still in progress. Agents help research, draft and check chapters, and the project owner sets the learning goals and signs off after reading. The [book plan](book/book-plan.md) shows what's planned and how far each chapter has progressed.

## Run locally

Install Node.js 22 and run these commands in the checkout.

```sh
npm ci
npm run dev
```

Open the URL Vite prints. Search for a chapter, choose a part on the map, or turn on the TinyCLIP tour to follow its numbered stops.

Run `npm run check` to verify the types, graph, citations, generated plans, chapter examples and production build. For the Python examples, set `AIML_VENV_PATH` to a Python environment with NumPy and PyTorch. The checks use `.venv` when present and fall back to `python3`. Run `npm run browser` with Chrome installed to test the production build at phone and desktop widths.

Production builds cache the book after the first visit over localhost or HTTPS. Reading progress and notes are stored in the browser for that origin. Export a JSON backup before clearing site data.

## Work on the book

Start with the [repository map](MAP.md) to find chapter plans, sources and code. The [chapter workflow](docs/workflow.md) explains how chapters are written and checked. The [writing guide](docs/style/writing.md) describes what each chapter should teach, and the [roadmap](https://github.com/sushantpadha/ml-atlas/issues/31) tracks upcoming work.
