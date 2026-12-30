# Migration progress

Read this first when resuming, then issue #12. Update it after every step.

## State

- The book thread finished at `36b0435`. That commit is pushed and tagged `pre-migration`, which is the backup.
- `library/` has 10 linked books and 83 downloaded papers. Matches are in `library-matches.json`.
- #13, #14, #15 and #16 are merged. #27 (move to `book/`) is being built in its own worktree. After it comes #29, then the plan cleanup with `docs/migration/cleaning.md`.
- After merging #27, run its library script once in the main checkout, since `.sources/` and `library/` are untracked and exist only there.
- For #27: `.sources/esl/esl.pdf` and `.sources/rhul/rhul.pdf` are HTML pages, and `.sources/minderer21/` holds the wrong paper (the right one is in `library/papers/`). `isl` is a different edition in the vault. Set these aside instead of deleting them.

## Next

Issues in this order: #27, #29, #17 with #18 to #26, #8, #28.

## How to work

- Sonnet builds, Opus takes hard reasoning only, Sol reviews (Codex is back since 16:15 IST, 30 Dec 2026). If Codex runs out, a fresh Sonnet high reviews.
- Use one branch and worktree per issue. Merge and push after each review, then comment on the issue and update this file.
- Each builder commits as it goes, so a stopped session loses little.
