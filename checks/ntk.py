import math
import torch

near = lambda a, b, tol=1e-4: torch.testing.assert_close(torch.as_tensor(a, dtype=torch.double), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
D2 = torch.double
torch.manual_seed(0)

# Formula (5) against gradient flow, integrated by Runge-Kutta on a linear model.
Phi, phi_new = torch.randn(4, 9, dtype=D2) / 3, torch.randn(3, 9, dtype=D2) / 3
theta0, goal = torch.randn(9, dtype=D2), torch.randn(4, dtype=D2)
Kt, kn = Phi @ Phi.T, phi_new @ Phi.T
flow = lambda th: -Phi.T @ (Phi @ th - goal)
th, h = theta0.clone(), 1 / torch.linalg.eigvalsh(Kt)[-1].item()
for _ in range(int(30 / (h * torch.linalg.eigvalsh(Kt)[0].item())) + 1):
    k1 = flow(th); k2 = flow(th + h / 2 * k1); k3 = flow(th + h / 2 * k2); k4 = flow(th + h * k3)
    th = th + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
formula = kn @ torch.linalg.solve(Kt, goal) + phi_new @ theta0 - kn @ torch.linalg.solve(Kt, Phi @ theta0)
near(phi_new @ th, formula, 1e-8)

# The two-layer linear network: its kernel at the end of training is formula (4).
def train(m, y, start=None, scale=None):
    scale = m**-0.5 if scale is None else scale
    p = torch.randn(2, m, dtype=D2) if start is None else start
    out = lambda q: scale * (q[0] * q[1]).sum()
    size = lambda q: scale**2 * (q**2).sum()
    flow = lambda q: -(out(q) - y) * scale * q.flip(0)
    first, h = (size(p).item(), out(p).item()), 0.01
    for _ in range(3000):
        k1 = flow(p); k2 = flow(p + h / 2 * k1); k3 = flow(p + h / 2 * k2); k4 = flow(p + h * k3)
        p = p + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    near(out(p), y, 1e-6)
    return first, size(p).item()
for m in (3, 100):
    (k0, u0), end = train(m, 2.0)
    near(end, math.sqrt(k0**2 + 4 / m * (4 - u0**2)), 1e-6)
near(train(1, 2.0, torch.tensor([[2**0.5], [0.0]], dtype=D2))[1], 4.47, 3e-3)
near([math.sqrt(4 + 16 / m) for m in (1, 100)], [4.47, 2.04], 4e-3)
near(math.sqrt(4 + 16 / 1e4), 2.0004, 1e-6)

# Weights of variance 1/m and no prefactor: the kernel moves at every width.
wide = torch.randn(2, 4000, dtype=D2) / 4000**0.5
(k0, u0), end = train(4000, 2.0, wide, 1.0)
near(k0, 2, 0.1); near(end, 4.47, 0.05)
