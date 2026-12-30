DRAFTED (awaiting review): Short tier, satellite of `structured`. The main explanation fits the satellite length. The input-weighted optimum is in the appendix.

Numbers checked against `.sources/packs/factorisation.md` on 2026-12-30. The cited papers were not reopened.

Checks run: `checks/factorisation.py` recomputes the ledger, the break-even ranks, the weighted examples and the code sample. `--time` on the same machine gave 18.76 and 3.74 microseconds, a ratio of 5.0, in line with the pack's three runs, which are the ones printed.

Double-check:

- The throughput values 1000 and 2200 tokens per second are read by eye from Wang et al., Figure 3.
- Sainath et al. (2013) is cited from its abstract only.
- The timing covers one CPU, one thread and a synthetic matrix.
- The link to `low-rank` is only in the graph's needs list. That chapter is not written, so the optimality proof is in this page's appendix and may move there.

Style check (issue #9, 2026-12-30): meets STYLE.md. Two unclear sentences rewritten.
