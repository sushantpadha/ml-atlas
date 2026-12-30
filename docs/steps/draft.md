# Draft

Turn the pack into a chapter. A full survey gets its own session. Up to three short pages can share one.

**Read:** `book/chapter-plans/<id>.md`, `.sources/packs/<id>.md`, `docs/style/writing.md`, `docs/style/figures.md`, `docs/style/mdx.md` and `src/notation.md`. When rewriting, also read the old `book/chapters/<id>.mdx`. For a satellite, read the relevant part of its survey's pack. The style docs are enough, so leave the model chapters closed.

**Write:** `book/chapters/<id>.mdx`.

1. Write every planned topic, in the plan's order and with its section ids.
2. When the pack lacks a fact, leave the claim out and list it for Check.
3. When rewriting, keep the old text's links and examples.
4. Set `status: drafted` in the plan and run `npm run plans`. Commit `Draft <id>`. The branch checks fail until Check adds the script.

**Return** the numbers and derivations to confirm, and the facts the pack lacked.

**Done when** every topic is written and the numbers to confirm are listed.
