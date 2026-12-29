PASS. Verified the projection, two chatbot stages and ScienceQA ablation against Liu sections 4 and 5 and Table 8. The assumed width and patch dimensions illustrate the arithmetic. The random logits demonstrate label alignment only. The separate causal check verifies connector gradients.

Sources opened: LLaVA (arXiv 2304.08485) pp. 4-5: sections 4.1, 4.2, 5, Figure 1, Equations 1-3.

Figures:
- `llava-fig1.webp`: Figure 1, Liu et al., https://arxiv.org/pdf/2304.08485, CC BY 4.0. Cropped.
- `masks.svg`: ours.

Final edit: unslop and technical-writing passes done.

Checks: `checks/vlm.py` checks the stage 1 connector gradient on a toy causal decoder and the label shift sample. `npm run check` passes.
