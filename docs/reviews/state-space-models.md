PASS. Checked the convolution identity, scalar zero-order hold, affine composition and retention example using checks/state-space-models.py. Verified S4 Sections 2-3 and Mamba Section 3, Theorem 1 and Appendix C.

Fixed the scalar input coefficient, distinguished S4's bilinear discretisation from the scalar zero-order hold, and limited the storage claim to the recurrence. The gate expression follows by substituting the scalar discretisation. The scan check verifies the final prefix. No outstanding factual issues.

Strict review for issue #9: Rewrote the sections on selection and storage. Added the Path-X result, selective copying, and the copying bound of Jelassi et al. (theorem 2.7) with its proof.
