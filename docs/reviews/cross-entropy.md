Drafted, not reviewed. `checks/cross-entropy.py` checks the tables, worked examples and exercise numbers, including the Brier identity, the conditional reweighting to 0.26, the counts (4, 2, 4) and moment matching. The decomposition, the locality proof's inequalities and the plug-in entropy bias are tested numerically, which does not replace a reading of the proofs.

## Unverified

- Murphy (the PML book) and Shalev-Shwartz and Ben-David were not in the local source copies. Their page, equation and theorem numbers, and the CC-BY-NC-ND licence of figure 6.3, come from the source pack.
- Bernardo (1979), Good (1952), Brier (1950), Kullback and Leibler (1951), McCarthy (1956), Savage (1971) and Selten (1998) were not opened. They are cited through the surveys named in the text.
- No proof of the locality theorem without regularity assumptions was found in print. The appendix gives our own.
- The Deletang abstract gives 43.4% and 16.4% for ImageNet and LibriSpeech, Table 1 gives 48.0% and 21.0%. The chapter uses Table 1. The reason for the gap is not known.
- Hui and Belkin's 12 of 14 language tasks is under the first protocol. With equal computation the paper reports 11 of 14.
- The Bishop link in the chapter returns 403 to `curl`, and so does the different address in `src/sources.json`. Neither was opened in a browser.

## Figures

All are in `public/figures/cross-entropy/`. Licences other than Deletang's do not clearly allow redistribution, so keep them to private review until checked.

| File | Source | Licence |
| --- | --- | --- |
| `gneiting-brier-log.webp` | [Gneiting and Raftery (2007)](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf), part of figure 2 | © 2007 American Statistical Association, no open licence |
| `shannon-binary-entropy.webp` | [Shannon (1948)](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), figure 7 | Reprint from the Bell System Technical Journal, no open licence stated |
| `deletang-arithmetic-coding.webp` | [Deletang et al. (2024)](https://arxiv.org/pdf/2309.10668), figure 1, rearranged | CC BY 4.0 |
| `deletang-model-size.webp` | the same paper, figure 2 | CC BY 4.0 |
| `murphy-forward-reverse.webp` | [Murphy, PML](https://probml.github.io/pml-book/book1.html), figure 6.3, panels cropped | CC-BY-NC-ND (from the pack). Cropping may count as a derivative |
| `hui-belkin-librispeech.webp` | [Hui and Belkin (2021)](https://arxiv.org/pdf/2006.07322), figure 2(b) | arXiv non-exclusive distribution licence, which grants no reuse |
