DRAFTED (needs review): Tier standard.

Sources opened: SimCLR pp. 2-3 (section 2, Algorithm 1), p. 4 Figure 5, p. 5 Figure 6 and Table 1, p. 6 Figure 8, section 5.2. Figure 5 values read from a page render.

Figure: `mask.svg` is our own schematic after Algorithm 1.

The original SVG uses no third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/simclr.py` verifies the worked batch and B=1. `npm run check` passes.

Double-check:

- Figure 5 is an asymmetric ablation. The 33.1, 18.8 and 56.3 values must not be read as the default policy's accuracy.
