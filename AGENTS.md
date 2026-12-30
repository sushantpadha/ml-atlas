# ML atlas

Before choosing agents or handing off work, follow the [L1 to L5 model guide](docs/workflow.md#who-does-each-step).

- Given a step and chapter ids, read `docs/steps/<step>.md` and only what it names.
- Without a step, read [MAP.md](MAP.md), which says where everything is and what to read for each task. To pick work, read `docs/next.md`.
- To recover a session, run `rtk git log -10` and `rtk git status`.
- In a new checkout, run `rtk npm ci` and set `AIML_VENV_PATH=/mnt/linuxdata/projects/00-courses/aiml/.venv`, since git carries neither.
- Run `rtk npm run check` after each unit of work on `main`. The branch checks are `rtk npx tsc --noEmit`, `rtk npx tsx tools/graph.ts`, `rtk npm run plans -- --check`, `rtk npm run glossary -- --check`, `rtk npx tsx tools/chapters.ts` and `rtk npx vite build`. They skip `rtk npm run bib:check`, which fails on a chapter link until Publish has added its record to `book/sources.json`. Run them at the same time.
- Chapter steps run on a branch. Commit there and leave the merge and push to Publish. For other work, a lone session on `main` commits each unit after checks pass and runs `rtk git push atlas main`.
