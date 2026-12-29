Drafted, not reviewed. No separate style pass was run. `checks/adam.py` checks the scale invariance, the step bound and its sharpness, the burst values, the signal and noise formulas by simulation, the first-step table, both counterexamples and the steps of the periodic proof, the AMSGrad regret bound on random sequences, the quadratic step counts, the penalty against decoupled decay, the RAdam factors, the stationary spread, the state sizes and the AdamW sample against `torch.optim.AdamW`.

The derivations were also read through by hand in the finishing step: the Cauchy-Schwarz bound, the periodic counterexample, the AMSGrad bound, the preconditioned decay identities, the heavy-ball reduction for the stationary spread and the RAdam delta method.

Two figures in the source pack were wrong and are corrected in the chapter:

- Duchi et al., Corollary 1 has constant sqrt(2), not 2 (p. 2125).
- The step constant at beta2 = 0.95 is 1.165, shown as 1.16, not 1.17.

Not checked:

- The proofs have had no independent review.
- Most numbers quoted from papers were taken from the source pack and not re-read. Re-read in this step: the AdaGrad corollary, the Adam step-bound wording and CNN remark, the AMSGrad Theorem 4 statement, Zhang et al. Theorem 3.1 and Adafactor Table 2.
- Jacobs 1988, Riedmiller and Braun 1993, Hanson and Pratt 1988, Lion and ADOPT were not opened. Rprop rests on Hinton's slides. The description of NadamW as AdamW with Nesterov momentum was not checked against its paper.
- `npm run check` was not run, so MDX, KaTeX and links are unverified.

Figures. All are crops from the source PDFs, for private review unless a licence is confirmed.

- `adam-vs-amsgrad.webp`: Reddi et al., figure 1, https://arxiv.org/pdf/1904.09237
- `decay-grid.webp`: Loshchilov and Hutter, figure 2, bottom row, https://arxiv.org/pdf/1711.05101
- `warmup-gpt2.webp`: Kosson et al., figure 1, https://arxiv.org/pdf/2410.23922
- `rare-classes.webp`: Kunstner et al., figure 1c-d, https://arxiv.org/pdf/2402.19449
- `adaptive-generalisation.webp`: Wilson et al., figure 1, https://arxiv.org/pdf/1705.08292
- `tuning-ranking.webp`: Choi et al., figure 3, https://arxiv.org/pdf/1910.05446
