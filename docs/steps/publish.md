# Publish

The coordinating session does this for a batch, on `main`. It is the only step that edits the shared lists (`book/sources.json`, `book/glossary.json`, `book/notation.md`) and the only one that pushes.

**Read:** `book/reviews/<id>.md` of each chapter, and `docs/style/glossary.md`. Read "Propose a source" in `docs/style/sources.md` when a source entry needs correcting.

1. **Confirm.** The first line of each review file starts with `PASS`. Spot-check one reported fix against its source.
2. **Merge** the branches. If a generated plan conflicts, take either side and regenerate it in step 5.
3. **Apply** the proposed source and notation entries. Add new source ids to `research.sources` in the chapter-plan. Set `status: reviewed`.
4. **Glossary.** Apply the proposed entries. Then read every excerpt from these two commands, and fix each one whose sense differs from the entry's:
   - `npm run glossary -- --hits <entry>...` for new or changed entries
   - `npm run glossary -- --in <id>...` for new chapters, since a new chapter can use an old name in another sense

   Record the chapters with `npm run glossary -- --swept <id>...`, and commit `book/glossary-swept.txt` with the glossary.
5. **Generate.** Run `npm run plans` and `npm run bib`.
6. **Test.** Run `npm run check`. Run `npm run browser` (390 px and 1440 px) once per 5 to 10 chapters, or after adding an interactive figure.
7. **Push.** Commit, then `rtk git push atlas main`. Remove the merged worktrees and branches as `docs/workflow.md` says. Leave other people's untracked files alone.
8. **Owner reads.** List four or five chapters for the owner to read. The owner sets `done`. Merge lasting feedback into the matching rule in `docs/style/` before drafting the next batch.

## Bibliography

`book/bibliography.json` and `book/bibliography.bib` list every source the book's tracked files mention, cited or not. `npm run bib` writes both.

- On `main`, the pre-commit hook runs it and stages the result. Merge commits skip the hook, so run it after merging. Other branches leave these files alone.
- It sees only tracked or staged files.
- `python3 tools/bibliography-titles.py` fills missing titles and needs the network. Read the titles it prints.
- It guesses each entry's `tag` and keeps one you set by hand: `paper`, `book`, `notes` (lectures, tutorials, guides), `docs`, `code`, `blog`, `data` (datasets, benchmarks) or `web` (anything else).
- The hook and the check fail on a removed source. `BIB_ALLOW_REMOVE=1` drops a dead or wrong link.

**Done when** every match of a new glossary term has the right sense, the repo checks pass, and `main` is pushed.
