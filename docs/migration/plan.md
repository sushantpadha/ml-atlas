<!-- Working plan. The issues below get filed after approval. -->
# Moving to the new layout

The final layout is `MAP.md`, and the final process is `docs/workflow.md`. Every agent on this migration reads both and this page before starting. A reviewer who sees only one diff can miss that it breaks the design.

One parent issue holds this page and a checklist. Each row below is a child issue.

| | Issue | After | Builder | Reviewer | Done when |
| --- | --- | --- | --- | --- | --- |
| 1 | **Move plans and exercises into one file per chapter** | Review branches merged | Opus medium | Sol high | The app gets the same chapters, edges, tour order, prompts and recall bullets as before, compared by script. Every line of `SPINE.md` is in a chapter-plan or on a list of dropped headings. |
| 2 | **Generate the book-plan and part-plans** | 1 | Sonnet medium | Sol medium | `npm run plans` writes them, and `npm run check` fails when they are stale |
| 3 | **Rewrite the workflow and style docs** | 1 | Opus medium | Sol high | Every current rule has one new home or a reason for removal. Paths resolve. |
| 4 | **Clean three chapter-plans as a pilot** | 2, 3 | Opus medium | Sonnet high | One from a full plan, one from an older plan and one from a single line match the approved target. You can still change the shape afterwards. |
| 5 | **Clean the chapter-plans, one issue per part** | 4, 6, 6b | Sonnet high | Opus medium | See below |
| 6 | **Move the content into `book/`** | 3 | Sonnet medium | Sol medium | `npm run check` and `npm run browser` pass |
| 6b | **Unify the source list and the bibliography** (#29) | 6 | Sonnet high | Sol medium | One record and one id per source, with nothing lost from the two old lists |
| 7 | **Separate theme from app code** (existing issue #8) | 6 | Sonnet high | 2 Sol, as #8 asks | No color value outside `src/theme/`. Screenshots match in light and dark. |
| 8 | **Review the whole migration** | All | Opus high and Sol high, separately | You | Both have compared the repo with the final layout and followed it to find five things. Their findings are fixed. |

Issues 1 to 4 run one after another, except that 2 and 3 can overlap. Issue 6 finishes before 5 starts, because both touch the packs. In 5, up to three parts can run at once.

## Cleaning chapter-plans

The target is `target-chapter-plan.md`.

| Starting point | Chapters | Work |
| --- | --- | --- |
| Full plan | 38 | Trim it. Merge the two versions of the essence. |
| Older plan | 41 | Move its math, figures and page numbers to the pack, then trim. |
| A few lines of scope | 156 | Add topics. Written chapters take theirs from their section headings. |
| No plan | 6 | Write one from the finished chapter. |

Read `docs/migration/dropped.md` first. It holds the page-number and source conventions of the older plans for Parts 4, 5 and 8, and the rule for which survey proves a shared result. The old anchor table named some chapters only in words, so Part 6 needs `coveredBy` edges for the attention tiling, `triton` and later FlashAttention chapters.

Work from the top down within each part:

1. The Opus reviewer reads the book-plan and part-plan, and applies any reorganisation you accepted in issue #10. This avoids cleaning a plan for a chapter that will be merged away.
2. Sonnet cleans the plans in groups of about ten related chapters. It moves detail to the pack before cutting it.
3. Opus reads all plans of the part together. It looks for facts with two owners or none, missing edges and unclear essences.
4. A final pass reads the book-plan and all nine part-plans, for problems between parts.

| Part | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Plans | 30 | 24 | 23 | 28 | 15 | 28 | 44 | 41 | 8 |

Start with Part 4. It is small and has every starting point except a few lines of scope.

## Details to get right

- The old anchor table becomes 139 `coveredBy` edges. A chapter may have two, as `noise` does with `infonce` and `clip`.
- `coveredBy` is for planning. The reader sees it only if we decide to show it.
- `graph.ts` picks default sources by part and id prefix. Chapter-plans list them in full.
- `sameIdea` has no direction, so the later chapter stores it. Adding a chapter then edits only its own plan.
- `apply` exercises stay in the chapter text. They contain math, which the prediction box cannot render today.
- Compare `.sources/frames/` with `SPINE.md` before removing either, since some lines differ.
- 50 check scripts mention `src/chapters`.
- Issue #9 reads `docs/status.json`. Update its text when that file goes.

## Library

`.sources/` becomes `library/`, as `MAP.md` describes. This happens in issue 6.

- Move `.sources/` contents with plain moves, since git ignores them. The tracked packs go to `book/packs/`.
- Link the books from `/mnt/data/vault/books/`. That folder stays read-only.
- Point `tools/sources.py` at `library/`, and give it a `missing` command that lists sources with no local copy.
- Keep the paper ids, because packs and reviews name them.

## Glossary

The glossary stays one shared file, because a term crosses chapters and the matcher needs every name at once.

| Now | After | In issue |
| --- | --- | --- |
| `src/glossary.json` | `book/glossary.json` | 6 |
| `docs/glossary-swept.txt` | `book/glossary-swept.txt` | 6 |
| `glossary-hits.ts`, `checks/glossary.ts` | `tools/glossary-hits.ts`, `tools/glossary.ts`, still one matcher for the build and the check | 6 |
| `docs/briefs/glossary.md` | `docs/style/glossary.md`. Check proposes entries and Publish applies them. | 3 |
| Nothing | Each part-plan lists the terms a chapter teaches, taken from the first key chapter of each entry | 2 |

`npm run check`, `npm run glossary` and `npm run browser` pass after the move.

## Writing gaps, for later

- 65 written chapters have no prediction or recall exercise, including 42 of the 43 in Parts 4 and 5.
- 54 chapters have no edges besides `needs` and `coveredBy`.
