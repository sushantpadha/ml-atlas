DRAFTED (needs Astra verification): Tier full.

Sources opened on 2026-12-29: Williams, Waterman and Patterson technical report (web fetch, short quotes), the Scaling Book roofline chapter (read in full from its repository, dated 2026-12-13), NVIDIA A100 whitepaper and H100 page (web fetch).

Checks run: python3 checks/arithmetic-intensity.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Double-check:

- Williams et al. say operational intensity for DRAM traffic and reserve arithmetic intensity for traffic to the cache. The graph node defines arithmetic intensity as FLOPs per byte at the level being studied, so the chapter follows the node and the Scaling Book.
- The tile count keeps one tile of C on chip and reloads A and B for each tile product. A better loop order can also keep A or B between products.
- The H100 balance uses half of the published 1979 TFLOPS, because the published figure assumes sparsity.
