import math
import torch

torch.set_default_dtype(torch.double)
T = torch.tensor
log2 = math.log(2)


def H(p):
    return -torch.xlogy(p, p).sum(-1)


def CE(p, q):
    return -torch.xlogy(p, q).sum(-1)


def KL(p, q):
    return CE(p, q) - H(p)


def near(value, shown, places=4):
    assert round(float(value), places) == shown, (float(value), shown)


# Linear reward, Brier loss and log loss on three forecasts.
p = T([.5, .3, .2])
onehot = torch.eye(3)


def brier(p, q):
    return (p * ((onehot - q) ** 2).sum(1)).sum()


for q, linear, quad, logloss in [
    (p, .38, .62, 1.0297), (T([.7, .2, .1]), .43, .68, 1.1217), (T([1., 0, 0]), .5, 1., math.inf)
]:
    near(p @ q, linear, 2)
    near(brier(p, q), quad, 2)
    near(CE(p, q), logloss)
    torch.testing.assert_close(brier(p, q), ((q - p) ** 2).sum() + 1 - (p ** 2).sum())
near(((onehot[0] - T([.5, .25, .25])) ** 2).sum(), .375, 3)
near(((onehot[0] - T([.5, .5, 0])) ** 2).sum(), .5, 1)

# The decomposition example, the unit change and the perplexities.
a, b = T([.5, .25, .25]), T([.125, .125, .75])
for value, nats, bits in [(H(a), 1.0397, 1.5), (CE(a, b), 1.6315, 2.3538),
                          (KL(a, b), .5918, .8538), (KL(b, a), .5640, .8137)]:
    near(value, nats)
    near(value / log2, bits)
near(1 / log2, 1.4427)
near(CE(a, b).exp(), 5.11, 2)
near(H(a).exp(), 2.83, 2)

# The divergence breaks the triangle inequality.
x, y, z = T([.5, .5]), T([.25, .75]), T([.1, .9])
near(KL(x, z), .511, 3)
near(KL(x, y), .144, 3)
near(KL(y, z), .092, 3)
assert KL(x, z) > KL(x, y) + KL(y, z)


# Zero-one score: proper only when tied modes share the reward.
def zero_one(p, q):
    modes = q == q.max()
    return 1 - p[modes].sum() / modes.sum()


truth, uniform = T([.5, .3, .2]), T([1., 1, 1]) / 3
near(zero_one(truth, truth), .5, 1)
near(zero_one(truth, uniform), .6667)
assert zero_one(truth, truth) == zero_one(truth, T([.9, .05, .05]))
assert 1 - truth[uniform == uniform.max()].sum() < zero_one(truth, truth)

# Identity, inequality and the entropy range on random pairs, including zeros in p.
gen = torch.Generator().manual_seed(0)
ps = torch.rand(10000, 4, generator=gen)
ps[::3, 0] = 0
ps /= ps.sum(1, keepdim=True)
qs = torch.rand(10000, 4, generator=gen) + 1e-3
qs /= qs.sum(1, keepdim=True)
kl = torch.special.xlogy(ps, ps / qs).sum(1)
torch.testing.assert_close(CE(ps, qs), H(ps) + kl)
assert (kl >= 0).all() and (H(ps) >= 0).all() and (H(ps) <= math.log(4)).all()

# Locality: no random misreport beats the truth under the log loss.
def draws():
    w = torch.rand(100000, 3, generator=gen) + 1e-3
    return w / w.sum(1, keepdim=True)


ps, qs = draws(), draws()
gains = {name: (ps * (s(ps) - s(qs))).sum(1).max().item()
         for name, s in [("log", lambda v: -v.log()), ("linear", lambda v: -v), ("square", lambda v: (1 - v) ** 2)]}
assert gains["log"] <= 1e-12
near(gains["linear"], .15, 2)
near(gains["square"], .03, 2)

# Two perturbed coordinates: the bounds in the proof of the locality theorem.
for p1, p2, h in [(.2, .3, .05), (.2, .3, -.05), (.6, .1, .02)]:
    df = -math.log(p1 + h) + math.log(p1)
    dg = -math.log(p2 - h) + math.log(p2)
    assert p1 * df + p2 * dg >= 0 >= (p1 + h) * df + (p2 - h) * dg
    assert -p2 / p1 * dg <= df <= -(p2 - h) / (p1 + h) * dg

# Code lengths: Bishop's dyadic code, rounded lengths and a Huffman code.
dyadic = T([1 / 2, 1 / 4, 1 / 8, 1 / 16] + [1 / 64] * 4)
words = ["0", "10", "110", "1110", "111100", "111101", "111110", "111111"]
assert not any(y.startswith(x) for x in words for y in words if x != y)
lengths = T([float(len(w)) for w in words])
near(dyadic @ lengths, 2.)
near(H(dyadic) / log2, 2.)
assert sum(2.0 ** -len(w) for w in words) <= 1
near(H(p) / log2, 1.4855)
rounded = (-p.log2()).ceil()
assert rounded.tolist() == [1, 2, 3] and (2 ** -rounded).sum() == .875
near(p @ rounded, 1.7, 1)
near(p @ T([1., 2, 2]), 1.5, 1)
# The identity behind the lower bound, on the rounded lengths.
Z = (2 ** -rounded).sum()
torch.testing.assert_close(p @ rounded, H(p) / log2 + KL(p, 2 ** -rounded / Z) / log2 - Z.log2())

# Arithmetic coding of AIXI.
rho = .45 * .6 * .35 * .2
near(rho, .0189)
near(-math.log2(rho), 5.73, 2)
assert math.ceil(-math.log2(rho)) + 1 == 7

# Hardy-Weinberg family: forward and reverse fits of the counts (6, 1, 3).
ph = T([.6, .1, .3])
t = torch.linspace(0, 1, 100001)[1:-1]
family = torch.stack([t * t, 2 * t * (1 - t), (1 - t) ** 2], 1)


def member(theta):
    return T([theta ** 2, 2 * theta * (1 - theta), (1 - theta) ** 2])


forward = CE(ph, family)
assert abs(t[forward.argmin()] - .65) < 1e-4
near((2 * ph[0] + ph[1]) / 2, .65, 2)  # moment matching
torch.testing.assert_close(member(.65), T([.4225, .455, .1225]))
near(H(ph), .8979)
near(CE(ph, member(.65)), 1.2256)
near(KL(ph, member(.65)), .3276)
reverse = torch.special.xlogy(family, family / ph).sum(1)
minima = ((reverse[1:-1] < reverse[:-2]) & (reverse[1:-1] < reverse[2:])).nonzero() + 1
assert len(minima) == 1
i = minima.item()
near(t[i], .876, 3)
assert [round(v, 2) for v in family[i].tolist()] == [.77, .22, .02]
near(reverse[i], .312, 3)
near(KL(ph, family[i]), .666, 3)

# Counts (4, 2, 4) from the exercise.
ph = T([.4, .2, .4])
assert abs(t[CE(ph, family).argmin()] - .5) < 1e-4
near(2 * ph[0] + ph[1], 1.)
near(CE(ph, member(.5)), 1.2477)
torch.testing.assert_close(CE(ph, member(.5)), T(1.8 * log2))
near(H(ph), 1.0549)
near(KL(ph, member(.5)), .1927)

# A misspecified constant model: the best value follows the input weights.
r = torch.linspace(0, 1, 100001)[1:-1]
for weight, best in [(.5, .5), (.9, .26)]:
    loss = sum(w * -(y * r.log() + (1 - y) * (1 - r).log()) for w, y in [(weight, .2), (1 - weight, .8)])
    assert abs(r[loss.argmin()] - best) < 1e-4

# Add-one smoothing as the MAP estimate under Dirichlet(2, 2, 2).
counts = T([3., 1, 0])
smoothed = (counts + 1) / 7
logits = torch.zeros(3, requires_grad=True)
(-(counts + 1) @ logits.log_softmax(0)).backward(retain_graph=True)
start = logits.grad.clone()
at_answer = smoothed.log().requires_grad_()
(-(counts + 1) @ at_answer.log_softmax(0)).backward()
assert at_answer.grad.abs().max() < 1e-12 < start.abs().max()
assert CE(p, counts / 4) == math.inf
near(CE(p, smoothed), 1.0448)
near(H(p), 1.0297)

# Plug-in entropy is biased downward: exact expectation over all samples of size 4.
expected = 0.
for i in range(5):
    for j in range(5 - i):
        n = [i, j, 4 - i - j]
        prob = math.factorial(4) / math.prod(map(math.factorial, n)) * math.prod(x ** k for x, k in zip(p.tolist(), n))
        expected += prob * H(T(n) / 4).item()
assert expected < H(p)

# The two modes of a Beta posterior.
a, b = 3., 5.
s = torch.linspace(0, 1, 100001)[1:-1]
assert abs(s[((a - 1) * s.log() + (b - 1) * (1 - s).log()).argmax()] - (a - 1) / (a + b - 2)) < 1e-4
assert abs(s[(a * s.log() + b * (1 - s).log()).argmax()] - a / (a + b)) < 1e-4

# The square-root payment is best answered by p squared, normalised.
q = p ** 2 / (p ** 2).sum()
assert p @ q.sqrt() > p @ p.sqrt()
torch.testing.assert_close(p @ q.sqrt(), p.norm())

# Two-peak target: forward and reverse Gaussian fits drawn in the direction section.
grid = torch.linspace(-14, 14, 14001)
dx = grid[1] - grid[0]
def log_normal(m, s): return -((grid - m) / s) ** 2 / 2 - math.log(2 * math.pi) / 2 - torch.as_tensor(s).log()
peaks = torch.logaddexp(log_normal(-2.5, .7), log_normal(2.5, .7)) - math.log(2)
def ahead(m, s): return ((peaks - log_normal(m, s)) * peaks.exp()).sum() * dx
def back(m, s): return ((log_normal(m, s) - peaks) * log_normal(m, s).exp()).sum() * dx
wide = math.sqrt(.49 + 2.5 ** 2)
assert round(wide, 2) == 2.60 and round(ahead(0., wide).item(), 2) == .62
fit = T([2.5, -.3]).requires_grad_()
search = torch.optim.LBFGS([fit], max_iter=300, line_search_fn="strong_wolfe")
def closure():
    search.zero_grad(); loss = back(fit[0], fit[1].exp()); loss.backward(); return loss
search.step(closure)
centre, width = fit[0].item(), fit[1].exp().item()
assert round(centre, 2) == 2.50 and round(width, 2) == .70
assert abs(back(centre, width).item() - math.log(2)) < .001 and round(ahead(centre, width).item()) == 12

torch.set_default_dtype(torch.float32)
