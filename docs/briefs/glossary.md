# Glossary brief

Bring `src/glossary.json` up to date after chapters are added or rewritten. It is a shared file, so whoever integrates the batch runs this on the merged chapters. The build collects each term's occurrences with `glossary-hits.ts`, so you write only the entries.

## Steps

1. **List.** `rtk npm run glossary` validates the file, then prints the bold names in each chapter not yet listed in `docs/glossary-swept.txt`. For a rewritten chapter, name it: `rtk npm run glossary -- <chapter>`.
2. **Choose.** Read each printed chapter's abstract, core statement and bold definitions. Add a term when the chapter defines it and another chapter uses it, or when it names the chapter's method. Theorem labels and run-in headings are not terms. A second name for an existing entry goes in its `aliases`. Done when every printed chapter and candidate is added, aliased or rejected.
3. **Write** each entry:
   - `id`: kebab-case. `term`: the name the defining chapter uses.
   - `symbol`: only if the chapters or `src/notation.md` use one.
   - `aliases`: other names and word forms for the same thing, or a special case no reader would look up on its own. An opposite, a reciprocal, a broader idea or a different object, such as a loss beside its model, gets its own entry.
   - `definition`: one sentence in plain Unicode, checked against the defining chapter, and against its source when the claim is doubtful.
   - `keyChapters`: the chapter that teaches the term first, not one that only uses it. If no written chapter teaches it and a planned one will, that one comes first. The rest are written.
4. **Check the matches.** `rtk npm run glossary -- --hits <entry>...` for new or changed entries, and `-- --in <chapter>...` for new chapters, since a new chapter can use an old name in another sense. When an excerpt has the wrong sense, drop the alias, narrow the term, or add the chapter to the entry's `skipChapters`. If the chapter also has the right sense, put the wrong phrase in `skipPhrases` instead. Read every excerpt. Done when each has the entry's sense.
5. **Record.** `rtk npm run glossary -- --swept <chapter>...`, then `rtk npm run check`. Commit `src/glossary.json` with `docs/glossary-swept.txt`.

## How names match

The longest name wins, so "cross-entropy" does not count as "entropy". Plurals match. A name with a capital inside a word, such as RAG or ZeRO, matches case.
