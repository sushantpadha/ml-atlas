DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Hewitt and Liang table 1, Meng et al. section 2, the Anthropic report up to its limits section.

Checks run: python3 checks/interpretability.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a table with three columns and a long third header. Check it at 390 px.

Double-check:

- The probe with a hidden layer reached 97.3 percent on part of speech and 92.8 percent on random labels. The linear one 97.2 and 71.2.
- In the paper the subject's embeddings are corrupted by noise. Our toy uses another input as the broken run, which is the common variant today.
- Meng et al. report an average effect of 8.7 percent for the best state, with 6.6 for MLPs against 1.6 for attention. The chapter says far more.
- The report says that the features respond in several languages and to images. We saw this in the abstract, please confirm for the bridge.
- Later critiques of sparse autoencoders are not covered. This is a possible addition.
- The sentence that many neurons respond to unrelated things has no citation of its own.
