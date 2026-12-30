PASS. Recomputed Table 1's cache examples in checks/hybrids.py. Checked Jamba Sections 3 and 6, Tables 1, 6 and 8, and Nemotron-H Section 2.1 and Table 1.

Separated assumed cache dimensions from reported units, scoped the RoPE comparison to the ablation, and distinguished cache growth from prefill work. Minor item: the exact 24/24 Nemotron-H split is supported by the published layout and secondary descriptions; Table 1 itself gives total depth rather than that split.

Strict review for issue #9: Tied the Nemotron-H layer counts to the 8B and 56B models after checking table 1 of the report.
