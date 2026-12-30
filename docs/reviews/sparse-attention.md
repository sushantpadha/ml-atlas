PASS

Rederived the two-layer reach and pair bounds, verified the SVG cell counts, and checked the final row at both sequence lengths. Read Child et al. Section 4.3, Longformer Section 3.1, BigBird Sections 2 and 3, and NSA Section 3.3.

Specified mask order and boundary conventions, qualified BigBird's approximation and conditional depth results, and distinguished NSA's compression, block selection and local branches. Added the checked count of 127 keys and the mask-product interpretation.

Python check passed. Browser rendering is unverified in this review.

Strict review for issue #9: Added table 2 of Child et al. (p. 8) with loss and time for dense, fixed and strided attention, and a three-layer pattern checked in the script.
