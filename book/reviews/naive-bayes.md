PASS: every remaining claim is supported by an opened source, derived in the chapter or computed in `checks/naive-bayes.py`, apart from the items under Unverified. Tier standard.

Checked: CS229 notes sections 4.2, 4.2.1 and 4.2.2; Bishop sections 2.1.1 and 4.2.3; Niculescu-Mizil and Caruana 2005 (pages on naive Bayes). The script passed.

Fixed: removed the unsupported "ranking is often still useful" (a copy can flip a decision, now checked); word order is lost by the bag representation, not by independence; logistic regression is not necessarily fitted by descent; one coin per vocabulary word.

Added claims: maximum likelihood and posterior-mean reading of smoothing; costs; multinomial event model; calibration evidence; two-event-model question.

Unverified: the word counts are invented. "Useful first baseline" is advice.

Where to look: `book/exercises/naive-bayes.yaml` recall for section `twice` still says to trust the ranking. `npm run check` and the browser check were not run.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
