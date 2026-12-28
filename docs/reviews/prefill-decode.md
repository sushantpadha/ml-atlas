DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Patel et al. on phase characteristics and traces, the H100 product page, Pope et al. abstract and section 2.

Checks run: python3 checks/prefill-decode.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. One static bar chart and one four column table. Check the tiny compute bar and the table at 390 px.

Double-check:

- All times are upper bounds on speed, computed from the rated 989.5 teraFLOPS (half of the listed figure with sparsity) and 3.35 terabytes per second.
- The model has 7.24 billion weights and 128 KiB of cache per token, like Mistral 7B.
- The estimate leaves out attention scores against the cache, which matter for long contexts.
- The text says that writing a thousand tokens takes more than four seconds, from 4.4 milliseconds each.
- The power result in Splitwise compares caps of 700 and 350 watts.
- The section numbers for Splitwise need a check against the PDF.
