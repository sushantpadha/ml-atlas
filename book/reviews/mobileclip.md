PASS. Checked MobileCLIP section 3, Eqs. 1 to 3, section 5, Tables 3, 4, 12, 13 and 16 and Appendices C and D. The opening now states why embeddings can be cached. Replay means the stored crop, since students also receive RangeAugment and a different resolution. Training uses one real and one generated caption per image. The width of 768 per teacher is stated in section 5. Section 5 and Tables 4c and 16 give 30 views for the 12.8M set and 10 for the 1.28B set, and one sentence in section 5.1 reverses them. Our 1.42 TB is raw size, against 1.0 TB added after compression. The 21.1 hour run includes online captioning.

Sources opened: MobileCLIP (arXiv 2311.17049v2) p. 3 (section 3.1, Eqs. 1-3), p. 6 (Tables 3-4), section 5 (setup), Appendix C with Tables 12 and 13, Appendix D and Table 16.

Figures: `two-batches.svg`, ours, computed by `checks/mobileclip.py` with invented 2-D embeddings.

Final edit: unslop and technical-writing passes done.

Checks: `checks/mobileclip.py` verifies the time ratios, break-even, byte counts and the two batches.

Source figures:

- `reinforced.webp`: Vasu et al., Figure 3, https://arxiv.org/abs/2311.17049. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Second opinion (Astra, 2026-12-29), checked and corrected: five views cost 0.9 points on Flickr30k.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added a question on a third teacher. Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `reinforced.webp` -> `reinforced.svg` (Original schematic adapted from Vasu et al. (2023), MobileCLIP Figure 3.) No third-party artwork remains for these figures.
