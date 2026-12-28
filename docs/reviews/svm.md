DRAFTED (needs Astra verification): Tier standard.

Sources opened: Bishop sections 7.1 and 7.1.1, read in the PDF. Cortes and Vapnik, through a web fetch tool that lost the formulas.

Checks run on CPU: `python3 checks/svm.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The sentence that SVMs were the standard choice before deep networks is general history without a citation.
- The statement that easy examples carry almost no gradient refers to the push on the score shown in the softmax and logistic chapters.
- The index b counts examples and b without a subscript is the offset, as in most texts. Check that this does not confuse.
- Bishop section 7.1.2 was used for the comparison of the two losses in the reading advice. Its figure was not inspected.
