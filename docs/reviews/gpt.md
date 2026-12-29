DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: GPT sections 3.1 and 4.1, GPT-2 section 2.3 and Table 2, the openai/gpt-2 README, GPT-3 sections 2 and 2.1.

Checks run: python3 checks/gpt.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- GPT-2 small has 117M in the paper and 124.4M in our count. The README confirms that the printed counts were wrong. It did not state the corrected number in the fetched text.
- The misconception paragraph on planning is careful wording, not a cited interpretability result. Consider softening or citing it in a later pass.
- GPT-1 is post-LN and GPT-2 onwards is pre-LN. The chapter says the body is the pre-LN block and then names GPT-2.

## Survey draft

The CPU script computes all eight length-three probabilities in the two-token example. They sum to one with causal attention. Removing the mask gives products that sum to 1.269, because a row can read the token whose probability it is meant to predict.

The survey awaits the owner's reading and deep technical review.
