DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Snell et al. abstract, difficulty analysis and comparison with a larger model, Brown et al. on coverage.

Checks run: python3 checks/test-time-compute.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure has four curves and four labels. Check for collisions at 390 px.

Double-check:

- The three kinds of question are invented, with success rates of 0.6, 0.05 and 0.
- The comparison with a larger model assumes a perfect checker, equal tokens per answer and no overhead for prompts.
- The threshold of 0.78 follows from six operations per training token and two per served token, with both models trained on the same number of tokens.
- Snell et al. measure difficulty with labels or a learned score. The chapter's idea of using agreement as a cheap signal comes from the self-consistency paper.
- The statement that the average curve can be explained by a spread of success rates is ours here. Brown et al. fit an exponentiated power law.
