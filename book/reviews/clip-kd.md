PASS. Checked CLIP-KD Eqs. 4 to 18, section 4.1 and Tables 1, 2 and 5 to 7, and TinyCLIP Table 2. The claim that FD wins is now limited to ImageNet among single losses, since masked FD leads on some retrieval columns. The opening explains why the two papers need not conflict. We infer from the starting values in Table 6 that the FD loss is averaged over 512 coordinates, which explains its weight of 2000. The chapter marks this as inference. The gradient ratio between CRD and TinyCLIP's loss is tested. Table 1 gives one value per method, and CLIP-KD does not state how inheritance was set up in its TinyCLIP runs.

Sources opened: CLIP-KD (arXiv 2307.12732v2) pp. 3-5 (Eqs. 4-11, 14-16, 18, Table 1), section 4.1, p. 8 Table 5, p. 13 Tables 6-7. TinyCLIP p. 7, Table 2.

Figures: `scores-and-design.svg`, ours, plotting Table 1 numbers; the design is ours.

Final edit: unslop and technical-writing passes done.

Checks: `checks/clip-kd.py` verifies the gains, the unit-vector identity, the KL/CE gradient identity, rotation behaviour, the factor of 2 against TinyCLIP's loss and the units of the FD weight.

Source figures:

- `crd-fd.webp`: Yang et al., Figure 1(a,b), https://arxiv.org/abs/2307.12732. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. States that CLIP-KD students start from random weights beside its table. Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Batch C): replaced `crd-fd.webp` with original schematic SVG `crd-fd.svg` after Yang et al. (2023), Figure 1(a) and (b). No third-party artwork remains.
