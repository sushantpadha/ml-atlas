DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Vaswani et al. section 3.1, GPT-2 section 2.3, Xiong et al. abstract, introduction and Theorem 1 summary, Dosovitskiy et al. Table 1, GPT-3 Table 2.1.

Checks run: python3 checks/block.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is static and needs a look at 390 px and 1440 px in both themes.

Double-check:

- The fade model assumes independent changes of unit variance. It is our own estimate and does not appear in Xiong et al. The text says it is rough.
- The Xiong et al. summary (gradients scaled by about the square root of L in pre-LN, large gradients near the output in post-LN). It was read through a summarising fetch, so compare it with the theorem.
- "Most later language models" use pre-LN is general knowledge with no citation in the chapter.
- A0 protection. The five line outline states the block order, which the papers also state. The runnable sample tests PyTorch's layer.
- The wiring figure is the most detailed SVG of the batch. Check line joins and label overlap.

## Survey draft

The CPU script checks the row-major Kronecker formula and the rank of its rearrangement for two heads. It also checks that a uniform offset leaves the layer norm Jacobian unchanged. The draft puts the assumptions behind Xiong et al.'s gradient bounds in an appendix and keeps the warmup results with the main discussion.

The survey awaits the owner's reading and deep technical review.
