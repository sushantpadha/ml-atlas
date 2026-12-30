import math
import torch

torch.set_default_dtype(torch.double)
points = torch.tensor([[1., 1.], [0., 1.], [1., 0.], [3., 3.], [4., 3.], [3., 4.]])
side = torch.tensor([-1., -1., -1., 1., 1., 1.])
w, b = torch.tensor([0.5, 0.5]), -2.0
s = points @ w + b
print("scores", s.tolist(), "margin", 1 / w.norm().item())
assert (side * s >= 1).all() and (side * s == 1).tolist() == [True, False, False, True, False, False]
assert round(1 / w.norm().item(), 2) == 1.41 and round((points[3] - points[0]).norm().item(), 2) == 2.83
# The two nonzero coefficients certify the maximum margin.
a = torch.tensor([0.25, 0, 0, 0.25, 0, 0])
torch.testing.assert_close((a * side) @ points, w)
assert (a * side).sum() == 0

# Every direction on a fine grid: none gives a larger margin.
t = torch.linspace(0, 2 * math.pi, 7201)
D = torch.stack([t.cos(), t.sin()], 1)
gap = (D @ points[3:].T).min(1).values - (D @ points[:3].T).max(1).values
assert abs(gap.max() / 2 - 2**0.5) < 1e-6
print("best direction", D[gap.argmax()])

# The dual and primal values agree for both problems.
def certificate(X, y, v, c, alpha, C=None):
    z = y * (X @ v + c)
    torch.testing.assert_close((alpha * y) @ X, v)
    assert (alpha * y).sum().abs() < 1e-10 and (alpha >= 0).all()
    assert (alpha[z > 1] == 0).all()
    primal = 0.5 * v @ v
    if C is None:
        assert (z >= 1).all()
    else:
        assert (alpha <= C).all() and (alpha[z < 1] == C).all()
        primal += C * hinge(z).sum()
    torch.testing.assert_close(primal, alpha.sum() - 0.5 * v @ v)
    return z


hinge = lambda z: (1 - z).clamp(min=0)
certificate(points, side, w, b, a)
assert s.tolist() == [-1, -1.5, -1.5, 1, 1.5, 1.5]
for width in (1., 5., 100.):
    X = torch.tensor([[-width, 0], [width, 0], [0., 2.]])
    certificate(X, torch.tensor([-1., -1., 1.]), torch.tensor([0., 1.]), -1., torch.tensor([.25, .25, .5]))

P = torch.cat([points, torch.tensor([[1.5, 1.5]])])
y = torch.cat([side, torch.ones(1)])
for C in [1., 1.5, 2., 3., 4., 5.]:
    u = min(C / 2, 2.)
    v = torch.full((2,), u)
    alpha = torch.tensor([1., 0, 0, 0, 0, 0, 1]) * (2 * u)
    z = certificate(P, y, v, -1 - 2*u, alpha, C)
    if C in (1., 2., 5.):
        assert (round(1 / v.norm().item(), 2), hinge(z[-1]).item()) == {
            1: (1.41, 1.5), 2: (.71, 1), 5: (.35, 0)
        }[C]
    if C == 2:
        for c in torch.linspace(-3., -2., 33):
            certificate(P, y, v, c, alpha, C)
    if C == 5:
        certificate(P, y, v, -5., alpha)
grid = torch.linspace(-1., 1., 51)
torch.testing.assert_close(hinge(grid) + hinge(-grid), torch.full_like(grid, 2.))
torch.testing.assert_close(w @ w.sign(), w.norm(p=1))
# Slopes of hinge and logistic loss.
z = torch.tensor([-1., 0.5, 3.], requires_grad=True)
hinge(z).sum().backward()
assert z.grad.tolist() == [-1, -1, 0]
v = torch.tensor([3.], requires_grad=True)
torch.nn.functional.softplus(-v).sum().backward()
assert v.grad.item() < 0 and math.isclose(v.grad.item(), -torch.sigmoid(torch.tensor(-3.)).item())

# Prediction prompt: the positive point at (3, 3) is moved to (2, 2).
near = torch.cat([points[:3], torch.tensor([[2., 2.]]), points[4:]])
gap = (D @ near[3:].T).min(1).values - (D @ near[:3].T).max(1).values
print("moved", (gap.max() / 2).item())
assert round((gap.max() / 2).item(), 2) == 0.71

torch.set_default_dtype(torch.float)

torch.set_default_dtype(torch.double)
for i in (1, 2, 4, 5):
    keep = torch.arange(6) != i
    certificate(points[keep], side[keep], w, b, a[keep])
    assert side[i] * (points[i] @ w + b) > 0
certificate(points.repeat(2, 1), side.repeat(2), w, b, a.repeat(2) / 2)
for path in ("M40 236V16M40 236H282", "M40 60L216 236", "M40 148L128 236M84 16L260 192"):
    assert path in open("book/chapters/svm.mdx").read()
torch.set_default_dtype(torch.float)

scores = torch.linspace(-3., 3., 121, dtype=torch.double)
for eta in (0, .01, .49, .5, .51, .99, 1):
    risk = eta * hinge(scores) + (1 - eta) * hinge(-scores)
    assert math.isclose(risk.min().item(), 2 * min(eta, 1 - eta), abs_tol=1e-12)
