PASS

Checked: split forward identity and all gradients, heads split, vocabulary loss, Y <= FW/C and its numbers, Megatron sections 2.3, 3, 5.1 and appendix B.2, ZeRO section 1, Llama 3 table 3, Mesh-TensorFlow abstract.

Fixed: the split-vocabulary loss needs a third number per token, the target score, which the check now reproduces; attribution of the 370 GB/s figure; the hidden-answer comparisons made quantitative.

Added claims: history, backward formula (check script covers the gradients), worked timing example, Megatron 77% and ZeRO 5% measurements, SwiGLU remark.

Unverified (minor): no multi-GPU run; the bound ignores latency and FLOP utilisation; the measurements are on V100; the SwiGLU split is our reasoning.

Where to look: the reach section. Satellite of zero.

Strict review (issue #9, 2026-12-30): no change to the argument.
