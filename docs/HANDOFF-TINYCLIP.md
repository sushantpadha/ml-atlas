# TinyCLIP handoff

## Start here

Resume with the core TinyCLIP material. The owner paused prerequisite drafting and asked for the core chapters to be listed first. Their reading order and companion pages are in the [chapter tracker](CHAPTER-TRACKER.md#core-chapters).

1. Run `rtk git status -sb` and `rtk git log -5 --oneline`. Confirm the latest owner direction before resuming any earlier worktree.
2. Follow the [paper walkthrough](../src/chapters/paper.mdx) and [code walkthrough](../src/chapters/repository.mdx) through affinity mimicking, learned masks, weight inheritance and progressive compression. Compare them with the integrated surveys, their source packs and the release at `ad981bf`. Start with the specific checks below.
3. Correct verified inconsistencies in the companion pages and walkthroughs. Keep the shared derivations in the surveys and link to them. Preserve section IDs and leave A0, A1 and Data unsolved. Follow the [writing rules](STYLE.md) and [batch workflow](briefs/write.md).

## State at handoff

- The two survey batches are on private `atlas/main`. Batch 2 landed at `3c2456b`. CLIP, Soft labels, Affinity mimicking and Structured pruning are drafted, as is the Vision Transformer prerequisite. The paper and code walkthroughs and the method companion pages already exist.
- Batch 2 passed `npm run check`, including all 180 chapter scripts and samples, and `npm run browser`. All four batch pages also loaded at 390 and 1440 px with their formulas and figures. The integrated surveys await deep technical review.
- The tour has 24 missing pages. The coordinator requested cancellation of the four Codex draft tasks for maximum likelihood, initialisation, backprop and Adam when the owner paused. The core pass takes priority. Check their worktrees for reusable work when returning to the prerequisite queue. [Missing pages](CHAPTER-TRACKER.md#missing-pages)

## Check the core pages

- Trace the paper's sum of directional losses and the implementation's mean at equal directional weights. Check that the walkthroughs distinguish retained fractions from fractions removed at each stage. TinyCLIP Tables 2 and 3 report 55.5% and 54.0% for apparently similar manual-inheritance runs. Keep each comparison within its table. [Affinity mimicking review](reviews/affinity.md)
- Check the learned-mask and inheritance walkthroughs against the compact weights. The released code folds fractional residual gates into the final projection, although the masked forward omits that factor at the projection. The numerical discrepancy on a trained checkpoint is unknown. Report the main paper's widths of 526 and 511 separately from the supplement's 537 and 508. [Structured pruning review](reviews/structured.md)
- Keep measured throughput tied to each reported configuration. The chapter checks verify arithmetic and toy examples. The paper's training and timing runs have yet to be reproduced, and reuse permission for some figure crops remains open. [Structured pruning review](reviews/structured.md) [Affinity mimicking review](reviews/affinity.md)

## Finish a batch

Use Codex for drafting and technical verification and low-effort Helium for a short, read-only style review. Apply the style findings that improve the argument and check that the core statement has one or two sentences. Run `npm run progress` after changing the ledger, set `AIML_VENV_PATH=/mnt/linuxdata/projects/00-courses/aiml/.venv` for the numerical suite, and run `npm run check` and `npm run browser` before pushing a chapter batch to `atlas/main`. Keep chapter drafts marked `drafted` until deep review. [Repository workflow](WORK.md)
