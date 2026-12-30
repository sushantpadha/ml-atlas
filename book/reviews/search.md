PASS (tier standard, satellite of test-time-compute)

Checked: all numbers and the 24 enumeration (script); Yao et al. (sections 1, 4.1, tables 2 and 7), Snell et al. (sections 5.1-5.3) and DeepSeek-R1 (p. 5, appendix G.2) against the extracted texts.

Fixed: Snell's search helped on levels 3 and 4 of 5 and neither method on level 5, not on "harder problems" in general; "many reasoning models" search inside one text narrowed to DeepSeek-R1 as a documented case.

Added claims: tree with a perfect judge never does worse than as many chains (grid containment, checked by script); closed form and ceiling for an imperfect judge (script); ToT against best of 100 chains, tokens and cost; R1's MCTS report.

Unverified (minor): Newell, Shaw and Simon are cited through Yao et al.

Where to look: npm run check and browser not run; figure boxes nearly touch the edges at 390 px. The book/exercises/search.yaml entry still agrees with the chapter.
