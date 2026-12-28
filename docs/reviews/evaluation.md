DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Hugging Face on MMLU scoring, Miller on error bars, Zheng et al. on model judges.

Checks run: python3 checks/evaluation.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a table with four columns. The first one holds words and the others are short. Check the wrapping at 390 px.

Double-check:

- The invented scores imitate the original MMLU code, HELM and the harness of EleutherAI in this order. Please check the mapping against the note.
- For the standard error the questions are treated as a random sample. This is Miller's view and some people dispute it.
- The half width of 14 points uses the normal approximation, which is rough for 30 questions.
- The value of 65 percent is GPT-4 with the default prompt when answers swap places. Better prompts raised it.
- In the revision question the standard deviation of the differences is the root of 0.4 minus 0.0004, about 0.63.
