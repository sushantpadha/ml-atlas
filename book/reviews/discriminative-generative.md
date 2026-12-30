PASS: every remaining claim is supported by an opened source, derived in the chapter or computed in `checks/discriminative-generative.py`, apart from the items under Unverified. Tier standard.

Checked: Bishop sections 1.5.4, 4.2 (pp. 42-45, 196-203 of the book); Ng and Jordan 2001 in full; CS229 notes sections 4.1.3 and 4.2; Efron 1975 (ARE table, eqs. 1.13 and 3.23). The script passed.

Fixed: a conditional model can be moved to a new prior if the old one is known (the old text said it needs new counts); Ng and Jordan's limit ordering is for 0-1 fitting and their log rate needs conditions; missing-value answer needs ignorable missingness; "cheaper" for CLIP removed; classifying by language model needs the prior.

Added claims: conditional log loss proposition with proof; union bound for naive Bayes frequencies; clue-problem limits; Efron efficiency table; one new question. All derived, cited or computed.

Unverified: the description of CLIP and language models rests on their own chapters.

Where to look: the race section (rates are compared as bounds). `npm run check` and the browser check were not run.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
