DRAFTED (needs Astra verification): Tier full.

Sources opened on 2026-12-29: Chen et al. (web fetch, short quotes), the Scaling Book transformer chapter (section on gradient checkpointing, read from its repository, dated 2026-12-13), the torch.utils.checkpoint docstring in the installed PyTorch 2.16.

Checks run: python3 checks/checkpointing.py passed, npm run check passed. The script compares plain and replayed gradients on a CPU and simulates the peak for several group counts.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: memory on a GPU. The sample shows equal gradients and the number of block evaluations.

Double-check:

- 20 saved tables per block is the Scaling Book's rough count. The ViT estimate inherits it and leaves out the N by N attention weights.
- The 33 percent estimate follows from counting the backward pass as two forward passes. Chen et al. measured about 30 percent.
- The simulation replays the last group too. A smarter schedule can keep it from the first run.
