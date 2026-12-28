import math
import torch

torch.set_default_dtype(torch.double)
rocks = torch.tensor([[1., 1.], [0., 1.], [1., 0.], [3., 3.], [4., 3.], [3., 4.]])
side = torch.tensor([-1., -1., -1., 1., 1., 1.])
w, b = torch.tensor([0.5, 0.5]), -2.0
s = rocks @ w + b
print("scores", s.tolist(), "margin", 1 / w.norm().item())
assert (side * s >= 1).all() and (side * s == 1).tolist() == [True, False, False, True, False, False]
assert round(1 / w.norm().item(), 2) == 1.41 and round((rocks[3] - rocks[0]).norm().item(), 2) == 2.83
# Balanced forces on the two touching rocks prove that the channel is the widest one.
a = torch.tensor([0.25, 0, 0, 0.25, 0, 0])
torch.testing.assert_close((a * side) @ rocks, w)
assert (a * side).sum() == 0

# Every direction on a fine grid: none gives a wider channel.
t = torch.linspace(0, 2 * math.pi, 7201)
D = torch.stack([t.cos(), t.sin()], 1)
gap = (D @ rocks[3:].T).min(1).values - (D @ rocks[:3].T).max(1).values
assert abs(gap.max() / 2 - 2**0.5) < 1e-6
print("best direction", D[gap.argmax()])

# Soft channel with a rock at (1.5, 1.5). Points and solution are symmetric, so search w = u (1, 1).
P, y = torch.cat([rocks, torch.tensor([[1.5, 1.5]])]), torch.cat([side, torch.ones(1)])
U, B = torch.meshgrid(torch.linspace(0, 2.2, 1101), torch.linspace(-6, 1, 1401), indexing="ij")
hinge = lambda z: (1 - z).clamp(min=0)
rows = {}
for C in (1., 2., 5.):
    cost = U**2 + C * sum(hinge(l * (p.sum() * U + B)) for p, l in zip(P, y))
    i = cost.argmin()
    u, c = U.flatten()[i].item(), B.flatten()[i].item()
    rows[C] = (round(1 / (u * 2**0.5), 2), round(hinge(torch.tensor(3 * u + c)).item(), 2), round(-c / u, 2))
    # Small moves away from the symmetric line do not help either.
    full = lambda v, d: 0.5 * v @ v + C * hinge(y * (P @ v + d)).sum()
    best = full(torch.tensor([u, u]), c)
    torch.manual_seed(0)
    for e in 0.02 * torch.randn(3000, 3):
        assert full(torch.tensor([u, u]) + e[:2], c + e[2]) >= best - 1e-6
print(rows)
assert {k: v[:2] for k, v in rows.items()} == {1.0: (1.41, 1.5), 2.0: (0.71, 1.0), 5.0: (0.35, 0.0)}
assert rows[1.0][2] == 4.0

# Slopes of hinge and logistic loss.
z = torch.tensor([-1., 0.5, 3.], requires_grad=True)
hinge(z).sum().backward()
assert z.grad.tolist() == [-1, -1, 0]
v = torch.tensor([3.], requires_grad=True)
torch.nn.functional.softplus(-v).sum().backward()
assert v.grad.item() < 0 and math.isclose(v.grad.item(), -torch.sigmoid(torch.tensor(-3.)).item())

# Prediction prompt: the open rock at (3, 3) is moved to (2, 2).
near = torch.cat([rocks[:3], torch.tensor([[2., 2.]]), rocks[4:]])
gap = (D @ near[3:].T).min(1).values - (D @ near[:3].T).max(1).values
print("moved", (gap.max() / 2).item())
assert round((gap.max() / 2).item(), 2) == 0.71

at = lambda p, q: f"{40 + 44 * p:.0f} {236 - 44 * q:.0f}"
assert all((w[0] * p + w[1] * q + b).item() == r for p, q, r in ((0, 4, 0), (4, 0, 0), (0, 2, -1), (2, 0, -1), (1, 5, 1), (5, 1, 1)))
fig = {"mid": f"M{at(0, 4)}L{at(4, 0)}", "walls": f"M{at(0, 2)}L{at(2, 0)}M{at(1, 5)}L{at(5, 1)}"}
page = open("src/chapters/svm.mdx").read()
assert all(p in page for p in fig.values())
torch.set_default_dtype(torch.float)
