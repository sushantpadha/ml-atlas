PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: InstructGPT pp. 2-3, 7-9, 17, 33; Gao et al. pp. 1-5, 7; Rafailov et al. section 4 and A.1; Stiennon et al. section 3; Christiano et al. section 3.3; the table and derivation by check script.

Fixed: the reward model saw rankings on 33k prompts, not "tens of thousands of comparisons"; the 85% holds at 175B; compute is stated as 60 against 3640 petaflops/s-days; the learned-score line in the chart is marked schematic (Gao et al. could not fit the proxy) and the axis defined as sqrt(KL); the hyperparameter caveat on the KL penalty; the uncited cause of less varied output removed.

Added claims: the identity E[r] - beta KL = beta log Z - beta KL(pi||pi*) (check script).

Unverified, minor: the list of symptoms of reward hacking (length is in Gao et al. p. 9; flattery, repetition and lists are uncited).

Where to look: the chart and table at 390 px; npm run check and browser were not run.

Rewrite: abstract, history (Christiano, Ziegler, Stiennon, InstructGPT), core statement and headings added; one hidden answer on shift invariance added (check script). Section ids, table and chart values unchanged.
