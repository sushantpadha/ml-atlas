PASS

Checked the mask algebra, weights, gradients, broadcast shapes, and CPU behavior. Vaswani et al. §3.2.3 and the PyTorch API references support the conventions. The CPU check passed.

Fixed the nonempty-row condition, the inference scope, and the finite-sentinel explanation. Empty-row behavior is scoped to the tested CPU SDPA path.

See the masking derivation and Boolean conventions in book/chapters/masks.mdx and the corresponding assertions in checks/masks.py.

Strict review for issue #9: Rewritten in the register of STYLE.md; claims and numbers kept.
