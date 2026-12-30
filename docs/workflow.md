# Adding a chapter

Work top-down. Settle what the chapter covers, then its structure, then its facts, then its prose.

| | Step | Reads | Produces | Done when |
| --- | --- | --- | --- | --- |
| 1 | [Scope](steps/scope.md) | book-plan, part-plan, chapter-plans of its neighbours | The chapter-plan | Each topic is named, and each shared fact belongs to one chapter |
| 2 | [Research](steps/research.md) | The chapter-plan and its sources | The pack and source figures | Every topic has cited facts, each new source is in `library/`, and gaps are listed |
| 3 | [Draft](steps/draft.md) | The pack | The text | Every topic is written, and numbers to confirm are listed |
| 4 | [Check](steps/check.md) | The chapter-plan, text and pack | `checks/<id>.py`, corrected text, proposed glossary and notation entries, a check verdict | All five checks in its file pass |
| 5 | [Connect](steps/connect.md) | The text and part-plan | Links, graph-edges and exercises where they help | Each kind has been considered. Adding nothing is a valid result. |
| 6 | [Review](steps/review.md) | The finished chapter | Rewritten prose and a review verdict | The argument flows, the voice fits, and the links and exercises help |
| 7 | [Publish](steps/publish.md) | Both verdicts and the proposed entries | A merged branch, updated shared lists, new plans, status `reviewed` | Every match of a new glossary term has the right sense, the repo checks pass, and it is pushed. The owner sets `done` after reading. |

Related chapters go through Scope together. A chapter with a `coveredBy` edge skips Research and uses that survey's pack.

Check answers questions that have a right answer. Review makes judgements. Both write to `book/reviews/<id>.md`, whose first line gives the state: `CHECKED` after Check, `PASS` after Review, or `FAIL` from either. A chapter that fails goes back to the step that owns the fault.

Commits end each step, and only Publish pushes. A step edits its own chapter's files, except that Connect may add an edge to another chapter's plan. Every other shared change, such as a new source record, waits in the review file for Publish.

## Status

The `status` key in `book/chapter-plans/<id>.md` holds it, and `npm run check` compares it with the files.

| Status | Means | Set by |
| --- | --- | --- |
| `planned` | No text | Scope |
| `drafted` | Written, not yet through Check and Review | Draft, or Check when it reopens a chapter |
| `reviewed` | The review file starts with `PASS` | Publish |
| `done` | The owner signed it off | The owner |

For a `drafted` chapter, start with [Check](steps/check.md). If its review file already starts with `CHECKED` for the current draft, continue with [Connect](steps/connect.md). Follow the review file if it starts with `FAIL`.

## Who does each step

| Level | Models | Use for |
| --- | --- | --- |
| Light | Haiku, Helium | Finding files, counting, moving text without changing it |
| Solid | Sonnet high, Sol medium | Work with a clear right answer |
| Strong | Opus medium or high, Sol high, Astra | Decisions about scope, and prose |

| Step | Level | Suggested agent |
| --- | --- | --- |
| Scope | Strong | Opus medium, one group of related chapters per session. Astra for a disputed or very technical topic. |
| Research | Solid | Sonnet medium, one chapter per session |
| Draft | Solid | Sonnet high. Opus medium for a full survey with a hard proof. |
| Check | Solid | Sol medium when Sonnet drafted, Sonnet high when Sol did. |
| Connect | Solid | Sonnet medium |
| Review | Strong | Opus medium. Sonnet high is good enough for short chapters. |
| Publish | Solid | The coordinating session |

Check and Review each start in a fresh session. Neither uses a Light model.

Codex usage is scarce and shared by Astra and Sol. A Codex session does one task from a prepared context, uses plain `rtk` commands and starts no subagents.

## Style docs

A step loads only the ones it needs. Review loads them all.

| Doc in `docs/style/` | Holds | Used by |
| --- | --- | --- |
| `writing.md` | The reader, voice, form, length and common failures | Draft |
| `sources.md` | Which sources to trust, the PDF tool, how to propose an entry | Research, Check |
| `figures.md` | When to copy or draw, captions, size | Research, Draft, Check |
| `graph-edges.md` | What each kind of edge means, and which chapter owns a shared fact | Scope, Connect |
| `exercises.md` | The three kinds, where each goes, and what makes one useful | Connect |
| `glossary.md` | What counts as a term, how to write an entry, how names match | Check, Publish |
| `mdx.md` | Blocks, links, citations, section ids | Draft, Connect, and Check when it edits code or citations |

## Coordinate

A coordinating session chooses the work in `docs/next.md`, starts an agent for each step and does Publish itself. It does no other step. Give each agent up to three chapters that share an argument, except where the table above says one. Run at most three Research agents at once. Start a `reviewer` agent with the model from the table, and this prompt:

> Follow docs/steps/<step>.md for: <ids>. Work in <worktree>. No subagents.

Add what the last step returned.

- **Worktrees.** Only agents that run in parallel get one. A lone session uses a branch for chapter steps and `main` for other work.
  - Create it from the current `main` with `rtk git worktree add -b <branch> ~/.t3/worktrees/ml2/<branch> main`. The Agent tool's `isolation` may branch from the old `origin`.
  - Whoever merges the branch cleans up in the same session: `rtk git worktree remove ~/.t3/worktrees/ml2/<branch>`, then `rtk git branch -d <branch>`. If either refuses, work is uncommitted or unmerged. Save it or report it instead of forcing.
- **Remotes.** The book lives on `atlas`. `origin` is the original T3 project, kept as it is. Force pushes and deployment need the owner.
- **Records.** Put a lasting decision in `docs/decisions.md`. Put missing access, or a problem that survived three attempts, in `docs/next.md`, then move on.
