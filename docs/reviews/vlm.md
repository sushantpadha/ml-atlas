PASS. Verified the projection, dialogue format, two training stages and Table 8 against Liu sections 4 and 5, and the 7B width against LLaMA Table 2 (arXiv 2302.13971). Gave the reason for freezing the decoder first, with the ablation that skips stage 1, and derived how much an image can lower the answer loss. The random logits demonstrate label alignment only.

Sources opened: LLaVA (arXiv 2304.08485) pp. 4-5: sections 4.1, 4.2, 5, Figure 1, Equations 1-3.

Figures:
- `llava-fig1.webp`: Figure 1, Liu et al., https://arxiv.org/pdf/2304.08485, CC BY 4.0. Cropped.
- `masks.svg`: ours.

Final edit: unslop and technical-writing passes done.

Checks: `checks/vlm.py` checks the stage 1 connector gradient on a toy causal decoder and the label shift sample. `npm run check` passes.
