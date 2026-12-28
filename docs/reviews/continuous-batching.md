DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Orca on scheduling, batching and results, Sarathi-Serve abstract and results.

Checks run: python3 checks/continuous-batching.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a schedule with dark letters on coloured boxes. Check contrast in both themes and the labels at 390 px.

Double-check:

- The stall of 0.4 seconds uses 0.0146 milliseconds per prompt token from the previous chapter, which is the rated compute limit without attention scores.
- Orca reports the result for GPT-3 175B against FasterTransformer.
- The figure treats prefill as free and all requests as arriving at time zero.
- Modern engines batch attention across sequences as well. The chapter describes Orca's original split.
