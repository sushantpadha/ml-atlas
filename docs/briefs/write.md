# Write

**Goal.** Turn a finished pack into a chapter that meets `docs/STYLE.md`. Starts when the owner says so.

Give each chapter its own session.

1. **Write** (Sonnet, or Sol). Read `docs/STYLE.md`, `.sources/packs/<id>.md` (for a satellite, the relevant part of its anchor's pack) and the chapter's lines in `docs/SPINE.md`, found with `rtk grep '<id>' docs/SPINE.md`. Do not read `SPINE.md` whole or open the model chapters. Write `src/chapters/<id>.mdx`. Return the numbers and derivations to check, and any fact the pack lacked. With no pack or SPINE entry, work from the `src/graph.ts` entry, the neighbouring chapters and official documentation or original papers, cite what you opened and list the rest as unverified.
2. **Light style review** (Helium or another cheap model, low effort, in a fresh session). Read `docs/STYLE.md` and the draft. Check the titles, introduction and core statement. Flag prose that obscures a condition or skips a step in the argument. Return up to five actionable findings in 150 words, with file and line references, ranked by effect on the reader's understanding. The review is read-only. The coordinator applies the prose fixes and preserves facts, equations, citations and structure.
3. **Finish** (Sol or Sonnet). Read the entire style diff against the draft and restore any changed claim, condition or citation. Verify the listed derivations and numbers, write `checks/<id>.py` and `docs/reviews/<id>.md`, and return the exact proposed entries for the shared files.
4. **Integrate** (coordinator). Apply all changes to `src/sources.json`, `src/graph.ts`, `src/revision.ts` and `docs/status.json` in one place. Set new chapters to `drafted`, regenerate progress, run `npm run bib` and `npm run check`.
5. **Owner reads.** Run `npm run browser` for the batch, commit and push, then list the four or five chapters for the owner to read. Merge lasting feedback into the matching rule in `docs/STYLE.md` before drafting the next batch.

**Satellites.** Write from the anchor's pack, at the satellite length in `docs/STYLE.md`. If an existing chapter already covers the satellite, preserve that chapter's links and examples when writing its short page.

Chapters stay `drafted` until the review in `docs/briefs/review.md` passes.

Codex usage is scarce and shared by Astra and Sol. A Codex session does one task from a prepared context, uses plain `rtk` commands, and starts no subagents.
