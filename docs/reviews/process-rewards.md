DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: Lightman et al. dataset, scoring and main result, Math-Shepherd on label construction, DeepSeek-R1 on reward design.

Checks run: python3 checks/process-rewards.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a bar chart with invented values. Check the number above the short bar at 390 px.

Double-check:

- The lucky solution is invented. It takes 16 divided by 4 and gets the right value of x + 1 by accident.
- The count of eleven labels per solution divides 800 thousand by 75 thousand.
- The labels in the study were positive, negative or neutral. The chapter speaks only of correct steps.
- The best-of-1860 comparison uses 500 test problems from MATH, with other test problems moved to training.
- The sentence that DeepSeek avoided learned reward models because of gaming is in the reward section of version 2 of the paper. Version 1 also reports failed attempts with process rewards, which we could not open in the fetched text.
