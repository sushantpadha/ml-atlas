DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Ansel et al. PyTorch 2 paper (abstract, sections 3.3, 3.8, 6.2 and 6.4, Tables 3 and 4), Horace He's article.

Checks run: python3 checks/torch-compile.py passed, npm run check passed. The script counts graphs and recompilations in PyTorch 2.16 with a recording back end.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: no kernel was generated for a GPU, and no speedup was measured.

Double-check:

- The behaviour that a second length opens the dimension was observed in PyTorch 2.16 and may change.
- The break-even example with 40 seconds and 20 ms uses invented numbers.
- The 280 thousand additions per second are from Horace He's machine.
