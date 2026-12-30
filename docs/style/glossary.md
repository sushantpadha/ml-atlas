# Glossary

`book/glossary.json` holds every term. Check proposes entries in the chapter's review file, and Publish applies them. The build collects each term's occurrences with `tools/glossary-hits.ts`, so you write only the entries.

## What counts as a term

Add a term when the chapter defines it and another chapter uses it, or when it names the chapter's method. Theorem labels and run-in headings are not terms. A second name for an existing entry goes in its `aliases`.

## An entry

- `id`: kebab-case. `term`: the name the defining chapter uses.
- `symbol`: only if the chapters or `book/notation.md` use one.
- `aliases`: other names and word forms for the same thing, or a special case no reader would look up on its own. An opposite, a reciprocal, a broader idea or a different object, such as a loss beside its model, gets its own entry.
- `definition`: one sentence in plain Unicode, checked against the defining chapter, and against its source when the claim is doubtful.
- `keyChapters`: the chapter that teaches the term first, not one that only uses it. If no written chapter teaches it and a planned one will, that one comes first. The rest are written.

```json
{
  "id": "cosine-similarity",
  "term": "Cosine similarity",
  "symbol": "cos θ",
  "aliases": ["cosine score"],
  "definition": "The dot product of two vectors after each is scaled to unit length, equal to the cosine of the angle between them.",
  "keyChapters": ["dot", "simclr"]
}
```

## How names match

The longest name wins, so "cross-entropy" does not count as "entropy". Plurals match. A name with a capital inside a word, such as RAG or ZeRO, matches case.

## When a match has the wrong sense

Drop the alias, narrow the term, or add the chapter to the entry's `skipChapters`. If the chapter also has the right sense, put the wrong phrase in `skipPhrases` instead.
