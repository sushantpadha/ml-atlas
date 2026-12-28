DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Mixtral abstract, sections 1 to 3 and Table 1, Switch Transformer section 2 (equations 1 to 6), Shazeer et al. sections 2 to 4, DeepSeekMoE abstract and model table.

Checks run: python3 checks/moe.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a table with three columns.

Double-check:

- The totals of 46.7 and 12.9 billion come from our count. The fetched Mixtral text prints 47B and 13B.
- The count assumes separate input and output token tables. A shared table would remove 0.13 billion.
- The claim that neighbouring words often go to different experts and that experts do not match topics. Mixtral has a routing analysis section that was not read closely.
- E is the number of experts here and the embedding table in earlier chapters.
- The example room of three tokens equals an even spread of two times a capacity factor of 1.5.
