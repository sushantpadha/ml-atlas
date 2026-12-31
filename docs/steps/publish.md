# Publish

This step governs chapter work. For other work, follow [AGENTS.md](../../AGENTS.md).

The coordinating session does this for a batch, on `main`. It is the only step that edits the shared lists (`book/sources.json`, `book/glossary.json`, `book/notation.md`) and the only one that pushes.

**Read:** `book/reviews/<id>.md` of each chapter, and `docs/style/glossary.md`. Read "Propose a source" in `docs/style/sources.md` when a source entry needs correcting.

1. **Confirm.** The first line of each review file starts with `PASS`. Spot-check one reported fix against its source.
2. **Merge** the branches. If a generated plan conflicts, take either side and regenerate it in step 5.
3. **Apply** the proposed source and notation entries. Add new source ids to `research.sources` in the chapter-plan. Set `status: published`. For a worked-solutions update alone, keep the existing status.
4. **Glossary.** Apply the proposed entries. Then read every excerpt from these two commands, and fix each one whose sense differs from the entry's:
   - `npm run glossary -- --hits <entry>...` for new or changed entries
   - `npm run glossary -- --in <id>...` for new chapters, since a new chapter can use an old name in another sense

   Record the chapters with `npm run glossary -- --swept <id>...`, and commit `book/glossary-swept.txt` with the glossary.
5. **Generate.** Run `npm run plans`.
6. **Test.** Run `npm run check`. If it names a chapter link with no record, add the record it prints, after filling in its empty title. An empty title fails the check. Run `npm run browser` (390 px and 1440 px) once per 5 to 10 chapters, or after adding an interactive figure.
7. **Push.** Commit, then `rtk git push origin main`. Remove the merged worktrees and branches as `docs/workflow.md` says. Leave other people's untracked files alone.
8. **Owner reads.** List four or five chapters for the owner to read. The owner sets `done`. Merge lasting feedback into the matching rule in `docs/style/` before drafting the next batch.

## Sources

`book/sources.json` holds one record for each source. The build makes the Bibliography page and its BibTeX from it, and works out which chapters cite each source. "Propose a source" in `docs/style/sources.md` describes a record.

- `npm run bib:check` fails on a chapter link that has no record, and prints the record to add. It reads the files git knows, so add a new file first. `npm run check` runs it, and so does the pre-commit hook on `main`. Merge commits skip the hook.
- A source is core when three chapters cite it, or one chapter cites it three times.

**Done when** every match of a new glossary term has the right sense, the repo checks pass, and `main` is pushed.
