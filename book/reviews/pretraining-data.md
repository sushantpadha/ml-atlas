PASS. Every remaining claim is supported by an opened source or computed in the check script.

Checked: FineWeb sections 2 to 4, 6 and appendix E.1, Lee et al. sections 1, 4 to 6 and table 4, Villalobos et al. v2 section 2 and figure 3, Broder 1997 sections 1 to 3 (read as PDF text), MinHash and banding algebra, figure paths.

Fixed: the explanation of why global deduplication failed (the old "lasting pages" account was unsupported); the 320 trillion figure includes up to five epochs, so "twenty FineWebs" was wrong; the claim that nobody measured what the educational filter loses (sections 4.1 and 4.2 do).

Added claims: Broder's AltaVista test, history of C4, GPT-3 and Gopher filters (from FineWeb's background), heuristic thresholds, classifier cost, banding comparisons, exact-substring method, suffix arrays. Judgements of ours: MMLU and ARC belong to the benchmarks that selected the pipeline; when to prefer page or substring matching.

Unverified, minor: RefinedWeb's 450 by 20 setting is taken from FineWeb appendix E.1, not from the RefinedWeb paper. Common Crawl's 2007 start is from FineWeb section 2.

Where to look: section "taste" for the selection caveat; the figure label beside the dot at 390 px (npm run browser not run).

Strict review (issue #9, 2026-12-30): moved the MinHash derivation back into the body, where banding depended on it. The appendix keeps the procedure and clusters.
