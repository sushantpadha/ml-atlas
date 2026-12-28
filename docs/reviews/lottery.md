DRAFTED (needs review): Tier short.

Sources opened:

- lottery (arXiv 1803.03635v5), pp. 1-4: sections 1 and 2, Figure 3.

Figure: `fork.svg` is our own schematic, drawn by `checks/lottery.py`. No third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/lottery.py` and `npm run check` (with temporary shared entries, then reverted) pass. `npm run browser` not run. GPU code: none.

Double-check:

- The 21% from 0.8^7 is our arithmetic. The paper's Lenet point is 21.1%.
- The fixed-validation-target metric is the spine's. The paper uses the iteration of minimum validation loss.
