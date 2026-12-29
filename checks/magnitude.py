from pathlib import Path

import torch


def net(w, x):
    u1, v1, u2, v2 = w
    return v1 * torch.relu(u1 * x) + v2 * torch.relu(u2 * x)


def prune(w, keep):
    order = torch.argsort(w.abs(), descending=True, stable=True)
    mask = torch.zeros_like(w)
    mask[order[:keep]] = 1
    return mask


x = torch.linspace(-1, 1, 201, dtype=torch.double)
w = torch.tensor([2., .4, .5, 1.], dtype=torch.double)
# Same function after scaling the first unit's weights by c and 1/c.
rescaled = torch.tensor([1., .8, .5, 1.], dtype=torch.double)
torch.testing.assert_close(net(w, x), net(rescaled, x))
torch.testing.assert_close(net(w, x), 1.3 * torch.relu(x))
mask, mask_rescaled = prune(w, 3), prune(rescaled, 3)
assert mask.tolist() == [1, 0, 1, 1] and mask_rescaled.tolist() == [1, 1, 0, 1]
masked = net(w * mask, x)
torch.testing.assert_close(masked, .5 * torch.relu(x))
torch.testing.assert_close(net(rescaled * mask_rescaled, x), .8 * torch.relu(x))

# Retrain the survivors with the mask held fixed.
theta = (w * mask).clone().requires_grad_()
opt = torch.optim.SGD([theta], lr=.3)
for _ in range(2000):
    opt.zero_grad()
    ((net(theta * mask, x) - net(w, x)) ** 2).mean().backward()
    opt.step()
refit = net(theta.detach() * mask, x)
torch.testing.assert_close(refit, net(w, x), atol=1e-6, rtol=0)

# Unequal curvature: the smaller weight costs more to remove.
h = torch.tensor([10., 1.])
opt_w = torch.tensor([.5, 1.])
delta = .5 * h * opt_w ** 2
torch.testing.assert_close(delta, torch.tensor([1.25, .5]))

# Weight decay balances a unit at fixed product, and the ranking then follows the product.
c = torch.linspace(.2, 5, 4801, dtype=torch.double)
for product, size in ((.8, .894), (.5, .707)):
    best = c[(c ** 2 + (product / c) ** 2).argmin()].item()
    assert abs(best - product ** .5) < 1e-3 and round(product ** .5, 3) == size

# Equal curvature at a minimum, but finite deletions with unequal costs.
quartic = lambda v: .5 * ((v[0] - 1) ** 2 + (v[1] - 2) ** 2) + 10 * (v[0] - 1) ** 4
at = torch.tensor([1., 2.], dtype=torch.double)
torch.testing.assert_close(torch.autograd.functional.hessian(quartic, at), torch.eye(2, dtype=torch.double))
assert quartic([0., 2.]) == 10.5 and quartic([1., 0.]) == 2

# Values, column indices and row offsets of a 1000 by 1000 matrix at 10% density.
stored = 2 * 100_000 + 1001
assert stored == 201_001 and round(1_000_000 / stored) == 5


def path(values, colour, dash=""):
    pts = " ".join(f"{180 + 150 * a:.1f},{190 - 110 * b:.1f}" for a, b in zip(x.tolist(), values.tolist()))
    return f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="3" {dash}/>'


body = (
    '<path d="M30 190H330M180 30V200" stroke="#777" fill="none"/>'
    + path(net(w, x), "#1a1a1a")
    + path(masked, "#c0562b")
    + path(refit, "#f2b134", 'stroke-dasharray="7 6"')
    + '<text x="30" y="208">x = -1</text><text x="330" y="208" text-anchor="end">x = 1</text>'
    + '<text x="188" y="40">output y</text><text x="325" y="42" text-anchor="end">before 1.3</text>'
    + '<text x="325" y="176" text-anchor="end" fill="#c0562b">masked 0.5</text>'
    + '<text x="30" y="70" fill="#8a5a00">retrained: dashed,</text><text x="30" y="88" fill="#8a5a00">on top of before</text>'
)
Path("public/figures/magnitude/paths.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 220" font-family="sans-serif" '
    f'font-size="13" fill="#1a1a1a"><rect width="360" height="220" fill="#fff"/>{body}</svg>\n'
)

import torch

w = torch.tensor([2., .4, .5, 1.])
keep = 3
order = torch.argsort(w.abs(), descending=True, stable=True)
mask = torch.zeros_like(w)
mask[order[:keep]] = 1
print(mask * w)
