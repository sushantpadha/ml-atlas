PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: Shazeer et al. 2017 (sections 3 and 4), GShard (p. 6 and pp. 11-12), Switch (section 2.2, figure 3), DeepSeek-V3 (sections 2.1.2, 3.2, 3.4, 4.2), Scaling Book GPU chapter (rooflines, expert parallelism, raw text). python3 checks/expert-parallel.py passes.

Fixed: a 50% overload slows the expert phase, not the whole step; the traffic formula is now labelled an upper bound; history and balancing claims now cite primary papers; the "many recent mixtures use narrow experts" generalisation replaced by DeepSeek-V3's width.

Added: data-parallel threshold (E/(Zk)) C/W; distinct-destination count; SwiGLU and cross-node thresholds (computed in the check).

Unverified: no multi-GPU run. npm run check left to the coordinator.

Look at: the cross-node thresholds apply H100 rates to the Scaling Book's rule. DeepSeek-V3 trained on H800s, and the chapter does not compute its own ratio.

Strict review (issue #9, 2026-12-30): no change to the argument.
