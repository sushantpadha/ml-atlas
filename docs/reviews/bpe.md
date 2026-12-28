DRAFTED (needs Astra verification): Tier short.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Sennrich et al. section 3.2 and Figure 1, GPT-2 section 2.2.

Checks run: python3 checks/bpe.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with four narrow columns.

Double-check:

- Figure 1 of the paper lists its first merge as "r" with the end mark. Ours merges "e" and "r" first because of our counts and tie rule. The final pieces agree.
- The four words come from the paper's toy dictionary and the frequencies are ours.
