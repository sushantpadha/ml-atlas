DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Kwon et al. on cache size and waste, Mistral 7B configuration from Part 3, Pope et al. abstract and section 2.

Checks run: python3 checks/kv-cache.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a triangle of cells with row labels. Check the labels on both sides at 390 px.

Double-check:

- The count of 1499 passes includes the prompt once and 499 generated tokens. The last token is never fed back.
- The chapter mqa already sizes a cache for a model with 32 key and value heads. This chapter uses 8 and gets a quarter of it per token.
- The statement that providers reuse the cache of a shared beginning has no citation here. DeepSeek-V4 describes a disk cache for shared prefixes, which the long-context chapter cites.
- The two common bugs are experience and have no source.
