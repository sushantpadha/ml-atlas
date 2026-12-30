import torch

torch.set_default_dtype(torch.float64)
torch.manual_seed(0)

def ln(x, eps=0.0):
    return torch.nn.functional.layer_norm(x, x.shape[-1:], eps=eps)

# Axis example.
X = torch.tensor([[1., 2., 6.], [5., 4., 0.], [3., 9., 3.]])
row = ln(X)[0]
col = ((X - X.mean(0)) / X.std(0, correction=0))[:, 0]
assert row.numpy().round(3).tolist() == [-0.926, -0.463, 1.389]
assert col.numpy().round(3).tolist() == [-1.225, 1.225, 0.0]
assert X[0].mean() == 3 and abs(X[0].var(correction=0) - 14 / 3) < 1e-12

# Sample shown in the chapter.
import torch

x = torch.tensor([1., 2., 6.], dtype=torch.float64, requires_grad=True)
q = torch.tensor([1., 0., 0.], dtype=torch.float64)    # gradient at the output
y = torch.nn.functional.layer_norm(x, (3,), eps=0)
y.backward(q)

h = y.detach()
s = x.detach().std(correction=0)
by_hand = (q - q.mean() - h * (q * h).mean()) / s
torch.testing.assert_close(x.grad, by_hand)
print(x.grad)                                          # about [0.176, -0.220, 0.044]
assert x.grad.numpy().round(3).tolist() == [0.176, -0.22, 0.044]
assert x.grad.sum().abs() < 1e-12 and x.grad.dot(x.detach()).abs() < 1e-12

# Jacobian, spectrum, epsilon.
for d, eps in [(2, 0.), (3, 0.), (7, 0.), (2, .3), (7, .3)]:
    v = torch.randn(d)
    J = torch.autograd.functional.jacobian(lambda z: ln(z, eps), v)
    s = (v.var(correction=0) + eps).sqrt()
    h = (v - v.mean()) / s
    one = torch.ones(d)
    want = (torch.eye(d) - torch.outer(one, one) / d - torch.outer(h, h) / d) / s
    torch.testing.assert_close(J, want)
    top = torch.linalg.matrix_norm(J, 2)
    torch.testing.assert_close(top, 1 / s if d > 2 else eps / s**3, atol=1e-10, rtol=1e-8)
    torch.testing.assert_close(J @ h, eps / s**3 * h, atol=1e-10, rtol=1e-8)
    p = torch.randn(d)
    torch.testing.assert_close(v @ J @ p, eps / s**2 * (h @ p), atol=1e-10, rtol=1e-8)

# Matrix invariances: z = x W.
x = torch.tensor([1., 1.])
W = torch.tensor([[0., 1., 2.], [1., 1., 4.]])
assert torch.equal(x @ W, X[0])
torch.testing.assert_close(ln(x @ (10 * W)), row)
shifted = x @ (W + torch.outer(torch.tensor([1., 2.]), torch.ones(3)))
assert shifted.tolist() == [4., 5., 9.]
torch.testing.assert_close(ln(shifted), row)
one_col = W.clone()
one_col[:, 0] *= 10
assert (x @ one_col).tolist() == [10., 2., 6.]
assert ln(x @ one_col).numpy().round(3).tolist() == [1.225, -1.225, 0.0]
Wp = W.clone().requires_grad_()
ln(x @ Wp).dot(q).backward()
assert (Wp.grad * W).sum().abs() < 1e-12
assert Wp.grad.sum(1).abs().max() < 1e-12
columns = (Wp.grad * W).sum(0)
assert columns.numpy().round(3).tolist() == [0.176, -0.441, 0.265]

W3 = (3 * W).requires_grad_()
ln(x @ W3).dot(q).backward()
torch.testing.assert_close(W3.grad, Wp.grad / 3)

# Two-layer pre-LN stack: scale or shift every writer to the residual stream.
d, n = 6, 4

def params():
    r = lambda *s: torch.randn(*s) / 2
    p = {"emb": r(n, d), "head": r(d, 9), "layers": []}
    for _ in range(2):
        p["layers"].append({k: r(d, d) for k in ["q", "k", "v", "o", "w1", "w2"]} | {"bo": r(d), "b2": r(d)})
    return p

def run(p, a=1., eps=0., shift=0., only=False, tied=False):
    w = 1. if only else a
    x = w * p["emb"]
    for i, l in enumerate(p["layers"]):
        h = ln(x, eps)
        A = ((h @ l["q"]) @ (h @ l["k"]).T / d**.5).softmax(-1)
        k = a if (not only or i == 0) else 1.
        x = x + A @ (h @ l["v"]) @ (k * l["o"] + (shift if i == 0 else 0.)) + k * l["bo"]
        h = ln(x, eps)
        x = x + torch.relu(h @ l["w1"]) @ (w * l["w2"]) + w * l["b2"]
    head = (w * p["emb"]).T if tied else p["head"]
    return ln(x, eps) @ head

p = params()
base = run(p)
torch.testing.assert_close(run(p, a=10.), base)
torch.testing.assert_close(run(p, shift=3.), base)
torch.testing.assert_close(run(p, shift=3., eps=1e-5), run(p, eps=1e-5))
assert (run(p, a=10., only=True) - base).abs().max() > .1
assert (run(p, a=10., tied=True) - run(p, tied=True)).abs().max() > 1
for a, eps in [(10., 1e-5), (1e-3, 1e-5)]:
    print(a, eps, (run(p, a=a, eps=eps) - run(p, eps=eps)).abs().max().item())
assert (run(p, a=10., eps=1e-5) - run(p, eps=1e-5)).abs().max() < 1e-3
assert (run(p, a=1e-3, eps=1e-5) - run(p, eps=1e-5)).abs().max() > 1

m = torch.nn.LayerNorm(8)
assert sum(t.numel() for t in m.parameters()) == 16 and m.eps == 1e-5
z = torch.randn(2, 5, 8)
torch.testing.assert_close(m.train()(z), m.eval()(z))
torch.testing.assert_close(m(z)[0, 0], m(z[:1, :1])[0, 0])
# Check-yourself answer for d = 2.
torch.testing.assert_close(ln(torch.tensor([3., 7.])), torch.tensor([-1., 1.]))
print("ok")

torch.set_default_dtype(torch.float32)
