PASS. The Python model checks stencil values, request counts, tile capacity and bank mapping. The CUDA sample remains uncompiled and unrun.

Checked Jia et al., the memory hierarchy measurements, and NVIDIA's CUDA Programming Guide, Ampere Tuning Guide and Best Practices Guide, sections 9.2.3.1 and 9.2.3.3.

Fixed the latency conditions, launch contract, shared allocation lifetime and scope of the staging claim. Added the alignment condition for the coalescing example. See the chapter's staging, capacity and banks sections and checks/shared-memory.py.

Strict review for issue #9: Rewrote the abstract with the reuse factor and the limits; separated the questions into a section.
