# Migration decisions

The owner accepted the migration and all 15 decisions on 31 December 2026. The owner waived the second report in [#28](https://github.com/sushantpadha/ml-atlas/issues/28). [#12](https://github.com/sushantpadha/ml-atlas/issues/12) records the original plan.

| # | Decision | Why |
| --- | --- | --- |
| 1 | The glossary stays one shared file, `book/glossary.json`. | A term crosses chapters, and the matcher needs all names at once. |
| 2 | Check proposes glossary entries. Publish applies them. | Parallel agents would conflict in one file. |
| 3 | Part-plans list the terms each chapter teaches. | It shows who owns a term and adds nothing to maintain. |
| 4 | Content moves to `book/` before the plans are cleaned. | Both touch the packs. |
| 5 | An independent agent reviews the pilot plans, and work continues. | The owner approved the pilot format. |
| 6 | The migration kept every chapter. | The migration left editorial changes for a separate decision. |
| 7 | The hidden `.sources/` folder becomes a visible, untracked `library/`. | It already holds about 690 PDFs, so a second folder would split them. |
| 8 | `sources.json` and `bibliography.json` become one list, with one id per source. | A source has up to three names today. |
| 9 | The bibliography page shows ids such as `adamw` in place of numbers such as `1.2.805`. | A number changes when a source becomes core, so it is a second name that can go out of date. |
| 10 | When two surveys need the same result, the earlier one in book order proves it, unless a chapter-plan says otherwise. | The old rule used the order of a table that no longer exists. |
| 11 | Every chapter gets a pack before it is drafted, and Connect is part of the workflow. | It follows from your approved steps. The old docs allowed writing without a pack and ran prompts only on request. |
| 12 | Leftover details from old plans go in the pack, or in `book/packs/part-<n>-notes.md` when a chapter has no pack. | A review file is replaced by the next Check, and a few notes are not a pack. |
| 13 | Planned topics that the finished text lacks leave the plan and go in `findings.md`. | The plan should match the text. |
| 14 | `coveredBy` stays only where the survey holds the chapter's argument. Many of these edges went. | Research skips a chapter with this edge, so a wrong one leaves the writer without facts. |
| 15 | The tour follows the prerequisites in the chapter-plans. | The reader needs each result before using it. |
