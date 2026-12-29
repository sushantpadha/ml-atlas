# Write

**Goal.** Turn a finished pack into a chapter that meets `docs/STYLE.md`. Starts when the owner says so.

Each step is a fresh session for one chapter, started by the coordinator.

1. **Write** (Sonnet, or Sol). Read `docs/STYLE.md`, `.sources/packs/<id>.md` and `src/chapters/svm.mdx`, and nothing else. Write `src/chapters/<id>.mdx`. Return the numbers and derivations to check, and any fact the pack lacked.
2. **Style check** (a different cheap model). Read `docs/STYLE.md`, `src/chapters/svm.mdx` and the new chapter. Judge only the writing: titles, the introduction, the core statement, continuity between sentences, mathematical language. Rewrite the passages that fail and leave facts, equations and structure alone. Return what changed.
3. **Finish** (Sonnet). Write `checks/<id>.py` for the listed numbers. Update `src/sources.json`, `src/graph.ts`, `src/revision.ts`, `docs/reviews/<id>.md` (figure URLs and licences, what is unverified) and `docs/status.json` with status `drafted`. Run `npm run check`. Change no prose.
4. **Owner reads.** The coordinator runs `npm run browser` once per batch, commits, pushes and lists the chapters to read. Feedback goes into `docs/STYLE.md` before the next batch.

The deep technical review comes later. Until then chapters stay `drafted`.

Codex usage is scarce and shared by Astra and Sol. A Codex session does one task from a prepared context, uses plain `rtk` commands, and starts no subagents.
