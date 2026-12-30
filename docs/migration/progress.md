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

#8 is on `8-split-app`, in the worktree `/home/dietcoke/.t3/worktrees/ml2/t3-183f7f8d-9f796f6e96f00dab`. The split of `src/`, the theme and the large files are committed up to `4344b10`. A few stylesheet moves are uncommitted there. Sol finishes it from here.

Issues in this order: #8, #28.

## How to work

- Sol finishes the work, with Helium or Luna for bounded jobs. Use no Claude agents: the owner asked for this on 31 Dec 2026 to save usage.
- Use one branch and worktree per issue. Merge and push after each review, then comment on the issue and update this file.
- Each builder commits as it goes, so a stopped session loses little.
