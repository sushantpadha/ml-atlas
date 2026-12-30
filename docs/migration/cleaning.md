# Cleaning a chapter-plan

A clean plan says what the chapter covers and where to look, and leaves out the details. Match `target-chapter-plan.md`. `linear`, `moco` and `ridge` are finished examples. `MAP.md` gives the paths.

**Read** the old plan, the chapter text, the pack if there is one, the part-plan and `docs/style/graph-edges.md`. For Parts 4, 5 and 8, also read the first notes in `dropped.md`. An old plan may have a second "to trim" section, `## Old frame lines that differ`. Read it too.

1. **Scope.** The finished text decides what the chapter covers. If the old plan lists a topic the text lacks, leave it out of Topics, add it to "Topics the text lacks" in your findings file.
2. **Essence.** Merge the two versions into one or two exact sentences without LaTeX. Check each claim against the text's core statement. Say what the method does and what that achieves, with any condition. Avoid "Add the squared norm". If the text contradicts a sibling chapter, write what is true of both and report the sentence.
3. **Question.** Keep it unless the old plan has a sharper one or the text contradicts it. It is plain text too.
4. **Topics.** `npm run plans` writes Topics and Appendix for a written chapter. Add ` (main result)` to one topic. It is the section that proves the core statement, or explains the step the method depends on. For an unwritten chapter, write the topics as `docs/steps/scope.md` says.
5. **Left to other chapters.** List three to eight lines of `id: what it owns`. Start from the old Neighbours or Boundaries and the links in the text. An old owner may be stale, as `infonce-bound` now holds the information bound that old plans give to `infonce`. Confirm each in the other chapter's text, or its plan if unwritten. If two texts prove one fact, name the owner here and report the cut for the other text. Do not edit the text.
6. **Graph-edges.** `needs` holds only what the reader must know first. A link or comparison is not enough. For each, name the passage that uses it, and remove it if there is none. Compare the tour before and after, since `needs` sets its order. If a tour chapter falls after `results`, add it to the stops in `src/graph.ts`. Add an edge when the text or old plan relies on the relation, as `moco` does with the moving average of `adam`. In your group's plans, add it, rewrite a `why` that does not state the relation and remove a `needs` the reader can do without, then report each change. The `source` must support every claim in the `why`. For a finished plan or another part's, only report.
7. **Old plan.** Sort its details as below, then remove every "to trim" section.

## Keep or drop

Take each formula, number, page and warning in turn, and stop at the first match.

1. The text or pack has it, in any wording: drop it.
2. It says how to write or draw the chapter ("Form", "Figures"), or gives pages of a source the text already cites for that point: drop it.
3. It is a result, a correction to a source, a computed number, or the page behind an uncited claim: keep it.
4. Unsure: keep it, and report it.

Put what you keep in the chapter's own pack. Without one, use the pack it shares or that of its `coveredBy` survey, under `## Notes for <id>`. If neither exists, use `book/packs/part-<n>-notes.md`, with a heading for each chapter. Do not create a pack for a few notes. `tools/graph.ts` would require `pack: true`, and Draft would take it for finished research. The packs of `attention` and `infonce` are named `pilot-<id>.md`. `tools/graph.ts` does not count them, so those two plans keep `pack: false`.

Expect to keep little. All 41 older plans belong to written chapters, and the three pilots left nothing to move.

## Example

Before, in `moco`:

> **Math.** [...] Update key parameters by m times old plus (1-m) times query parameters, 0<=m<1. Unroll to geometric weights. For K divisible by global batch B, replace B keys per step and retain K/B batches in Kd numbers.
>
> **Figures.** Draw an eight-slot FIFO with B=2 and age labels before and after insertion.

After:

> - queue: A queue of past keys
> - momentum: The momentum encoder (main result)

The text derives the update, its unrolled form and the queue size, and has the figure, so all of it is dropped.

## Finish

Write `docs/migration/findings/part-<n>.md` with four lists: topics the text lacks, proposed text changes with file and line, changes to plans outside your part, and open doubts. `part-4.md` shows the form.

Parts are cleaned in parallel, and an edge changes the part-plans at both ends. After a merge, rerun `npm run plans` instead of resolving conflicts in generated files.

Run `npm run plans`, `npx tsx tools/graph.ts` and `npm run plans -- --check`. Commit when each exits zero, and read the exit code itself, since a pipe hides it. Report topics the text lacks, details you kept and where, edges you added, and anything from steps 6 and 7 left open.
