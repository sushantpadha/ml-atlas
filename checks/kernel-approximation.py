import math
import torch

near = lambda a, b, tol=1e-4: torch.testing.assert_close(torch.as_tensor(a, dtype=torch.double), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
D2 = torch.double
torch.manual_seed(0)
X = torch.randn(30, 4, dtype=D2)
G = (-0.5 * torch.cdist(X, X) ** 2).exp()

# Random features approach the kernel, with error falling like one over the root of their number.
def rough(D):
    W, b = torch.randn(D, 4, dtype=torch.double), 2 * math.pi * torch.rand(D, dtype=torch.double)
    F = (2 / D) ** 0.5 * (X @ W.T + b).cos()
    return (F @ F.T - G).square().mean().sqrt().item()
e1, e2 = (sum(rough(D) for _ in range(30)) / 30 for D in (100, 1600))
print("random feature error", e1, e2)
assert 3.5 < e1 / e2 < 4.5

# Formula (3), and the variance of one random feature product.
n = 2_000_000
left, right = torch.tensor([0.3, -0.2], dtype=D2), torch.tensor([-0.5, 0.6], dtype=D2)
gauss = lambda d: math.exp(-float(d @ d) / 2)
W, b = torch.randn(n, 2, dtype=D2), 2 * math.pi * torch.rand(n, dtype=D2)
za, zb = 2**0.5 * (W @ left + b).cos(), 2**0.5 * (W @ right + b).cos()
near(za * zb, (W @ (left - right)).cos() + (W @ (left + right) + 2 * b).cos(), 1e-10)
near((za * zb).mean(), gauss(left - right), 3e-3)
near((za * zb).var(), 1 + gauss(2 * (left - right)) / 2 - gauss(left - right) ** 2, 5e-3)
assert round(math.sqrt(1 / 500), 3) == 0.045

# Nystrom: the error is positive semidefinite, zero on the landmarks, and its trace obeys (2).
mu = torch.linalg.eigvalsh(G).flip(0)
for m in (5, 15):
    low = G[:, :m] @ torch.linalg.solve(G[:m, :m], G[:m])
    error = G - low
    assert torch.linalg.eigvalsh(error).min() > -1e-9 and error[:m, :m].abs().max() < 1e-9
    assert error.trace() >= mu[m:].sum()
    z = torch.linalg.eigh(G[:m, :m])
    root = z.eigenvectors @ torch.diag(z.eigenvalues**-0.5) @ z.eigenvectors.T
    near((G[:, :m] @ root) @ (G[:, :m] @ root).T, low, 1e-8)
    # Formula (4), the change in the ridge coefficients.
    y, lam, I = torch.randn(30, dtype=D2), 0.3, torch.eye(30, dtype=D2)
    gap = torch.linalg.solve(G + lam * I, y) - torch.linalg.solve(low + lam * I, y)
    assert gap.norm() <= torch.linalg.matrix_norm(error, 2) * y.norm() / lam**2
assert 1e12 * 4 == 4e12 and 256 / 7291 < 0.04
