DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: DeepSeek-V3 table 1 and introduction, Cottier et al. abstract, methods and results, Epoch AI trends page updated 5 November 2026, Epoch AI hardware article of 9 November 2023.

Checks run: python3 checks/flops-dollar.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a four column table. Check it at 390 px.

Double-check:

- Lab versus estimate. DeepSeek published hours and an assumed price of 2 dollars, so its total is a calculation and no invoice. All growth rates, the GPT-4 cost and the cost shares are outside estimates.
- The growth rate of 1.49 is for chip performance per dollar since 2023. The training compute rate of 5 is since 2020. The windows differ.
- The rate of 343 trillion per second per GPU uses six operations per activated weight and ignores attention scores, multi-token prediction and restarts. The run used 8-bit floating point for many operations.
- The phrase that hardware progress takes a third off the growth compares 3.4 with 5.
- Cottier et al. give the 90 percent interval 2.0 to 2.9 around 2.4 times per year since 2016. Epoch's later page says 3.5 since 2020. The chapter uses only the later one.
