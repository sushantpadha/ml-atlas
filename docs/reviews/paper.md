DRAFTED (needs review): Tier full.

Sources opened: TinyCLIP (arXiv 2309.12314) pp. 2-8 from the PDF. Its supplement pp. 1-3. CLIP-KD Table 1 from the extracted text.

Figure: `comparisons.svg` is ours, computed by `checks/paper.py` from TinyCLIP Tables 2, 3 and 6. Source https://arxiv.org/pdf/2309.12314 (arXiv non-exclusive licence). Only reported numbers are reused.

Final edit: unslop and technical-writing passes done.

Checks: `checks/paper.py` checks the differences, the batch-size example and the sweep peak. No browser pass.

Double-check:

- "Equal epochs are not equal compute" is our inference from the model sizes in Table 6.
- The softmax batch-size example is ours and assumes one leader with tied others.
- The paper reports no seed spread in the tables we read.

Checked the directional average against TinyCLIP commit ad981bf, src/open_clip/clip_soft_loss.py lines 75 to 82.
