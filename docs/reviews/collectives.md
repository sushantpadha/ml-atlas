PASS, with minor unverified items listed below.

Checked (2026-12-30): Patarasuk and Yuan (sections 2 to 4, lower bound and Theorem 1), Scaling Book GPU chapter on collectives and SHARP, ZeRO section 7.2, PyTorch timeout documentation (read in the 2.15 docstring). checks/collectives.py passed, including the ring against the table and the all-gather gradient.

Fixed: the bound now says at least one machine and no compression; 54 ms is marked as peak rate; a skipped call ends by timeout in PyTorch, not "hangs without an error"; "ZeRO is built on this" weakened.

Added: argument for the bound, Rabenseifner credit (as reported by Patarasuk and Yuan), tree against ring start-up count (check script), butterfly remark.

Unverified: L = 5 microseconds is assumed. No NCCL or multi-process run. The online PyTorch page was not rendered. npm checks and layout not run.

Where to look: the bound argument in the ring section.

Strict review (issue #9, 2026-12-30): no change to the argument.
