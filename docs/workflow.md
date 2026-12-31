# Adding a chapter

For chapter work, follow the rules below. For other work, follow [AGENTS.md](../AGENTS.md).

Commits end each step, and only Publish pushes. A step edits its own chapter's files, except that Connect may add an edge to another chapter's plan. Every other shared change, such as a new source record, waits in the review file for Publish.

If the owner names a field and leaves the chapters open, start with [Planning a field](fields.md) before Scope.

Work top-down. Settle what the chapter covers, then its structure, then its facts, then its prose.

| | Step | Reads | Produces | Done when |
| --- | --- | --- | --- | --- |
| 1 | [Scope](steps/scope.md) | book-plan, part-plan, chapter-plans of its neighbours | The chapter-plan | Each topic is named, and each shared fact belongs to one chapter |
| 2 | [Research](steps/research.md) | The chapter-plan and its sources | The pack and source figures | Every topic has cited facts, each new source is in `library/`, and gaps are listed |
| 3 | [Draft](steps/draft.md) | The pack | The text | Every topic is written, and numbers to confirm are listed |
| 4 | [Check](steps/check.md) | The chapter-plan, text and pack | `checks/<id>.py`, corrected text, proposed glossary and notation entries, a check verdict | All five checks in its file pass |
| 5 | [Connect](steps/connect.md) | The text and part-plan | Links, graph-edges and exercises where they help | Each kind has been considered. Adding nothing is a valid result. |
| 6 | [Review](steps/review.md) | The finished chapter | Rewritten prose and a review verdict | The argument flows, the voice fits, and the links and exercises help |
| 7 | [Publish](steps/publish.md) | Both verdicts and the proposed entries | A merged branch, updated shared lists, new plans, status `published` | Every match of a new glossary term has the right sense, the repo checks pass, and it is pushed. The owner sets `done` after reading. |
| 8 | [Worked solutions](steps/solutions.md) (optional) | Exercises | Hidden explanations | The reader can see how to find the solution. Chapter status stays unchanged. |

Related chapters go through Scope together. A chapter with a `coveredBy` edge skips Research and uses that survey's pack.

Check answers questions that have a right answer. Review makes judgements. Both write to `book/reviews/<id>.md`, whose first line gives the state: `CHECKED` after Check, `PASS` after Review, or `FAIL` from either. A chapter that fails goes back to the step that owns the fault.

## Status

The `status` key in `book/chapter-plans/<id>.md` holds it, and `npm run check` compares it with the files.

Each status records the last required step completed. The owner signs off separately.

| Step | Status | What the reader can expect |
| --- | --- | --- |
| Scope | `planned` | The question and topics are set. |
| Research | `researched` | The research pack is ready for Draft. |
| Draft | `drafted` | The text is ready for Check. |
| Check | `checked` | The check verdict is `CHECKED`. |
| Connect | `connected` | The writer has considered links and exercises. |
| Review | `reviewed` | The review verdict is `PASS`. |
| Publish | `published` | The chapter is on `main`. |
| Owner | `done` | The owner has read and approved the chapter. |

Continue with the next step. For a `drafted` chapter, start with [Check](steps/check.md). If the verdict is `FAIL`, follow the review file. A chapter that shares a pack can go straight from Scope to Draft once the pack covers its topics.

## Who does each step

Use the first model in each row by default. Pick the lowest level that can do the work.

| Level | Models in order of preference | Work |
| --- | --- | --- |
| L1 | Gemini Helium, GPT-6.1 Terra, GPT-6 Luna, Haiku 5.5 | Implement code, run simple checks with objective rules and collect facts. |
| L2 | GPT-6.2 Sol, Sonnet 5.6 | Handle well-scoped work that needs judgement and coordinate small tasks. |
| L3 | Sonnet 5.6 high, Opus 5.6 medium | Coordinate a medium-sized project with a clear scope. |
| L4 | Opus 5.6, GPT-6.3 Astra | Coordinate open-ended work and decide what the book should teach when the owner is unsure. |
| L5 | GPT-6.3 Astra medium, Opus 5.6 medium | [Plan a field](fields.md) when the owner has yet to choose chapters. Work through the arguments of related chapters and distil the intuition that determines how to organise them. |

Give a full survey its own session. Start Check and Review in fresh sessions. Use L1 for mechanical checks and L2 or above for judgements.

Prepare the next handoff before context or credits run low, even when continuing with the same model. Pass on the goal, relevant files, decisions, checks run and next task. Hand off each independent task as soon as it is clear. Let the agent choose how to do it and intervene when scope, cost or a blocker changes.

## Style docs

A step loads only the ones it needs. Review loads them all.

| Doc in `docs/style/` | Holds | Used by |
| --- | --- | --- |
| `writing.md` | The reader, voice, form, length and common failures | Draft |
| `sources.md` | Which sources to trust, the PDF tool, how to propose an entry | Research, Check |
| `figures.md` | When to copy or draw, captions, size | Research, Draft, Check |
| `graph-edges.md` | What each kind of edge means, and which chapter owns a shared fact | Scope, Connect |
| `exercises.md` | The three kinds, where each goes, and what makes one useful | Connect, Worked solutions |
| `glossary.md` | What counts as a term, how to write an entry, how names match | Check, Publish |
| `mdx.md` | Blocks, links, citations, section ids | Draft, Connect, and Check when it edits code or citations |

## Coordinate

- **Remotes.** Force pushes and deployment need the owner. Push to `origin`. See the [release instructions](../README.md#deploy-to-github-pages).

A coordinating session chooses the work in `docs/next.md`, starts an agent for each step and does Publish itself. It does no other step. Give each agent up to three chapters that share an argument, except for Research and full surveys, which get one. Run at most three Research agents at once. Give each agent this prompt.

> Follow docs/steps/<step>.md for: <ids>. Work in <worktree>. No subagents.

Add what the last step returned.

- **Worktrees.** Only agents that run in parallel get one. A lone session uses a branch for chapter steps and `main` for other work.
  - Create it from the current `main` with `rtk git worktree add -b <branch> ~/.t3/worktrees/ml2/<branch> main`. The Agent tool's `isolation` may branch from the old `origin`.
  - Whoever merges the branch cleans up in the same session: `rtk git worktree remove ~/.t3/worktrees/ml2/<branch>`, then `rtk git branch -d <branch>`. If either refuses, work is uncommitted or unmerged. Save it or report it instead of forcing.
- **Records.** Put a lasting decision in `docs/decisions.md`. Put missing access, or a problem that survived three attempts, in `docs/next.md`, then move on.
