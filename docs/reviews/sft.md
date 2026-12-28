DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: InstructGPT sections 3 and 5 and the table of compute, LIMA abstract, ablations and discussion, Gekhman et al. abstract and results.

Checks run: python3 checks/sft.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a row of boxes. Check the text sizes at 390 px.

Double-check:

- The reply of the pretrained model to the egg question is invented.
- The statement that a missing stop token is one of the most common bugs is experience and has no source.
- The explanation that unknown facts teach a habit of confident guessing is offered as one explanation. Gekhman et al. measure falling accuracy on known facts.
- LIMA's 43 percent counts answers that were equal or strictly preferred.
- The section numbers for InstructGPT need a check against the PDF.
