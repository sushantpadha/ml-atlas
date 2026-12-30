PASS (tier standard, satellite of grpo)

Checked: mixed-group formula, figure paths and the 700 figure (script); Tulu 3 (table 4, section 6), Baker et al. (sections 2-3), DeepSeek-R1 (p. 4), DAPO (section 3.2) and Yue et al. (section 3) against the extracted texts.

Fixed: the Tulu 3 gain now says the preceding DPO stage had lowered MATH from 63.4% to 59.9%; the 95% against 60% is a second model's recall with the full trajectory; the penalised agent was a smaller model and cheated less, not as much; "nothing to learn" limited to the group-mean advantage; uncited "three habits" replaced by the DAPO filter.

Added claims: blind checker errors only scale the gradient (script); maximum of the mixed probability at one half (script); Yue et al. pass@k; one exercise (script).

Unverified (minor): the advice to read winning samples and test a hand-written answer is practice, uncited.

Where to look: npm run check and browser not run; figure label at the top edge at 390 px. New sources: dapo (in graph list), yue-rlvr.

Strict review (issue #9, 2026-12-30): renamed one section title.
