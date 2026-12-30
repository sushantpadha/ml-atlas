PASS (tier standard, anchor in book/chapter-plans/test-time-compute.md)

Checked: coverage figure, budgets and cost threshold (script); Snell et al. (sections 1-3, 5-7, figure 1), Brown et al. (section 1), Wang et al. (section 3) and Schaeffer et al. (schematic and theorem statements) against the extracted texts.

Fixed: Snell et al. chose method and settings by difficulty at a fixed per-question budget and did not move samples between questions; their difficulty estimate (2048 samples per question) is now stated as uncounted; the pretraining comparison now carries its conditions; removed "until a few years ago there was little to do".

Added claims: closed form and asymptote of the uncovered share for density b p^(b-1) (script), credited to Schaeffer et al.; accuracy = coverage times selection; Brown et al. 82.9% to 98.44% against 40.50% to 41.41%; greedy allocation (script); one exercise.

Scope: a rewrite of the existing chapter, not the full old plan outline (serial computation, step checking and trained long chains are only linked).

Unverified (minor): the standard 6 and 2 operations per weight and token are taken from Snell et al. section 7.

Where to look: npm run check and browser not run; figure labels at 390 px. New source: schaeffer-monkeys.

Strict review (issue #9, 2026-12-30): introduced the five-sample example, renamed a reused symbol and one section title.
