DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Kaplan et al. sections 1, 2.1, 3 and 6 and appendix C, GPT-3 table 2.1.

Checks run: python3 checks/kaplan-scaling.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a static log-log chart. Check the two labels near the line at 390 px.

Double-check:

- The paper uses N for parameters. This book uses N for tokens in a sequence, so the chapter writes P. Chapters chinchilla and scaling-after-chinchilla do the same.
- The figure draws the fitted law, and it shows no measured points. The caption says so.
- The factor of 2 for forward and 4 for backward ignores attention scores, norms and the embedding lookup.
- The compute row uses 0.050, the exponent along the compute-optimal frontier. The paper also reports 0.057 for a fixed batch size.
- The claim that people followed the advice rests on GPT-3's 1.7 tokens per weight. The GPT-3 paper cites the scaling study.
