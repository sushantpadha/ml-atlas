PASS: every remaining claim is supported by a source or the check script, apart from the minor items under Unverified.

Checked (2026-12-30): Ansel et al. 2024 (sections 2, 3, 4.5 to 4.7, 5, 6, Tables 1, 3 and 4), Horace He's article, A100 bandwidth from the whitepaper. Graph counts and recompilations with PyTorch 2.15.

Fixed: only a data-dependent break makes the CPU wait, not a print. Matrix products mostly go to library kernels, not generated Triton. The ablation is float16 HuggingFace on an A100. Removed the unsupported "seconds to minutes". The claim that matmul-heavy models gain least is now an argument, not a result.

Added claims: history of capture methods, Tables 1 and 3, the fusion-and-inlining ablation, the 700,000-float crossover (check script), CUDA graphs and dynamic shapes, a small-tensor question.

Unverified: no GPU kernel was generated or timed. The crossover uses He's per-operation time from an unnamed machine and peak bandwidth, so it is an order of magnitude. The break-even numbers are invented and labelled so. Dynamic-shape behaviour is that of PyTorch 2.15.

Where to look: book/chapters/torch-compile.mdx, sections eager and evidence.

Strict review (issue #9, 2026-12-30): no change to the argument.
