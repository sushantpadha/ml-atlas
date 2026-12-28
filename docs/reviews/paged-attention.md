DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Kwon et al. on memory waste, block design, sharing, preemption and results.

Checks run: python3 checks/paged-attention.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure has two tables and one memory column with crossing lines. Check the dark numbers on coloured blocks in both themes.

Double-check:

- The per-token size of 128 KiB belongs to the model shape used in kv-cache. The paper's example, OPT-13B, needs 800 KB per token.
- The paper pauses the latest requests first. We say the most recent request.
- The average waste of 7.5 tokens assumes that lengths are spread evenly over the block.
- The figure skips blocks 3 and 4 to show that blocks need not be adjacent.
