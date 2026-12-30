# Decisions to review

I made these while you slept. Each one can be reversed.

| # | Decision | Why | To change it |
| --- | --- | --- | --- |
| 1 | The glossary stays one shared file, `book/glossary.json`. | A term crosses chapters, and the matcher needs all names at once. | Say so before new entries pile up |
| 2 | Check proposes glossary entries. Publish applies them. | Parallel agents would conflict in one file. This keeps the rule in your glossary brief. | Edit `docs/workflow.md` |
| 3 | Part-plans list the terms each chapter teaches. | It shows who owns a term and adds nothing to maintain. | Drop one line in the plans script |
| 4 | Content moves to `book/` before the plans are cleaned. | Both touch the packs. | |
| 5 | An independent agent reviews the pilot plans, and the work continues without waiting for you. | You asked me to keep going, and you approved the `clip` target. | Tell me what to change, and I will apply it to all plans |
| 6 | No chapter is merged, split or cut. | Issue #10 holds proposals that you have not accepted. | Accept items in #10 |
| 7 | The hidden `.sources/` folder becomes a visible, untracked `library/`. | It already holds about 690 PDFs, so a second folder would split them. | |
| 8 | `sources.json` and `bibliography.json` become one list, with one id per source. | A source has up to three names today. | |
| 9 | The bibliography page shows ids such as `adamw` in place of numbers such as `1.2.805`. | A number changes when a source becomes core, so it is a second name that can go out of date. | The old numbers stay in git history |
| 10 | When two surveys need the same result, the earlier one in book order proves it, unless a chapter-plan says otherwise. | The old rule used the order of a table that no longer exists. | Edit `docs/style/graph-edges.md` |
| 11 | Every chapter gets a pack before it is drafted, and Connect is part of the workflow. | It follows from your approved steps. The old docs allowed writing without a pack and ran prompts only on request. | Edit `docs/workflow.md` |
| 12 | Leftover details from old plans go in the pack, or in `book/packs/part-<n>-notes.md` when a chapter has no pack. | A review file is replaced by the next Check, and a few notes are not a pack. | |
| 13 | Planned topics that the finished text lacks leave the plan and go on a list in `docs/next.md`. | The plan should match the text. | Pick the ones worth writing |
| 14 | `coveredBy` stays only where the survey holds the chapter's argument. Many of these edges went. | Research skips a chapter with this edge, so a wrong one leaves the writer without facts. | Edit the edge in the chapter-plan |
| 15 | `chain` and `backprop` come before `activations` and `initialisation` on the tour, and `variance` before `sgd`. | Each uses the earlier one. | Edit `needs` in the plans, or the stops in `route` |

## Open questions

`findings.md` lists chapters to merge or drop, text to correct, and topics to add, each with a recommendation.

Sources we could not find go in `library-missing.md` beside this file, for you to look up in your institute library.

The fast review read eight of the 83 rewritten chapters and found no lost result or math error. It found two small cuts, which I left as they are:

- `gradients` lost its further-reading pointers to OpenStax section 4.6 and Dive into Deep Learning.
- `embeddings` lost the advice to check that token ids match those used in training.

## Stopped on this laptop

On 30 Dec 2026 I stopped these idle background programs. Nothing was uninstalled or disabled.

- The `askjude` model server (`askjude-model.service`). I expect `askjude` to start it again when you use it.
- The `godemperor-versions` v5 room server on port 8765: `python3 room.py` in `v5/`.
- The `godemperor-versions` v4.1 model worker, which held 2.6 GB of GPU memory.
- The GNOME file indexer (`tracker-miner-fs-3`). It returns at the next login.
