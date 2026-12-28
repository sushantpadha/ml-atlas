DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Chen et al., Liu et al. table for 20 documents, RULER table on effective length, DeepSeek-V4 report on attention, cache and operations.

Checks run: python3 checks/long-context.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a line chart with a dashed reference line. The axis starts at 50 percent. Check labels at 390 px.

Double-check:

- Please check the operation count. We count 2nd for the scores and 2nd for the weighted values in each layer, and 2P for the weights, with P of 8 billion including the embedding table.
- The savings of DeepSeek-V4 are DeepSeek's own claims against V3.2 at a million tokens. We read about 10 percent of the cache and 27 percent of the operations.
- RULER names Llama 3.1 70B for 128 to 64 thousand and Yi 34B for 200 to 32 thousand. The chapter leaves the names out.
- The sentence that models have improved a great deal since 2023 has no citation.
- The claim that ten novels fit in a million tokens assumes about 75 thousand words per novel.
