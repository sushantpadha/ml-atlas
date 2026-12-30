import math

import torch

torch.manual_seed(0)
py = torch.rand(4, dtype=torch.double).softmax(0)
pyx = torch.rand(4, dtype=torch.double).softmax(0)
r = pyx / py
ys = torch.cartesian_prod(*[torch.arange(4)] * 3)
joint = torch.stack([pyx[ys[:, i]] * torch.stack([py[ys[:, j]] for j in range(3) if j != i]).prod(0)
                     for i in range(3)], 1) / 3
posterior = joint / joint.sum(1, keepdim=True)
torch.testing.assert_close(posterior, r[ys] / r[ys].sum(1, keepdim=True))
best = -(joint * posterior.log()).sum()
mi_x = (pyx * r.log()).sum()
mixture = joint.sum(1)
kl = (mixture * (mixture / py[ys].prod(1)).log()).sum()
torch.testing.assert_close(math.log(3) - best, mi_x - kl)
assert kl >= 0 and [round(math.log(k), 1) for k in (256, 65536)] == [5.5, 11.1]

# The two divergences exactly account for the loss of information with an imperfect score.
offsets = torch.tensor([0.3, 0.0, 0.0, 0.0], dtype=torch.double)
other = (r.log() + offsets)[ys].log_softmax(1)
misfit = (mixture[:, None] * posterior * (posterior.log() - other)).sum()
gain = math.log(3) + (joint * other).sum()
torch.testing.assert_close(mi_x - gain, kl + misfit)

# Under the all-negative law, the gap decreases under averaging.
variance = py @ (r - 1).square()
previous = mi_x
for count in range(2, 7):
    lists = torch.cartesian_prod(*([torch.arange(4)] * count))
    Q = py[lists].prod(1)
    R = r[lists].mean(1)
    gap = Q @ (R * R.log())
    assert 0 <= gap <= previous + 1e-12 and gap <= variance / count
    torch.testing.assert_close(Q @ (R - 1).square(), variance / count)
    omitted = (r[lists].sum(1, keepdim=True) - r[lists]) / (count - 1)
    torch.testing.assert_close(omitted.mean(1), R)
    assert (R * R.log() <= (omitted * omitted.log()).mean(1) + 1e-12).all()
    if count == 3:
        torch.testing.assert_close(gap, kl)
    previous = gap

# Correlated Gaussian pair, one coordinate: Var[r] under p(x)p(y), averaged over x, is e^(2I) - 1.
rho = .5
g = torch.linspace(-12, 12, 2401, dtype=torch.double)
x, y = g[:, None], g[None, :]
product = torch.exp(-(x*x + y*y) / 2) / (2 * math.pi)
dens = torch.exp(-(x*x - 2*rho*x*y + y*y) / (2 * (1 - rho*rho))) / (2 * math.pi * math.sqrt(1 - rho*rho))
var_r = torch.trapezoid(torch.trapezoid(dens.square() / product, g), g).item() - 1
info = -.5 * math.log(1 - rho*rho)
assert math.isclose(var_r, math.expm1(2 * info), rel_tol=1e-6)
assert round(math.expm1(4) / 512, 1) == .1 and round(math.expm1(16) / 512, -3) == 17000
# Table row 8 - log K, and the McAllester-Stratos cap for a million samples.
assert [round(8 - math.log(k), 1) for k in (64, 128, 256, 512)] == [3.8, 3.1, 2.5, 1.8]
assert round(2 * math.log(10**6) + 5) == 33

# Certificate from a held-out loss of 1.2 nats among 512 candidates.
assert round(math.log(512) - 1.2, 2) == 5.04 and round(math.log(512), 2) == 6.24
