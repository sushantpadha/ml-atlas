PASS: every remaining claim is supported by the extracted papers or the check script, apart from the minor items under Unverified.

Checked: DeepSeek-R1 v2 (training settings, rewards, stages, results, costs, distillation, releases), s1, DeepSeek-V3 hours, Liu et al. on base models and self-reflection, all in extracted text. checks/r1-generation.py passed.

Fixed: o1's 79.2% is quoted from official reports, not measured by DeepSeek; 147K GPU hours includes 5K of data creation; V3's 2.79M hours is its full training; the length limit doubled at step 8200, a confound for length growth; the self-checking explanation is now a hypothesis, against which Liu et al. found no positive correlation; 800K distillation data includes 200K non-reasoning examples, and the reasoning traces come from the first RL stage.

Added claims: step counts and length limits (R1 sec. 2.1, app. C.2); no positive correlation (Liu et al.); 72.6% against 47.0% (R1 table 16); Gemini as source of s1K traces.

Unverified: the date of R1 version 1 and its scores are not used. The hypothesis on how habits spread is ours.

Where to look: section grow, and the cost paragraph.

Strict review (issue #9, 2026-12-30): four chapter links were broken. Removed a paragraph about columns that no longer exist.
