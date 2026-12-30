"""Verify the numbers and identities on the KL divergence page."""

import math

import torch
from torch.distributions import Normal, kl_divergence

torch.set_default_dtype(torch.double)
T = torch.tensor


def KL(p, q):
    return torch.special.xlogy(p, p / q).sum(-1)


def TV(p, q):
    return (p - q).abs().sum(-1) / 2


def binary(a, b):
    return KL(T([a, 1 - a]), T([b, 1 - b]))


def near(value, shown, places=4):
    assert round(float(value), places) == shown, (float(value), shown)


# Running pair: both directions, merging outcomes 2 and 3, total variation.
p, q = T([.5, .25, .25]), T([.125, .125, .75])
near(KL(p, q), .5918)
near(KL(q, p), .5640)
merged_p, merged_q = T([.5, .5]), T([.125, .875])
near(KL(merged_p, merged_q), .4133)
within = KL(p[1:] / p[1:].sum(), q[1:] / q[1:].sum())
near(within, .3569)
near(p[1:].sum() * within, .1784)
near(TV(p, q), .5)
near(binary(.75, .25), .5493)
near(KL(p, q).div(2).sqrt(), .544, 3)

# No triangle inequality.
near(binary(.5, .1), .5108)
near(binary(.5, .25), .1438)
near(binary(.25, .1), .0923)
assert binary(.5, .1) > binary(.5, .25) + binary(.25, .1)


def jeffreys(a, b):
    return binary(a, b) + binary(b, a)


assert jeffreys(.5, .1) > jeffreys(.5, .25) + jeffreys(.25, .1)

# Small total variation with a large divergence.
for eps in (.1, .01):
    log_delta = -1 / eps**2  # delta underflows, so work with its logarithm
    value = eps * (math.log(eps) - log_delta) + (1 - eps) * (
        math.log1p(-eps) - math.log1p(-math.exp(log_delta)))
    assert value > .7 / eps

# Pinsker examples.
near(math.sqrt(.02 / 2), .1)
near(math.sqrt(200 * .001 / 2), .316, 3)

# Chain rule, data processing, convexity, Pinsker and the reverse bound on random laws.
gen = torch.Generator().manual_seed(0)


def laws(*shape):
    w = torch.rand(*shape, generator=gen) ** 3 + 1e-4
    return w / w.sum(-1, keepdim=True)


n = 20000
a, b = laws(n, 12).reshape(n, 3, 4), laws(n, 12).reshape(n, 3, 4)
ax, bx = a.sum(2), b.sum(2)
chain = KL(ax, bx) + (ax * KL(a / ax[..., None], b / bx[..., None])).sum(1)
torch.testing.assert_close(KL(a.flatten(1), b.flatten(1)), chain)

a, b, channel = laws(n, 5), laws(n, 5), laws(n, 5, 3)
out_a, out_b = (a[..., None] * channel).sum(1), (b[..., None] * channel).sum(1)
assert (KL(out_a, out_b) <= KL(a, b) + 1e-12).all()
assert (TV(a, b) <= (KL(a, b) / 2).sqrt() + 1e-12).all()
assert (KL(a, b) <= 2 * TV(a, b) ** 2 / b.min(1).values + 1e-12).all()
c, d, lam = laws(n, 5), laws(n, 5), torch.rand(n, 1, generator=gen)
mixed = KL(lam * a + (1 - lam) * c, lam * b + (1 - lam) * d)
assert (mixed <= lam[:, 0] * KL(a, b) + (1 - lam[:, 0]) * KL(c, d) + 1e-12).all()


# Gaussian closed form.
import torch
from torch.distributions import Normal, kl_divergence


def gaussian_kl(mu1, s1, mu2, s2):
    return torch.log(s2 / s1) + (s1**2 + (mu1 - mu2) ** 2) / (2 * s2**2) - 0.5


mu1, s1, mu2, s2 = torch.tensor([[0.0, 0.0], [1.0, 1.0], [1.0, 0.0], [1.0, 2.0]])
closed = gaussian_kl(mu1, s1, mu2, s2)
library = kl_divergence(Normal(mu1, s1), Normal(mu2, s2))
torch.testing.assert_close(closed, library)
print(closed)  # tensor([0.5000, 0.3181])

near(closed[0], .5)
near(closed[1], .3181)
near(gaussian_kl(T(0.), T(2.), T(0.), T(1.)), .8069)
# The variational autoencoder penalty is the case mu2 = 0, s2 = 1.
mu, s = torch.randn(50, generator=gen), torch.rand(50, generator=gen) + .2
torch.testing.assert_close(gaussian_kl(mu, s, T(0.), T(1.)), (mu**2 + s**2 - 1 - (s**2).log()) / 2)

# Local quadratic behaviour in both directions.
base, step = T([.5, .25, .25]), T([.02, -.01, -.01])
near((step**2 / base).sum() / 2, .0008)
near(KL(base, base + step), .000801, 6)
near(KL(base + step, base), .000800, 6)
for h in (1e-2, 1e-3):
    quadratic = ((h * step) ** 2 / base).sum() / 2
    for value in (KL(base, base + h * step), KL(base + h * step, base)):
        assert abs(value / quadratic - 1) < 2 * h

# Logit perturbations: half the variance under p.
logits, h = base.log(), T([1., -2., .5]) * 1e-4
variance = (base * h**2).sum() - (base @ h) ** 2
near(KL(base, (logits + h).softmax(0)) / (variance / 2), 1.0, 3)

# Bound on the gap of a variational lower bound (check-yourself question).
prior, likelihood, r = T([.5, .5]), T([.9, .2]), T([.5, .5])
joint = prior * likelihood
evidence = joint.sum()
bound = (r * (joint / r).log()).sum()
torch.testing.assert_close(evidence.log() - bound, KL(r, joint / evidence))
print("ok")

torch.set_default_dtype(torch.float32)
