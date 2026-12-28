# Each unit

Use SPEC.md sections 2 through 5 and "Done means" as the acceptance checklist. Read and resolve new feedback first. Decide open questions in DECISIONS.md. Record three failed attempts or missing access in BLOCKED.md and move on. Keep unfinished chapters visible as unwritten.

Work on one chapter at a time. Plan its question, idea, example, figure and misconception. Open the original sources and record claims, equations and numbers. Generate examples in checks/, run code on tiny CPU inputs and label untested GPU code. Verify sensitive derivations numerically. Inspect both widths, then give a fresh reviewer the rendered chapter, sources, style and tier checklist. Request findings with file and line numbers in at most 300 words. Fix them before recording a pass in docs/reviews/.

Update status.json and run npm run progress. Update the phase report, decisions, feedback and style in the same commit. Use a stable git revision such as a unique commit subject search for the current unit. Check the working tree after each push. The private book remote is atlas. Preserve origin, the original T3 project. Never force push, publish or deploy.

Follow the build order in SPEC.md. For the slice, have separate fresh reviewers inspect teaching and design with both chapters and screenshots. Fix findings before tagging slice-1. Continue in tour order. End each phase with a report and finish with a fresh clone check.
