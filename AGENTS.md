# ML atlas

- Given a brief in docs/briefs/, read it and what the brief names. It has what the task needs.
- Without a brief, read docs/WORK.md, then the phase list at the top of docs/PROGRESS.md.
- After adding or rewriting chapters, update the glossary with docs/briefs/glossary.md.
- Read docs/STYLE.md before writing or reviewing a chapter, SPEC.md before changing the app, and docs/DECISIONS.md when you need the reason for a choice.
- To recover a session, run `rtk git log -10` and `rtk git status`.
- Run `rtk npm ci`, `rtk npm run dev`, `rtk npm run progress`, `rtk npm run bib` and `rtk npm run check` as needed.
- With a brief, commit and push only as it says. Without one, commit the unit on main after checks pass and run `rtk git push atlas main`.
