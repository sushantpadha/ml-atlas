# Migration progress

Read this first when resuming, then issue #12. Update it after every step.

## State

- The book thread finished at `36b0435`. That commit is pushed and tagged `pre-migration`, which is the backup.
- `library/` has 10 linked books and 83 downloaded papers. A record's `file` in `book/sources.json` names a copy that is not in `library/papers/<id>/`.
- #13, #14, #15, #16, #27 and #29 are merged. The library move has run: 2350 files before and after, `.sources/` is gone, and bad copies are in `library/other/bad/`.
- `tools/chapters.ts` runs the chapter scripts in four processes, about two minutes. `initialisation.py` alone takes 90 seconds, so more processes do not help.
- `book/sources.json` has 989 records, one for each work. `findings.md` lists unverified titles and likely wrong links.

## Next

#17 is finished: all nine parts are merged, and one pass fixed problems between them. `findings.md` lists what the owner should decide. `library-missing.md` lists the six cited works we still lack.

#8 is being built on `8-split-app` in its own worktree (Sonnet high). Two Sol reviewers follow.

Issues in this order: #8, #28.

## How to work

- Sonnet builds, Opus takes hard reasoning only, Sol reviews (Codex is back since 16:15 IST, 30 Dec 2026). If Codex runs out, a fresh Sonnet high reviews.
- Use one branch and worktree per issue. Merge and push after each review, then comment on the issue and update this file.
- Each builder commits as it goes, so a stopped session loses little.
