DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, not read as PDFs: InstructGPT section 3 and the labeler agreement figures, Singhal et al. abstract, length analysis and mitigation results.

Checks run: python3 checks/reward-models.py passed, npm run check passed.

Checks not run: npm run browser, left to local testing. The figure is a three column table.

Double-check:

- The attribution to Bradley and Terry (1952) is standard and we did not open their paper. The DPO paper uses the same name.
- The 73 percent agreement is a rate over all pairs. The sentence about a gap of about one treats one kind of pair with that agreement.
- The 70 to 90 percent figure is for WebGPT and RLCD. The third dataset, Stack, was less affected.
- The advice to compare with a rule that picks the longer answer is ours.
