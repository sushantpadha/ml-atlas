DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: AlexNet paper abstract, sections 5 and 6, GPT-3 table 2.1 and section 3.9.1, Hoffmann et al. abstract, the GPT-4 report, Patterson et al. table 4 and Epoch AI's article of 28 May 2024.

Checks run: python3 checks/compute-milestones.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a three column table with long cells. Check it at 390 px.

Double-check:

- Lab versus estimate. GPT-4's compute is an outside estimate. OpenAI's report withholds it. Chinchilla's total is six times weights times tokens.
- AlexNet's days are taken as 5.5, the middle of five to six. The speed factor of 50 comes from dividing our count by its chip time.
- The GPT-3 paper says that the 13 billion model solves two-digit addition and subtraction only half the time, and gives 100 percent for addition at 175 billion.
- The clause that convolutional networks had existed for decades has no citation here. The lenet chapter should carry it.
- The sentence that the scaling laws supplied the belief is our reading of the order of events.
- The section number for the AlexNet discussion needs a check against the PDF.
