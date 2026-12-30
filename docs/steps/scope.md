# Scope

Decide what a group of related chapters covers, so that writing them takes no more decisions about scope. Chapters that share an argument go through Scope together, so that each fact has one home. Settle merges, proof locations and prerequisites here. Ask the owner only when the choice changes what the book promises to teach.

**Read:** `book/book-plan.md`, the part's file in `book/part-plans/`, the `book/chapter-plans/<id>.md` of each chapter and its neighbours, and `docs/style/graph-edges.md`.

**Write:** `book/chapter-plans/<id>.md` for each chapter. Use [the CLIP plan](../../book/chapter-plans/clip.md) as an example.

1. Ask what the student can do after this chapter that the prerequisites have yet to teach. Give a distinct idea, derivation or way of thinking its own chapter. For a familiar argument in a new setting, [link the proof idea](../style/writing.md#reusing-a-proof-idea) and teach the application where it arises. Use the textbooks to check the framing, as `docs/style/sources.md` describes. Leave detailed reading to Research.
2. Fill in the front matter:
   - `question`: what the student cannot do before this chapter. It ends with a question mark.
   - `essence`: the idea in one or two exact sentences, which can become the chapter's core statement.
   - `tier`: `full`, `standard` or `short`. A tour chapter (`tour: true`) is `full`.
   - `status`: `planned` for a new chapter.
   - `map-parent`: a chapter of the same part, or `null` at the top of the part.
   - `graph-edges`: `needs`, and `coveredBy` for a satellite. Connect adds the rest.
   - `research`: `pack: false` until the pack exists, and `sources`, at least one id from `book/sources.json`. Aim for two textbooks where they cover the topic, the original paper, a theory source, and a later paper that tests, explains or replaces it.
3. List the topics in order as `section-id: Technical title`, and mark the main result. Each follows from the last. Include introduction and history, variants, evidence and limits. A section id of a written chapter stays as it is.
4. Under Appendix, list what a first reading can skip. Under Left to other chapters, name what each neighbour owns.
5. Add a new chapter's id to `book/order.yaml`, which sets the order on the map. Its part, edges and title come from its plan.
6. Run `npm run plans`. Commit `Scope <ids>`.

**Return** sources that `book/sources.json` lacks, with links and what each is for, and claims or credit that Research should verify.

**Done when** each topic is named, each shared fact belongs to one chapter, and `npx tsx tools/graph.ts` passes.
