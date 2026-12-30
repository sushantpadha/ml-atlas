PASS: every remaining claim is supported by Kwon et al. (arXiv 2309.06180, PDF read), the check script or a short argument on the page.

Checked: allocation causes and the 20.4 to 38.2% figure (s.1, s.3), block table and copy on write (s.4), preemption and recovery (s.4.5, s.7.3), block size (s.7.2), kernel overhead (s.7.1), sharing savings (s.6.3, s.6.4), throughput (s.6.2), all arithmetic.

Fixed: the 20 to 38% figure came from the authors' re-implemented baselines, not from real servers. The pseudocode copied a shared block without lowering the old user count. "To the last digit" now says exact arithmetic. The mean waste states its assumption.

Added claims: three kinds of waste, kernel slowdown, sharing savings, swap against recomputation, block-size ablation, limits of the throughput comparison. Worked numbers are in checks/paged-attention.py.

Unverified (minor): 128 KiB per token is the kv-cache chapter's model shape. Operating-system paging is stated as common background, as Kwon et al. s.4 describes it. No GPU code was run.

Where to look: the figure's dark labels on coloured blocks in both themes and its crossing lines. Browser check not run.
