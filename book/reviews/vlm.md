PASS. Verified the projection, dialogue format, two training stages and Table 8 against Liu sections 4 and 5, and the 7B width against LLaMA Table 2 (arXiv 2302.13971). Gave the reason for freezing the decoder first, with the ablation that skips stage 1, and derived how much an image can lower the answer loss. The random logits demonstrate label alignment only.

Sources opened: LLaVA (arXiv 2304.08485) pp. 4-5: sections 4.1, 4.2, 5, Figure 1, Equations 1-3.

Figures:
- `llava-fig1.webp`: Figure 1, Liu et al., https://arxiv.org/pdf/2304.08485, CC BY 4.0. Cropped.
- `masks.svg`: ours.

Final edit: unslop and technical-writing passes done.

Checks: `checks/vlm.py` checks the stage 1 connector gradient on a toy causal decoder and the label shift sample. `npm run check` passes.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added the frozen-decoder precedents (Tsimpoukelli et al., 2021, and Flamingo, 2022), read as abstracts only, and rewrote the test for lost objects in the BLIP-2 section. Status moved from done to reviewed, because the sign-off covered the old text.

First reading pass (2026-12-31). Checked the image prefix against the description of image-conditional prefix tuning in Tsimpoukelli et al. (2021), and the interleaved inputs and pretrained components against Alayrac et al. (2022), section 2.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Verified CC BY 4.0 licence on arXiv:2304.08485 for `llava-fig1.webp`.
