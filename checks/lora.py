import torch

torch.manual_seed(0)
D = torch.float64
m, n, r, c = 12, 9, 2, 8 / 2
W = torch.randn(m, n, dtype=D)
A = torch.randn(r, n, dtype=D).requires_grad_()
B = torch.zeros(m, r, dtype=D).requires_grad_()
x = torch.randn(5, n, dtype=D)
t = torch.randn(5, m, dtype=D)


def loss_fn(W_eff):
    return 0.5 * ((x @ W_eff.T - t) ** 2).sum()


def grads():
    W_eff = (W + c * B @ A).detach().requires_grad_()
    loss_fn(W_eff).backward()
    A.grad = B.grad = None
    loss_fn(W + c * B @ A).backward()
    return W_eff.grad


G = grads()
torch.testing.assert_close(B.grad, c * G @ A.T)
torch.testing.assert_close(A.grad, c * B.T @ G, atol=1e-12, rtol=0)
assert A.grad.abs().max() == 0 and B.grad.abs().max() > 0

# The same gradient from per-token vectors, without forming the m by n matrix.
u = x @ A.T
delta = u @ (c * B.T) + x @ W.T - t
torch.testing.assert_close(c * delta.T @ u, B.grad)

# First step in W_eff: the full gradient seen through A^T A.
eta = 1e-2
with torch.no_grad():
    B -= eta * B.grad
    torch.testing.assert_close(c * B @ A, -eta * c**2 * G @ A.T @ A)
    off = torch.linalg.svd(A)[2][r:]  # input directions orthogonal to the rows of A
    assert (c * B @ A @ off.T).abs().max() < 1e-12
grads()
assert A.grad.abs().max() > 0
change = (c * B @ A).detach()
assert torch.linalg.matrix_rank(change) <= r

# Merge.
merged = (W + c * B @ A).detach()
split = x @ W.T + c * (x @ A.T) @ B.T
torch.testing.assert_close(x @ merged.T, split.detach())

# Counts.
m, n, r = 512, 512, 8
dense, low = m * n, r * (m + n)
assert (dense, low, dense // low) == (262144, 8192, 32)
assert (4 * dense, dense + 4 * low) == (1048576, 294912)
assert round(4 * dense / (dense + 4 * low), 2) == 3.56
assert m * n * r == 2097152

print("lora ok")
