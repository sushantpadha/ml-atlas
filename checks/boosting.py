import math
import torch

wind, late = torch.arange(1., 7.), torch.tensor([2., 3., 1., 9., 10., 11.])

def stump(x, r):
    """Best cut for squared error, found with running sums."""
    o = x.argsort()
    a, b = x[o], r[o]
    n = len(a)
    k = torch.arange(1., n)
    left = b.cumsum(0)[:-1]
    i = (left**2 / k + (b.sum() - left) ** 2 / (n - k)).argmax()
    return (a[i] + a[i + 1]) / 2, left[i] / (i + 1), (b.sum() - left[i]) / (n - 1 - i)

say = lambda s, x: torch.where(x <= s[0], s[1], s[2])
one = stump(wind, late)
miss = late - say(one, wind)
two = stump(wind, miss)
print("first", one, "misses", miss.tolist(), "second", two)
assert [v.item() for v in one] == [3.5, 2, 10] and miss.tolist() == [0, 1, -1, -1, 0, 1]
assert two[0] == 5.5 and abs(two[1].item() + 0.2) < 1e-6 and two[2] == 1
assert miss.square().sum() == 4 and abs((miss - say(two, wind)).square().sum().item() - 2.8) < 1e-5

# Wanted steps for two losses, by autograd.
F = torch.tensor([0.3, -1.2], requires_grad=True)
y = torch.tensor([1., 0.])
g, = torch.autograd.grad(0.5 * (y - F).square().sum(), F)
torch.testing.assert_close(-g, y - F.detach())
g, = torch.autograd.grad(torch.nn.functional.binary_cross_entropy_with_logits(F, y, reduction="sum"), F)
torch.testing.assert_close(-g, y - torch.sigmoid(F.detach()))
# The leaf weight -G / (H + lambda) minimises the second order change.
G, H, lam = 1.7, 2.4, 0.5
w = torch.linspace(-3, 3, 600001, dtype=torch.double)
assert abs(w[(G * w + 0.5 * (H + lam) * w**2).argmin()].item() + G / (H + lam)) < 1e-5

# Rounds against error on simulated data.
def draw(n, seed):
    s = torch.Generator().manual_seed(seed)
    x = 6 * torch.rand(n, generator=s)
    return x, x.sin() + 0.4 * torch.randn(n, generator=s)

(x, t), (xn, tn) = draw(60, 0), draw(4000, 1)
def boost(eta, rounds=1000):
    f, fn = torch.full_like(x, t.mean().item()), torch.full_like(xn, t.mean().item())
    seen, new = [], []
    for _ in range(rounds):
        s = stump(x, t - f)
        f, fn = f + eta * say(s, x), fn + eta * say(s, xn)
        seen.append((f - t).square().mean().item())
        new.append((fn - tn).square().mean().item())
    return seen, new
seen, fast = boost(1.0)
slow = boost(0.1)[1]
low = lambda v: (min(range(len(v)), key=v.__getitem__) + 1, round(min(v), 3), round(v[-1], 3))
print("full steps", low(fast), "small steps", low(slow), "training", seen[-1])
assert all(b <= a + 1e-6 for a, b in zip(seen, seen[1:])) and seen[-1] < 0.01
assert 15 <= low(fast)[0] <= 25 and round(low(fast)[2], 2) == 0.28 and 110 <= low(slow)[0] <= 150
assert low(slow)[1] < low(fast)[1] and low(slow)[2] < 0.21 and round(low(slow)[1], 2) == 0.18
assert round(0.4**2, 2) == 0.16

# A second linear fit to the misses of a linear fit finds nothing.
A = torch.stack([torch.ones(60), x], 1).double()
fit = lambda r: A @ torch.linalg.lstsq(A, r[:, None]).solution[:, 0]
r = t.double() - fit(t.double())
assert fit(r).abs().max() < 1e-9

# Prediction prompt: the second stump is added with a learning rate of one half.
half = (miss - 0.5 * say(two, wind)).square().sum().item()
print("half step", half)
assert abs(half - 3.1) < 1e-5

marks = sorted({round(10 ** (3 * i / 60)) for i in range(61)})
PX = lambda m: 48 + 107 * math.log10(m)
PY = lambda e: 176 - 520 * e
path = lambda v: "M" + "L".join(f"{PX(m):.1f} {PY(v[m - 1]):.0f}" for m in marks if v[m - 1] <= 0.3)
fig = {"train": path(seen), "fast": path(fast), "slow": path(slow)}
page = open("book/chapters/boosting.mdx").read()
assert all(p in page for p in fig.values())

# A target typed as 900: squared error isolates it, absolute loss recovers 2 and 10.
bad = torch.tensor([2., 3., 1., 9., 10., 900.])
assert [v.item() for v in stump(wind, bad)] == [5.5, 5, 900]
F0 = 6.0  # a median of the targets: three lie below and three above
assert (bad < F0).sum() == 3 and (bad > F0).sum() == 3
s = stump(wind, (bad - F0).sign())
assert s[0] == 3.5
left = wind <= 3.5
step = [torch.quantile(bad[m] - F0, 0.5).item() for m in (left, ~left)]
assert step == [-4, 4] and [F0 + v for v in step] == [2, 10]
# Squared error: the change in training error for any step size.
h = say(two, wind)
for eta in (0.1, 0.5, 1.0, 1.7):
    assert abs((miss - eta * h).square().sum() - (miss.square().sum() - eta * (2 - eta) * h.square().sum())) < 1e-5
# Second order score with K examples and squared error is half the tree gain.
m = wind <= 5.5
score = lambda r: r.sum() ** 2 / len(r)
gain = lambda r: (r - r.mean()).square().sum()
assert abs(0.5 * (score(miss[m]) + score(miss[~m]) - score(miss)) - 0.5 * (gain(miss) - gain(miss[m]) - gain(miss[~m]))) < 1e-6
# Quantile loss: pseudo-residual 0.9 above and -0.1 below.
F = torch.tensor([0., 0.], requires_grad=True)
u = torch.tensor([1., -1.]) - F
g, = torch.autograd.grad(torch.maximum(0.9 * u, -0.1 * u).sum(), F)
torch.testing.assert_close(-g, torch.tensor([0.9, -0.1]))

# One round with the log loss: was the crossing more than 2 minutes late?
c = (late > 2).double()
assert c.tolist() == [0, 1, 0, 1, 1, 1]
F0 = math.log(2)
r = c - torch.sigmoid(torch.full((6,), F0, dtype=torch.double))
cut = stump(wind.double(), r)
assert cut[0] == 3.5
left = wind <= 3.5
curv = 2 / 3 * 1 / 3
w = [(r[m].sum() / (m.sum() * curv)).item() for m in (left, ~left)]
F = F0 + torch.where(left, w[0], w[1])
p = torch.sigmoid(F)
loss = lambda F: torch.nn.functional.binary_cross_entropy_with_logits(F, c).item()
before, after = loss(torch.full_like(c, F0)), loss(F)
print("log loss round", w, p[[0, 5]].tolist(), before, after)
assert [round(v, 6) for v in w] == [-1.5, 1.5] and [round(p[0].item(), 2), round(p[5].item(), 2)] == [0.31, 0.90]
assert round(before, 3) == 0.637 and round(after, 3) == 0.372
# The pseudo-residual of the exponential loss is the label times the weight.
Fe = torch.tensor([0.4, -0.7], requires_grad=True)
s = torch.tensor([1., 1.])
g, = torch.autograd.grad(torch.exp(-s * Fe).sum(), Fe)
torch.testing.assert_close(-g, s * torch.exp(-s * Fe.detach()))
