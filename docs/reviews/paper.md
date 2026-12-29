PASS. Checked every quoted value against Tables 1 to 4, 6 and 8, Figure 7 of the supplement and CLIP-KD Table 1. Section 4.1 confirms that the counts exclude the token table and that the inherited weights and the teacher come from LAION-2B, which the headline comparison now states. Marked the difference in architecture between manual and automatic inheritance. The compute argument for Table 6 and the batch-size example are our derivations.

Sources opened: TinyCLIP (arXiv 2309.12314) pp. 2-8 from the PDF. Its supplement pp. 1-3. CLIP-KD Table 1 from the extracted text.

Figure: `comparisons.svg` is ours, computed by `checks/paper.py` from TinyCLIP Tables 2, 3 and 6. Source https://arxiv.org/pdf/2309.12314 (arXiv non-exclusive licence). Only reported numbers are reused.

Final edit: unslop and technical-writing passes done.

Checks: `checks/paper.py` checks the differences, the batch-size example and the sweep peak. 

Checked the directional average against TinyCLIP commit ad981bf, src/open_clip/clip_soft_loss.py lines 75 to 82.

Source figures added:
- `tinyclip-fig1.webp`: Figure 1, Wu et al., https://arxiv.org/pdf/2309.12314. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit.
- `tinyclip-supp-fig7.webp`: supplement Figure 7, Wu et al., https://openaccess.thecvf.com/content/ICCV2023/supplemental/Wu_TinyCLIP_CLIP_Distillation_ICCV_2023_supplemental.pdf. Licence: none stated on the CVF open access file. Cropped, reproduced with credit.
