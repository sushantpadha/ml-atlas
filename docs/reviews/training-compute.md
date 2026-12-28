DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Patterson et al. table 4 and section 2.5, Sevilla et al. table 2, Epoch AI article of 28 May 2024, Epoch AI trends page updated 5 November 2026, Our World in Data chart notes, Llama 3 section 3, the Llama 3.1 405B model card, the H100 product page and the AlexNet paper.

Checks run: python3 checks/training-compute.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. One table with a long right column and one static log chart. Check the crowded labels at the top right at 390 px.

Double-check:

- Lab versus estimate. Published by the authors: T5 4.05e22, GPT-3 3.14e23 (by Google authors, who compute it), Llama 3.1 405B 3.8e25. Estimates: AlexNet 4.7e17 (ours) and GPT-4 2e25 (Epoch AI, 2024).
- The two GPT-3 routes agree to 0.2 percent. Patterson et al. may have derived the achieved speed from the total, so the routes may not be fully independent. Decide whether the chapter should say this.
- The H100 page lists 1979 teraFLOPS with sparsity. We use half of it, 989.5, for dense arithmetic.
- The Llama GPU hours cover the training of the model according to the card. The share of 0.35 mixes pretraining and later stages.
- Confidence bounds of 3, 10 and 31 times come from the Our World in Data note on Epoch's labels.
- The release dates on the chart are approximate to the month.
