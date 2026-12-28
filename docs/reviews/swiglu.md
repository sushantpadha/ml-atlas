DRAFTED (needs Astra verification): Tier short.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Shazeer sections 1, 2 and 4 and Table 1, LLaMA section 2.2, Mistral 7B Table 1.

Checks run: python3 checks/swiglu.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a table with five short columns. Check it at 390 px.

Double-check:

- Table 1 reports held-out log perplexity. The chapter calls it log perplexity.
- The product interpretation is ours and the text labels it as a reading of the formula.
- Mistral 7B Table 1 gives the hidden width. That the model uses SwiGLU is general knowledge and also appears in the Mixtral paper's expert formula.
