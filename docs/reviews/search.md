DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Yao et al. on the game of 24 with success rates and costs, Snell et al. on beam search against best-of-n.

Checks run: python3 checks/search.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a tree with boxes that nearly touch the edges. Check the text in the boxes at 390 px.

Double-check:

- The puzzle 4 9 10 13 is solved by (13 - 9) times (10 - 4). The script proves by enumeration with exact fractions that the two dashed states cannot reach 24.
- The 36 first moves count distinct remaining sets of numbers. Different orders that leave the same numbers count once.
- The comparison at equal length ignores the cost of the judge. In the paper the whole search cost about as much as 150 single chains at the prices of 2023.
- The imperfect judge keeps one passing step at random. A judge with graded scores does better.
- The explanation that search exploits the judge at large budgets is the authors' suspicion.
