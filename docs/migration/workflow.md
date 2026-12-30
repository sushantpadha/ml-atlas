<!-- Draft. Becomes docs/workflow.md. Each step gets one short file in docs/steps/. -->
# Adding a chapter

Work top-down. Settle what the chapter covers, then its structure, then its facts, then its prose.

| | Step | Reads | Produces | Done when |
| --- | --- | --- | --- | --- |
| 1 | **Scope** | book-plan, part-plan, chapter-plans of its neighbours | The chapter-plan | Each topic is named, and each shared fact belongs to one chapter |
| 2 | **Research** | The chapter-plan and its sources | The pack and source figures | Every topic has cited facts, each new source is in `library/`, and gaps are listed |
| 3 | **Draft** | The pack | The text | Every topic is written, and numbers to confirm are listed |
| 4 | **Check** | The chapter-plan, text and pack | `checks/<id>.py`, corrected text, proposed glossary and notation entries, a check verdict | All five checks below pass |
| 5 | **Connect** | The text and part-plan | Links, graph-edges and exercises where they help | Each kind has been considered. Adding nothing is a valid result. |
| 6 | **Review** | The finished chapter | Rewritten prose and a review verdict | The argument flows, the voice fits, and the links and exercises help |
| 7 | **Publish** | Both verdicts and the proposed entries | A merged branch, updated shared lists, new plans, status `reviewed` | Every match of a new glossary term has the right sense, the repo checks pass, and it is pushed. The owner sets `done` after reading. |

Related chapters go through Scope together. A chapter with a `coveredBy` edge skips Research and uses that survey's pack.

## Check, in order

1. **Structure.** The text covers the planned topics in an order where each follows from the last. It repeats nothing that another chapter owns. If this fails, send the chapter back to Draft before checking anything below.
2. **Math.** Every derivation holds, and every number is computed by the script.
3. **Sources.** Each cited page supports its claim.
4. **Figures.** Each one shows what the text uses it for, and is credited.
5. **Terms.** Run `npm run glossary -- <id>` for the candidates. Each one is already in the glossary, proposed as a new entry or alias, or rejected. Put the proposals in `book/reviews/<id>.md`. New symbols follow the notation.

Check answers questions that have a right answer. Review makes judgements. It looks at facts again only where the text changed after Check, and it restores any claim its own rewrite dropped.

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

## Style docs

A step loads only the ones it needs. Review loads them all.

| Doc in `docs/style/` | Holds | Used by |
| --- | --- | --- |
| `writing.md` | The reader, voice, form, length and common failures | Draft |
| `sources.md` | Which sources to trust, how to cite, the PDF tool | Research, Check |
| `figures.md` | When to copy or draw, captions, size | Research, Draft, Check |
| `graph-edges.md` | What each kind of edge means, and which chapter owns a shared fact | Scope, Connect |
| `exercises.md` | The three kinds, where each goes, and what makes one useful | Connect |
| `glossary.md` | What counts as a term, how to write an entry, how names match | Check, Publish |
| `mdx.md` | Blocks, links, citations, section ids | Draft, Connect |
