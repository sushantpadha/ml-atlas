import math
import torch

torch.set_default_dtype(torch.double)
X = torch.tensor([[1.1, 0.9], [0.9, 1.1]])
ridge = lambda y, lam, A=X: torch.linalg.solve(A.T @ A + lam * torch.eye(A.shape[1]), A.T @ y)
near = lambda a, b, tol=5e-3: torch.testing.assert_close(torch.as_tensor(a), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
one, two = torch.tensor([2., 2.]), torch.tensor([2.2, 1.8])
print("day one and two", ridge(one, 0), ridge(two, 0), "ridge", ridge(one, 0.04), ridge(two, 0.04))
near(ridge(one, 0), [1, 1]); near(ridge(two, 0), [2, 0]); near(ridge(two, 0.04), [1.49, 0.49])

# Strengths and shares.
U, S, Vt = torch.linalg.svd(X)
print("strengths", S)
near(S, [2, 0.2])
share = lambda s, lam: s * s / (s * s + lam)
assert round(share(2, 0.04), 3) == 0.990 and share(0.2, 0.04) == 0.5 and share(2, 4) == 0.5
assert round(share(0.2, 4), 2) == 0.01 and round(share(2, 0.04) + share(0.2, 0.04), 2) == 1.49
hat = X @ torch.linalg.solve(X.T @ X + 0.04 * torch.eye(2), X.T)
near(hat.trace(), share(2, 0.04) + share(0.2, 0.04), 1e-9)
w = sum(S[j] / (S[j] ** 2 + 0.04) * (U[:, j] @ two) * Vt[j] for j in range(2))
near(w, ridge(two, 0.04), 1e-12)

# The gradient vanishes at the ridge solution, and descent with decay reaches it.
r = ridge(two, 0.04)
near(2 * X.T @ (X @ r - two) + 2 * 0.04 * r, [0, 0], 1e-12)
v = torch.zeros(2)
for _ in range(4000):
    v = (1 - 2 * 0.1 * 0.04) * v - 0.1 * 2 * X.T @ (X @ v - two)
near(v, r, 1e-8)

# Copies share equally. A tiny penalty in a wide problem gives the smallest interpolating weights.
copy = torch.tensor([[1., 1.], [2., 2.], [3., 3.]])
c = ridge(torch.tensor([2., 4., 6.]), 0.1, copy)
near(c[0], c[1].item(), 1e-12)
torch.manual_seed(0)
W, t = torch.randn(4, 9), torch.randn(4)
near(ridge(t, 1e-9, W), torch.linalg.pinv(W) @ t, 1e-5)

# The most probable weights under a Gaussian belief.
sigma, tau = 0.3, 1.5
f = lambda q: ((X @ q - two) ** 2).sum() / (2 * sigma**2) + (q**2).sum() / (2 * tau**2)
q = ridge(two, sigma**2 / tau**2).requires_grad_()
f(q).backward()
near(q.grad, [0, 0], 1e-10)

# Prediction prompt: at penalty 4 the sum keeps half and the difference about one percent.
print("penalty 4", ridge(two, 4))
near(ridge(two, 4), [0.51, 0.49])

# Shrinking towards earlier weights w0.
w0 = torch.tensor([0.5, 1.5])
m = w0 + ridge(two - X @ w0, 0.04)
near(2 * X.T @ (X @ m - two) + 2 * 0.04 * (m - w0), [0, 0], 1e-12)

PX = lambda lam: 68 + 308 * (math.log10(lam) + 3) / 5
PY = lambda s: 166 - 142 * s
grid = [10 ** (-3 + 5 * i / 50) for i in range(51)]
path = lambda s: "M" + "L".join(f"{PX(l):.1f} {PY(share(s, l)):.1f}" for l in grid)
fig = {"strong": path(2), "weak": path(0.2), "xa": f"{PX(0.04):.1f}", "xb": f"{PX(4):.1f}"}
page = open("book/chapters/ridge.mdx").read()
assert all(p in page for p in fig.values())
torch.set_default_dtype(torch.float)
