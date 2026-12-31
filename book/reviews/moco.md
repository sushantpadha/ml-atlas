PASS. Verified He et al. Algorithm 1 and Figure 3, including the order of queue insertion. The linear sample needs no batch shuffle. Differentiated with detached keys, tested the query gradient and checked both 256-step retention factors. Parameter weights alone do not bound feature drift.

Sources opened: MoCo pp. 2-5, sections 3.1-3.3, equations 1-2, Algorithm 1, Figure 3 and the momentum table, read from the PDF and a high-resolution render.

Figure: `queue.svg` is our own schematic after section 3.2.

The original SVG uses no third-party artwork or licence.

Final edit: unslop and technical-writing passes done. Made the pseudocode ASCII.

Checks: `checks/moco.py` verifies the unrolled average, queue ages, memory size and runs two updates. `npm run check` passes.

Source figures added:
- `moco-fig1-dictionary.webp`: Figure 1, He et al., https://arxiv.org/pdf/1911.05722. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `moco-fig2-mechanisms.webp`: Figure 2 panels (a) and (c), He et al., https://arxiv.org/pdf/1911.05722. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit. Stacked for phone width.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Removed results stated twice and added a question on two queues. Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 1, 2026-12-31): Replaced `moco-fig1-dictionary.webp` and `moco-fig2-mechanisms.webp` with original SVG schematic diagrams (`moco-fig1-dictionary.svg`, `moco-fig2-mechanisms.svg`); old `.webp` files and unreferenced `infonce/adversarial.webp` moved to Trash. Remainder in `moco`: `infonce/moco-negatives.webp`.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Replaced `infonce/moco-negatives.webp` with original schematic SVG (`infonce/moco-negatives.svg`); old `.webp` moved to Trash.
