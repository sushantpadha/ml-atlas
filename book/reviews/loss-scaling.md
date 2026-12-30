PASS

Checked Micikevicius et al. (2018), PDF pp. 3–5, and the PyTorch 2.16 AMP API and examples. Rederived the chain rule, clipping order and scale window. The targeted Python check covers binary16 conversion boundaries, backward scaling, the scaler defaults and the four skipped attempts.

Fixed the empirical example, representable endpoints versus rounding thresholds, growth counter resets, clipping and the scale update after a skipped accumulation window. Replaced an unsupported diagnosis of repeated overflows with a conditional debugging suggestion.

No CUDA execution. The rounding examples assume round-to-nearest, ties-to-even with subnormals.

Strict review (issue #9, 2026-12-30): restored 11 damaged formulas whose backslashes had been lost, including the range condition and the clipping rule. The check now rejects control characters in chapters.
