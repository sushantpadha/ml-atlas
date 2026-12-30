PASS

Checked against the extracted text of Cobbe et al. (abstract, sections 4.2, 5.1, 6), Brown et al. (sections 1, 4) and Huang et al. (tables 2, 3). Coverage, Bayes values, the trap model and figure paths are recomputed by checks/verifiers.py.

Fixed:

- A 10% success rate does not by itself defeat a vote. It does when a wrong answer is more likely.
- The 6B verifier slightly outperforms 175B finetuning, on the full training set. The decline after 400 completions is for the 6B verifier.
- A proof checker certifies the formal statement only.
- The uncited claim about shared blind spots is replaced by Huang et al.
- Cobbe et al. section numbers are 4.2 and 5.1.

Added claims in the rewrite: Shen et al. as concurrent work, the token-level default verifier (Cobbe section 4.3), voting among top-ranked solutions (section 5.1), failing reference solutions in CodeContests (Brown section 4.2), and the closed form of the trap model, checked in the script.

Unverified (minor): browser layout of the figure.

Where to look: the trap model is ours.

Strict review (issue #9, 2026-12-30): the false acceptance rate is now beta, since f named the trap rate.
