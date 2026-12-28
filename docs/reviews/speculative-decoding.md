DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Leviathan et al. algorithm, proof, analysis and tables 2 and 3.

Checks run: python3 checks/speculative-decoding.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure shows overlapping bars with labels beside them.

Double-check:

- Please check the proof that the total probability equals the target. It is verified exactly for random distributions.
- The expected number of tokens assumes that each guess is accepted independently with the same probability.
- The cost of a draft step at a tenth of a target pass is an assumption.
- The acceptance rates 0.75 and 0.82 are for T5-small and T5-large as drafts on English to German translation without sampling (table 3).
- The sentence on models that draft for themselves with extra heads has no citation. Medusa and multi-token prediction in DeepSeek-V3 are candidates.
- The paper tests T5-XXL on translation and summarisation.
