# Connect

Join the chapter to the rest of the book, and make the reader think before they are told.

**Read:** `book/chapters/<id>.mdx`, `book/chapter-plans/<id>.md`, `book/exercises/<id>.yaml` if there is one, the part's file in `book/part-plans/`, `docs/style/graph-edges.md`, `docs/style/exercises.md` and `docs/style/mdx.md`.

When adding exercises to a chapter that passed Review, keep its existing checks. If they still cover the text, change the verdict back to `CHECKED` for the next Review. Send changed claims back to Check.

1. **Links.** Link the text to one or two earlier topics where that helps. Each link says what carries over and what differs.
2. **Graph-edges.** Consider each kind. The kind decides which plan stores the edge, which may be another chapter's. Read that plan before you add to it.
3. **Exercises.** Consider each of the three kinds.
4. Set `status: connected` in the plan. Run `npm run plans`. Commit `Connect <id>`.

**Done when** each kind of link, edge and exercise has been considered, computed answers are in `checks/<id>.py`, and the branch checks in `AGENTS.md` pass. Adding nothing is a valid result.
