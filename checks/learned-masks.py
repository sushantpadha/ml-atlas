import math
from pathlib import Path

import torch

lo, hi, b = -.1, 1.1, 2 / 3
u = (torch.arange(1_000_000, dtype=torch.double) + .5) / 1_000_000


def gate(u, a):
    s = torch.sigmoid((torch.logit(u) + a) / b)
    return (s * (hi - lo) + lo).clamp(0, 1)


def p_open(a):
    return 1 / (1 + math.exp(-(a - b * math.log(-lo / hi))))


def p_one(a):
    return 1 / (1 + math.exp(-(a - b * math.log((1 - lo) / (hi - 1)))))


for a in (-2., 0., 1.5):
    z = gate(u, a)
    assert abs((z > 0).double().mean().item() - p_open(a)) < 1e-5
    assert abs((z == 1).double().mean().item() - p_one(a)) < 1e-5
assert round(p_open(0), 3) == .832 and round(p_one(0), 3) == .168

# Two identical units share a target of 1.
full, one_removed, refit = (.5 + .5 - 1) ** 2, (.5 - 1) ** 2, (1. - 1) ** 2
assert (full, one_removed, refit) == (0, .25, 0)

# Expected FFN weights for independent gates factor into two sums.
pm, pe = torch.tensor([.9, .5, .2]), torch.tensor([.8, .4])
exact = 0.
for bits in range(32):
    g = [(bits >> i) & 1 for i in range(5)]
    prob = 1.
    for bit, p in zip(g, pm.tolist() + pe.tolist()):
        prob *= p if bit else 1 - p
    exact += prob * 2 * sum(g[:3]) * sum(g[3:])
assert abs(exact - 2 * pm.sum().item() * pe.sum().item()) < 1e-6

# Signed penalty with fixed positive multipliers slopes toward less pruning at p=q.
p = torch.tensor(.5, requires_grad=True)
(10 * (p - .5) + 10 * (p - .5) ** 2).backward()
assert p.grad > 0
# One-sided penalty of the code.
for value, expected in ((.4, 10 * .1 + 10 * .01), (.6, 0.)):
    short = max(.5 - value, 0)
    assert abs(10 * short + 10 * short ** 2 - expected) < 1e-12

# Pooled estimate of the released code (l0module.py, train.py) with every gate open, ViT-B/32 widths.
def tower(d, layers=12):
    attention, ffn = 4 * d * d + 4 * d, 2 * d * 4 * d + d + 4 * d
    return layers * (attention + ffn), layers * (attention + 2 * d * 4 * d)


sizes = [tower(768), tower(512)]
apparent = 1 - sum(s[1] for s in sizes) / sum(s[0] for s in sizes)
assert abs(apparent - .000625) < 1e-6

# At p = q the multiplier cancels a rising task loss, so it is negative.
q_ = torch.tensor(.5, requires_grad=True)
slope, = torch.autograd.grad(q_ ** 2, q_)
lam = -slope.item()
at_target = torch.tensor(.5, requires_grad=True)
(at_target ** 2 + lam * (at_target - .5) + (at_target - .5) ** 2).backward()
assert lam < 0 and abs(at_target.grad.item()) < 1e-12

# Endpoint masses in the figure of Louizos et al., at b = 0.5 and a = 0.
assert round(1 / (1 + math.exp(.5 * math.log(hi / -lo))), 2) == .23

# Four gates, each open with probability .6: the expected count is 2.4, the code keeps 2.
assert abs(4 * .6 - 2.4) < 1e-12 and 4 - round(4 - 4 * .6) == 2


def curve(xs, ys, x0, y0, sx, sy, colour):
    pts = " ".join(f"{x0 + sx * i:.1f},{y0 - sy * j:.1f}" for i, j in zip(xs, ys))
    return f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="3"/>'


us = torch.linspace(.001, .999, 400, dtype=torch.double)
body = '<text x="20" y="22">One sample of the gate, a = 0</text>'
body += '<path d="M40 40V150H330" stroke="#777" fill="none"/>'
body += curve(us.tolist(), gate(us, 0).tolist(), 40, 150, 290, 100, "#1a1a1a")
body += '<text x="30" y="54" text-anchor="end">1</text><text x="30" y="154" text-anchor="end">0</text>'
body += '<text x="40" y="168">u = 0</text><text x="330" y="168" text-anchor="end">u = 1</text>'
body += '<text x="20" y="206">Expected open gates out of 8</text>'
body += '<path d="M40 220V330H330" stroke="#777" fill="none"/>'
alphas = [-6 + i / 20 for i in range(241)]
body += curve([(a + 6) / 12 for a in alphas], [8 * p_open(a) for a in alphas], 40, 330, 290, 12.5, "#c0562b")
body += '<text x="30" y="234" text-anchor="end">8</text><text x="30" y="334" text-anchor="end">0</text>'
body += '<text x="40" y="348">a = -6</text><text x="330" y="348" text-anchor="end">a = 6</text>'
Path("public/figures/learned-masks/gate.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 360" font-family="sans-serif" '
    f'font-size="13" fill="#1a1a1a"><rect width="360" height="360" fill="#fff"/>{body}</svg>\n'
)

import math
import torch

lo, hi, b = -.1, 1.1, 2 / 3
a = torch.zeros(8, requires_grad=True)
u = torch.rand(8).clamp(1e-6, 1 - 1e-6)
s = torch.sigmoid((torch.logit(u) + a) / b)
z = (s * (hi - lo) + lo).clamp(0, 1)
expected_open = torch.sigmoid(a - b * math.log(-lo / hi)).sum()
expected_open.backward()
print(z, expected_open, a.grad)
