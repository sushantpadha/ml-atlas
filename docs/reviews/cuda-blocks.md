PASS. The CPU check verifies the numerical residency bounds, coordinate mapping, segment reversal and tile-load count.

Checked CUDA 12.9 sections 2.3, 3.2 and 5.1, the capability limits, barrier and cluster semantics, and Jia et al. Table 3.1. Fixed the scope of occupancy and block cooperation, the distinction between tile loads and DRAM traffic, and the deadlock condition. Added the cooperative-launch exception. The reversal listing remains uncompiled and unrun. See the why, cooperate, scope and check sections.

Strict review for issue #9: read against STYLE.md, no changes needed.
