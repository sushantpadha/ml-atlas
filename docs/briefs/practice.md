# Practice

Not scheduled. Run after review, when the owner asks.

**Goal.** Make the reader think before they are told, and see each idea as part of one subject.

For each finished chapter, read the chapter, its links in `book/chapter-plans/<id>.md` and `book/exercises/<id>.yaml`. Add only what helps this idea:

- **Predict.** One or two prompts placed just before the answer appears: what comes next, or what changes if we alter this?
- **Connect.** One or two links to earlier topics, each saying what carries over and what differs.
- **Exercise.** Two or three short problems with hidden answers, solvable from the chapter alone.

Keep prompts and exercises in the voice of `docs/STYLE.md`. Verify computed answers in `checks/<id>.py`.

**Done when** every `done` chapter has been considered, answers are verified, and `npm run check` and `npm run browser` pass.
