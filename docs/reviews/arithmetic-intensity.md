PASS. Every claim is cited, derived in the text or computed by checks/arithmetic-intensity.py, apart from the minor items below.

Checked: table counts, tiled word count and b/4 limit, A100 peaks and bandwidth, H100 balance (1979 TFLOPS with sparsity, 3.35 TB/s), terminology (Williams et al. section 3), Scaling Book definition.

Fixed: the opening implied that only one of the two kernels speeds up with faster memory, but the polynomial (4 FLOPs/byte) is below the A100 balance point of 12.5 as well. Three tiles of b=128 (192 KB) exceed A100 shared memory (164 KB), now said. "Much of deep learning runs fast on GPUs because it is built from that row" replaced by the Scaling Book's weaker statement.

Added claims: terminology history (Williams et al.), intensity grows as sqrt(M) for this loop order (derived), 192 KB against 164 KB (check script).

Unverified, minor: the tile count is for one loop order, stated as such.

Where to look: tier is full but the body is far below 6,000 words.

Strict review (issue #9, 2026-12-30): renamed clever section titles.
