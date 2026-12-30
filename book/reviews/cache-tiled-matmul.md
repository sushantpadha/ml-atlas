PASS. Verified the blocked loop in Hennessy and Patterson §2.3, the read bound in Smith et al. Corollary 3.8, and the packing and TLB conditions in Goto and van de Geijn §4.2.3. The Python checks pass for the simulated orders, set mapping and worked byte counts.

Fixed the partial-tile traffic, the correction terms in the lower bound, and the conditions governing cache residency. Removed the unsupported date for the origin of blocking. The 32 KiB traffic estimates are conditional on residency. The smaller LRU simulation illustrates the sizing heuristic.

Strict review for issue #9: read against STYLE.md, no changes needed.
