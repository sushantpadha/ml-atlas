PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: InstructGPT pages 8, 9, 18 (loss, K(K-1)/2 batching, mean-zero bias, agreement 72.6%), Singhal et al. pages 1-5 (length results, Bradley-Terry), Christiano et al. on Bradley-Terry. Script checks the table, gradients, agreement and the cycle.

Fixed: 73% agreement between judges was read as a win probability, giving a best gap of one; under independent judges it is p about 0.84 and gap about 1.6. Removed "a reward model cannot do much better than the people". The length-only comparison is on simulated preference. A score shift changes gradient variance, not the expected policy gradient. "Teams often shift" weakened.

Added claims: the independent-judge agreement formula (script).

Rewrite added: population minimiser and separable case, additivity of log odds, Jensen proof for the cycle, Christiano et al. history (new source key christiano17 proposed), verifier exercise (script).

Unverified, minor: Bradley and Terry (1952) not opened; cited as Christiano et al. and Singhal et al. do. The longer-answer baseline advice is ours.

Where to look: the table at 390 px (npm run browser not run).

Strict review (issue #9, 2026-12-30): opening example shortened.

First reading pass (2026-12-31). Hamilton et al. (2023), p. 2, describe Bradley and Terry as rediscovering the model in 1952. The chapter cites that account.
