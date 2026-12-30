PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked on 2026-12-30: Williams et al. report pp. 3-5 and the fallacies section, Kung (1985) pp. 1-2, the A100 whitepaper pp. 15-16, Horace He's article (year from its BibTeX entry, 9.75 TFLOPS footnote, thresholds 32 and 64, start near 0.2 TFLOPS), the Scaling Book roofline chapter. checks/roofline.py recomputes every number.

Fixed: the 312 TFLOPS roof was drawn under a caption for float32 kernels and is now labelled float16. Intensity is now tied to Williams's "operational intensity". "The kernel is already perfect" is weakened to what the bound shows. The upper time bound states its conditions.

Added claims: Kung's balance and the alpha squared memory growth; tiled intensity b/4 and b/2 with their ridge tile sizes (script); several-boundary bound (same argument); data sheet rates against sustained bandwidth (Williams p. 3).

Unverified, minor: Callahan, Cocke and Kennedy (1988) was not opened and is attributed through Williams's reference 8. npm run check and the browser check were not run.

Where to look: opening example, table after the figure, section "limits", new section ids balance, limits, check.

Strict review (issue #9, 2026-12-30): no change to the argument.
