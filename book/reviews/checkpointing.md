PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked on 2026-12-30: Chen et al. pp. 1-10, the Scaling Book gradient checkpointing section, the torch.utils.checkpoint docstring (installed torch 2.15; the 2.16 page returned no text), Gruslys et al. abstract, Crossref for the revolve paper. checks/checkpointing.py passed.

Fixed: the square root result is now credited to Chen as a scaling; the ViT estimate says it leaves out attention weights (60 MB per block, script); "a large model with batch size one" no longer implies activations are small there.

Added claims: history (Griewank and Walther, Chen, Gruslys), measured 30 percent, O(log n) recursion, silent wrong gradients from changing globals, 400 step exercise (script).

Unverified, minor: the revolve paper was not opened, and only its title and Chen's citation support the sentence. 20 tables per block is the Scaling Book's rough count. No GPU memory measurement, npm check or browser check.

Where to look: abstract, end of section kept, section limits, section check.

Strict review (issue #9, 2026-12-30): no change to the argument.
