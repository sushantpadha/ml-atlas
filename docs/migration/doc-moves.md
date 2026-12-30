# Where each old rule went

Issue #15 replaced the old docs. Each row is a rule or section of an old file, with its new home or the reason it was dropped. "Verbatim" means the owner's wording was moved unchanged.

## AGENTS.md

| Rule | Now |
| --- | --- |
| Read the brief you were given and what it names | `AGENTS.md`, with step files in place of briefs |
| Without a brief, read `docs/WORK.md`, then the phase list | `AGENTS.md`, which points to `MAP.md` and `docs/next.md` |
| Update the glossary after adding chapters | `docs/steps/check.md` proposes, `docs/steps/publish.md` applies |
| Which doc to read for writing, the app and reasons | The task table in `MAP.md` |
| Recover a session | `AGENTS.md` |
| The list of npm commands | `AGENTS.md` keeps `npm ci` and the checks. Each step names the others where it needs them. `npm run dev` stays in `README.md`. |
| Commit and push only as the brief says, else commit and push `main` | `AGENTS.md` |

## SPEC.md

| Section | Now |
| --- | --- |
| Pointers at the top | Dropped, because `MAP.md` holds them |
| The book: a web app organised around a map, with an optional TinyCLIP route | `docs/app.md`, opening line |
| The book: what it covers, and Part 4 | `docs/decisions.md`, Content, since it is about scope |
| The book: who the owner is | The project and hardware are in `.sources/packs/tinyclip.md`. The reader is in `docs/style/writing.md`, which the owner approved later. |
| The book: five things every chapter trains | Dropped as a repeat. "The idea" in `docs/style/writing.md` asks for all five: the problem, rederiving, the same idea under another name, costs, and what breaks. |
| Limits: static site, no backend, no placeholder prose | `docs/app.md` |
| Limits: the site stays private until issue #5 | `docs/decisions.md`, which already said it |
| The map | `docs/app.md`, verbatim, except the line on edge kinds, corrected below |
| The map: "Not built" views | `docs/next.md` |
| The reader | `docs/app.md`, verbatim |
| Look and feel | `docs/app.md`, verbatim |
| TinyCLIP facts to teach correctly | `.sources/packs/tinyclip.md`, verbatim |
| Starter tasks | `.sources/packs/tinyclip.md`, verbatim |

## docs/WORK.md

| Rule | Now |
| --- | --- |
| One source per rule | Dropped as a rule. `MAP.md` and the style table in `docs/workflow.md` say where each kind lives. |
| Status values | `docs/workflow.md`, Status |
| `npm run progress` after a status change | Replaced by `npm run plans` in each step that edits a plan |
| Models | `docs/workflow.md`, Who does each step |
| Codex sessions do one task, plain `rtk`, no subagents | `docs/workflow.md`, Who does each step |
| `npm run check` after each batch | `AGENTS.md` and `docs/steps/publish.md` |
| `npm run browser` every 5 to 10 chapters | `docs/steps/publish.md` |
| Worktrees: who gets one, creating, cleaning up | `docs/workflow.md`, Coordinate |
| Worktrees: `npm ci` and `AIML_VENV_PATH` | `AGENTS.md` |
| Remotes, force pushes, deployment | `docs/workflow.md`, Coordinate |
| Records: decisions and blocked work | `docs/workflow.md`, Coordinate. Blocked work goes to `docs/next.md`. |
| Pipeline 1, topic | `docs/next.md` and `docs/workflow.md`, Coordinate |
| Pipeline 2 to 4, plan, pack, write | `docs/steps/scope.md`, `docs/steps/research.md`, `docs/steps/draft.md` |
| Pipeline 5, integrate | `docs/steps/publish.md` |
| Pipeline 6, review | `docs/steps/check.md` and `docs/steps/review.md` |
| Pipeline 7, deep technical review | Its three questions are `docs/steps/review.md`, Goal. The separate stage is dropped, because the approved workflow has seven steps. |
| Practice on request | `docs/steps/connect.md` |
| Integrate: only the coordinator edits shared files | `docs/steps/publish.md` |
| Integrate: merge, apply entries, commit, push, clean up | `docs/steps/publish.md` |
| Integrate: plan and exercise entries applied by the coordinator | Dropped. Each chapter now has its own plan and exercise file, so Scope and Connect edit them. |
| Integrate: add a new chapter to `book/order.yaml` | `docs/steps/scope.md`, because the checks reject a plan that is not listed |
| Integrate: set `drafted` | `docs/steps/draft.md`, because the checks reject text with status `planned` |
| Bibliography: hook, merges, tracked files, titles, removals | `docs/steps/publish.md`, Bibliography |

## docs/STYLE.md

| Section | Now |
| --- | --- |
| The idea | `docs/style/writing.md`, verbatim |
| Where drafts go wrong, with the before and after example | `docs/style/writing.md`, verbatim |
| Form, with lengths and satellites | `docs/style/writing.md`, verbatim |
| Sources: write from the pack | `docs/steps/draft.md` |
| Sources: ranking, open before citing | `docs/style/sources.md`, Which to use |
| Sources: paraphrase and cite at the claim | `docs/style/mdx.md`, Citations, verbatim, because Draft loads that file |
| Sources: disagreement, dated claims, derivations of ours | `docs/style/writing.md`, Accuracy, verbatim |
| Figures | `docs/style/figures.md`, verbatim |
| MDX: blocks and rules the check misses | `docs/style/mdx.md`, verbatim |
| Last step | `docs/style/writing.md`, verbatim |

## docs/DECISIONS.md

| Section | Now |
| --- | --- |
| Workflow | `docs/decisions.md`. The first line names the new files and the approved role of Astra. |
| Content | `docs/decisions.md`. The line on prompts now says Connect considers them, in place of a later pass. |
| App | `docs/decisions.md`, unchanged |

## docs/BLOCKED.md

| Section | Now |
| --- | --- |
| Blocked work, none recorded | `docs/next.md` |

## docs/briefs/coordinate.md

| Rule | Now |
| --- | --- |
| Do no reviewing or writing yourself | `docs/workflow.md`, Coordinate |
| Up to 3 related chapters per agent | `docs/workflow.md`, Coordinate |
| A full survey gets its own writing agent | `docs/steps/draft.md` |
| One worktree per agent, and the prompt | `docs/workflow.md`, Coordinate. The setup part of the prompt is in `AGENTS.md`. |
| Spot-check one fix per batch | `docs/steps/publish.md`, step 1 |

## docs/briefs/gather.md

| Rule | Now |
| --- | --- |
| Goal: writing takes no research or scope decisions | `docs/steps/scope.md` and `docs/steps/research.md` |
| Frame related chapters together | `docs/steps/scope.md` |
| Frame: essence, question, sections, appendix, neighbours | `docs/steps/scope.md`, in the shape of the approved chapter-plan |
| Frame: main result with conditions and proof idea | The plan marks the topic. The statement and proof go to the pack, `docs/steps/research.md`. |
| Frame: which sources to pick | `docs/steps/scope.md`. The pages go to the pack. |
| Frame: open points | `docs/steps/scope.md`, Return |
| Think first about the centre, use books to check | `docs/steps/scope.md`, step 1 |
| Pack: contents, order, length | `docs/steps/research.md` |
| Pack: figures count and size | `docs/style/figures.md` |
| Pack: a link and page for every fact, five-line summary | `docs/steps/research.md` |
| At most 3 pack sessions at once | `docs/workflow.md`, Coordinate |
| Sources: the PDF tool, books, where to save, no web summaries | `docs/style/sources.md` |

## docs/briefs/write.md

| Rule | Now |
| --- | --- |
| Starts when the owner says so | Dropped. `docs/next.md` sets the order of work. |
| Session sizes | `docs/steps/draft.md` |
| 1, write from pack and plan, and return what to check | `docs/steps/draft.md` |
| 1, writing with no pack | Dropped. The approved workflow puts Research, or a survey's pack, before every Draft. |
| 2, light style review by a cheap model | Dropped. Review handles prose, and Check and Review never use a Light model. |
| 3, verify, write the script and review file, propose entries | `docs/steps/check.md` |
| 3, restore claims a style edit changed | `docs/steps/review.md`, Meaning |
| 4, integrate | `docs/steps/publish.md` |
| 5, owner reads, and feedback goes to the matching rule | `docs/steps/publish.md`, step 8 |
| Satellites: the survey's pack, keep links and examples | `docs/steps/draft.md` |

## docs/briefs/review.md

| Rule | Now |
| --- | --- |
| What to read, and what to leave closed | `docs/steps/check.md`, `docs/steps/review.md`. "Never read `sources.json` whole" is in `docs/style/sources.md`. |
| One chapter at a time, with a commit each | `docs/steps/check.md`, `docs/steps/review.md` |
| 1, facts, and `Check <id>` | `docs/steps/check.md` |
| 2, voice, and `Rewrite <id>` | `docs/steps/review.md` |
| 3, meaning | `docs/steps/review.md` |
| Leave the bibliography to the coordinator | `docs/steps/publish.md` |
| What to keep | `docs/steps/review.md`. A0, A1 and Data are in `docs/style/mdx.md`. |
| The review file and its `PASS` or `FAIL` line | `docs/steps/check.md`, with the second verdict in `docs/steps/review.md` |
| Return entries for the shared files | The review file holds them, `docs/steps/check.md` |
| Return a summary under 300 words | The three things to return are in each step. The word limit is dropped, because the owner's global instructions set it for reviewers. |
| Do not push | `AGENTS.md` |

## docs/briefs/glossary.md

| Rule | Now |
| --- | --- |
| Whoever integrates runs it | Dropped. Check proposes and Publish applies. |
| The build collects occurrences | `docs/style/glossary.md` |
| 1, list candidates | `docs/steps/check.md`, Terms |
| 2, choose | `docs/style/glossary.md`, What counts as a term |
| 3, write an entry | `docs/style/glossary.md`, An entry, verbatim |
| 4, check the matches | `docs/steps/publish.md`, step 4, with the remedies in `docs/style/glossary.md` |
| 5, record swept chapters | `docs/steps/publish.md`, step 4 |
| How names match | `docs/style/glossary.md`, verbatim |

## docs/briefs/practice.md

| Rule | Now |
| --- | --- |
| Not scheduled, on request | Dropped. Connect is a step for every chapter. |
| Goal, and add only what helps | `docs/style/exercises.md` |
| Predict | `docs/style/exercises.md`, `prediction` |
| Connect | `docs/steps/connect.md`, step 1 |
| Exercise | `docs/style/exercises.md`, `apply` |
| Voice, and answers verified in the script | `docs/style/exercises.md` |
| Done when every `done` chapter was considered | Replaced by the done test in `docs/steps/connect.md` |

## docs/briefs/references.md

| Rule | Now |
| --- | --- |
| Entry line format and example | Dropped. The app builds the line in `src/BibliographyView.tsx`. |
| Title, authors, publisher, year, unknown values | `docs/style/sources.md`, Propose a source |
| Long titles are cut on display | Dropped. `src/BibliographyView.tsx` does it. |
| Arrows to citing sections | `docs/app.md`, The reader |
| Numbers | Dropped. `checks/bibliography.ts` assigns and guards them, and issue #29 replaces them with ids. |
| Tags | `docs/steps/publish.md`, Bibliography. The full list by site is in `checks/bibliography.ts`. |
| Voice of the page, no horizontal rules | `docs/app.md`, Look and feel |

## .claude/agents/reviewer.md

| Rule | Now |
| --- | --- |
| Follow the named brief and read only what it names | Same file, with step files in place of briefs |

## Rules that lived only in code or in the issue

| Rule | Now |
| --- | --- |
| Edge kinds, direction, `sameIdea` on the later chapter, `coveredBy` | `docs/style/graph-edges.md` |
| Which survey proves a shared result | `docs/style/graph-edges.md`, from `docs/migration/dropped.md` |
| `book/order.yaml` | `docs/steps/scope.md` |
| `pack` must match the pack file | `docs/steps/research.md` |
| `<Section>`, `<Link>`, `<Ref>`, `<Cite>`, links between sections | `docs/style/mdx.md` |
| Exercise file format | `docs/style/exercises.md` |
| Python samples match the check script exactly | `docs/steps/check.md` and `docs/style/mdx.md` |
| Missing sources | `docs/style/sources.md` |

## Contradictions settled

| Old docs said | Now |
| --- | --- |
| Commit and push (`AGENTS.md`), do not push (`review.md`), commit only (`coordinate.md`) | Every step commits. Only Publish pushes. A lone session on `main` is its own publisher. |
| Deep reviews go in `docs/reviews/<id>.md` (`WORK.md`), or replace that file (`review.md`), or go on an issue (#9) | One file, `docs/reviews/<id>.md`. Check replaces it, Review adds its section, and the first line covers both. |
| The coordinator edits plans and exercises (`WORK.md`), reviewers must not (`review.md`) | The step that owns the content edits the chapter's own files. Publish edits only the shared lists and `reviewed`. |
| The coordinator sets `drafted` (`WORK.md`), while the checks fail as soon as text exists with status `planned` | Draft sets it. |
| `npm run check` on every branch (`write.md`, `practice.md`), while other branches leave the bibliography alone (`WORK.md`) | `AGENTS.md` lists the branch checks, which skip the bibliography. |
| Prompts and exercises are a later pass (`DECISIONS.md`, `practice.md`), against the approved workflow | Connect considers them for each chapter. |
| One agent checks facts and voice (`review.md`), or a cheap model reviews style (`write.md`) | Check and Review are separate fresh sessions, and neither uses a Light model. |
| The writer looks up a missing fact (`STYLE.md`), or returns it (`write.md`) | Draft lists it and Check looks it up. |
| Whoever integrates chooses glossary terms (`glossary.md`), against the approved workflow | Check proposes and Publish applies. |
| Chapter Connections show every edge kind (`SPEC.md`), while `src/main.tsx` shows only two | `docs/app.md` describes the code: `needs` and `sameIdea` there, all eight on the mega map. |
| Eight edge kinds (`SPEC.md`), nine in the plans | Nine. The app shows eight, because `coveredBy` is for planning. |
| `checks/chapters.ts` accepts `<Cite>`, and the app has no such component | Citations are Markdown links. |
