DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Mixtral abstract, sections 1 to 3 and Table 1, Switch Transformer section 2 (equations 1 to 6), Shazeer et al. sections 2 to 4, DeepSeekMoE abstract and model table.

Checks run: python3 checks/moe.py passed, npm run check passed.

Partly checked: a script opened the page in headless Chromium at 390 px (dark) and 1440 px (light) and found no page overflow, equation error or clipped figure label.

Checks not run: npm run browser, left to local testing. It needs Chrome, which this machine lacks. The figure is a table with three columns.

Double-check:

- The totals of 46.7 and 12.9 billion come from our count. The fetched Mixtral text prints 47B and 13B.
- The count assumes separate input and output token tables. A shared table would remove 0.13 billion.
- The routing paragraph now follows Mixtral section 5, which was opened after the first draft. The draft had said the opposite about neighbouring tokens.
- E is the number of experts here and the embedding table in earlier chapters.
- The example room of three tokens equals an even spread of two times a capacity factor of 1.5.
