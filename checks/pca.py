import math
import torch

torch.set_default_dtype(torch.double)
X = torch.tensor([[2., 1.], [1., 2.], [-2., -1.], [-1., -2.]])
assert X.mean(0).abs().max() == 0 and (X.T @ X).tolist() == [[10, 8], [8, 10]] and X.square().sum() == 20
values, vectors = torch.linalg.eigh(X.T @ X)
print("variation", values)
torch.testing.assert_close(values, torch.tensor([2., 18.]))
v = vectors[:, 1] * vectors[:, 1].sum().sign()
torch.testing.assert_close(v, torch.full((2,), 2**-0.5))
z = X @ v
shadow = z[:, None] * v
print("codes", z, "shadows", shadow)
assert [round(t, 2) for t in z.tolist()] == [2.12, 2.12, -2.12, -2.12]
torch.testing.assert_close(shadow[0], torch.tensor([1.5, 1.5]))
torch.testing.assert_close(z.square().sum(), torch.tensor(18.))
torch.testing.assert_close((X - shadow).square().sum(), torch.tensor(2.))
assert round((X[0] - shadow[0]).norm().item(), 2) == 0.71

# Any direction: spread kept plus error made is 20, and none keeps more than 18.
for t in torch.linspace(0, math.pi, 181):
    d = torch.stack([t.cos(), t.sin()])
    kept = (X @ d).square().sum()
    lost = (X - (X @ d)[:, None] * d).square().sum()
    assert abs(kept + lost - 20) < 1e-9 and kept <= 18 + 1e-9

# Rank r truncation loses the remaining squares, and random rank r fits do worse.
torch.manual_seed(0)
A = torch.randn(40, 6) @ torch.randn(6, 6)
A = A - A.mean(0)
U, s, Vt = torch.linalg.svd(A, full_matrices=False)
V = Vt[:2].T
torch.testing.assert_close((A - A @ V @ V.T).square().sum(), s[2:].square().sum())
for _ in range(200):
    Q = torch.linalg.qr(torch.randn(6, 2))[0]
    assert (A - A @ Q @ Q.T).square().sum() >= s[2:].square().sum()

# A linear autoencoder with two code units finds the same sheet.
E, D = torch.randn(6, 2, requires_grad=True), torch.randn(2, 6, requires_grad=True)
o = torch.optim.LBFGS([E, D], max_iter=400, line_search_fn="strong_wolfe")
def closure():
    o.zero_grad()
    loss = (A - A @ E @ D).square().sum()
    loss.backward()
    return loss
o.step(closure)
B = torch.linalg.qr(D.detach().T)[0]
print("autoencoder", closure().item(), s[2:].square().sum().item())
torch.testing.assert_close(B @ B.T, V @ V.T, atol=1e-3, rtol=0)

# Points on a circle: one direction keeps half.
t = torch.arange(12) * math.pi / 6
C = torch.stack([t.cos(), t.sin()], 1)
torch.testing.assert_close(torch.linalg.eigvalsh(C.T @ C), torch.tensor([6., 6.]))

# LoRA sizes.
assert 12288**2 == 150994944 and 2 * 12288 * 4 == 98304 and 12288**2 / 98304 == 1536

# Prediction prompt: the lock gauge is recorded in units half as large, so its numbers double.
Y = X * torch.tensor([1., 2.])
w, W = torch.linalg.eigh(Y.T @ Y)
d = W[:, 1].abs()
print("doubled lock", w, d)
assert [round(q, 2) for q in d.tolist()] == [0.40, 0.92]

# Variance fractions for singular values 6, 3, 2, 1.
sq = [36, 9, 4, 1]
assert sum(sq) == 50 and sq[0] / 50 == .72 and sum(sq[:2]) / 50 == .9

# Offset identity: the error of an affine fit splits at the mean.
pts = A[:, :3] + 5.0
P = torch.linalg.qr(torch.randn(3, 1))[0]
R = torch.eye(3) - P @ P.T
m, bar = torch.randn(3), pts.mean(0)
torch.testing.assert_close(((pts - m) @ R).square().sum(), ((pts - bar) @ R).square().sum() + len(pts) * ((bar - m) @ R).square().sum())

U0 = 40
P = lambda p: (135 + U0 * p[0], 118 - U0 * p[1])
pt = lambda p: f"{P(p)[0]:.0f} {P(p)[1]:.0f}"
L, S = X.tolist(), shadow.tolist()
fig = {f"p{i}": pt(L[i]) for i in range(4)}
fig |= {"s0": pt(S[0]), "s2": pt(S[2]), "points": "[" + ",".join(f"[{P(p)[0]:.0f},{P(p)[1]:.0f}]" for p in L) + "]",
        "sx0": f"{P(S[0])[0]:.0f}", "sy0": f"{P(S[0])[1]:.0f}", "sx2": f"{P(S[2])[0]:.0f}", "sy2": f"{P(S[2])[1]:.0f}"}
page = open("book/chapters/pca.mdx").read()
assert all(p in page for p in fig.values())
torch.set_default_dtype(torch.float)

# Forming X^T X squares the condition number.
M = torch.randn(20, 3, dtype=torch.double)
torch.testing.assert_close(torch.linalg.cond(M.T @ M), torch.linalg.cond(M) ** 2)
