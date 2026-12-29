DRAFTED (needs Astra verification): Tier standard, satellite of gpu-tiled-matmul.

No pack. Written from the gpu-tiled-matmul frame and SPINE. Sources opened on 2026-12-30: Hennessy and Patterson 6th edition section 2.3, pp. 108-109 (local PDF); Smith et al. arXiv 1702.02017v2 sections 1, 3, 4 (PDF); Goto and van de Geijn section 4.2 (authors' revision PDF, so the 2008 journal page numbers are not used). Lam, Rothberg and Wolf 1991 was not opened and is not cited.

Checks run: python3 checks/cache-tiled-matmul.py passed; the page sample matches the script. npm run check and npm run browser not run.

Double-check:

- The LRU margin 4b^2 is a simulation at b=8, n=96, 4-word lines (240 words fails, 256 succeeds), applied to b=32 as a rule of thumb. It is not a theorem, and the explanation by overlapping B tiles is ours.
- Traffic figures assume one fully associative level; the 32 KiB, 8-way cache is hypothetical.
- The Smith bound is quoted as its leading term.
