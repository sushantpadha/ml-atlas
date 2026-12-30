PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked on 2026-12-30: Micikevicius et al. pp. 1-7, the PyTorch 2.16 autocast page and docstring, the A100 whitepaper p. 15, the T4 datasheet, the abstracts of Kalamkar et al. and Gupta et al. checks/precision.py passed (installed torch 2.15).

Fixed: the rounding condition now says it is for steps that increase magnitude. Removed "a training step is often smaller than one part in a thousand of its weight". Tensor cores "can" accumulate in 32 bits. The T4 sentence rests on its datasheet. The model.half() threshold is given as 1/4096 to 1/2048. The factor 16 is now stated beside TF32's factor 2.

Added claims: history (Gupta, Micikevicius, Kalamkar), memory formula 2A - 2W (script), accuracy and divergence evidence (Micikevicius tables 1 and 2, p. 3).

Unverified, minor: the MNIST and CIFAR-10 datasets for Gupta rest on Micikevicius's related work. That Kaggle offers T4s is general knowledge. The memory table uses invented counts. No GPU run, npm check or browser check.

Where to look: abstract, sections history, saves and limits.

Strict review (issue #9, 2026-12-30): no change to the argument.
