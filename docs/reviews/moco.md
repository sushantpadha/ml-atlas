DRAFTED (needs review): Tier standard.

Sources opened: MoCo pp. 2-5, sections 3.1-3.3, equations 1-2, Algorithm 1, Figure 3 and the momentum table, read from the PDF and a high-resolution render.

Figure: `queue.svg` is our own schematic after section 3.2.

The original SVG uses no third-party artwork or licence.

Final edit: unslop and technical-writing passes done. Made the pseudocode ASCII.

Checks: `checks/moco.py` verifies the unrolled average, queue ages, memory size and runs two updates. `npm run check` passes.

Double-check:

- The sample uses a linear layer and random inputs, so it has no batch normalisation and no shuffling.

Source figures added:
- `moco-fig1-dictionary.webp`: Figure 1, He et al., https://arxiv.org/pdf/1911.05722. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `moco-fig2-mechanisms.webp`: Figure 2 panels (a) and (c), He et al., https://arxiv.org/pdf/1911.05722. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit. Stacked for phone width.
