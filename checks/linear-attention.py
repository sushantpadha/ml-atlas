import torch

q = torch.tensor([1., 2.])
K = torch.tensor([[1., 0.], [1., 1.], [0., 2.], [1., 1.]])
v = torch.tensor([3., 0., 6., 2.])
S, Z, rows = torch.zeros(2), torch.zeros(2), []
for k, x in zip(K, v):
    S, Z = S + k * x, Z + k
    rows.append((S.tolist(), Z.tolist(), ((q @ S) / (q @ Z)).item()))
    print(rows[-1])
assert rows == [([3, 0], [1, 0], 3), ([3, 0], [2, 1], 0.75), ([3, 12], [2, 3], 3.375), ([5, 14], [3, 4], 3)]
w = K[:3] @ q
assert w.tolist() == [1, 3, 4] and (w @ v[:3] / w.sum()).item() == 3.375

phi = lambda t: torch.nn.functional.elu(t) + 1
torch.manual_seed(0)
Q, K, V = (torch.randn(10, 4, dtype=torch.double) for _ in range(3))
A = phi(Q) @ phi(K).T
slow = A / A.sum(-1, keepdim=True) @ V
fast = (phi(Q) @ (phi(K).T @ V)) / (phi(Q) @ phi(K).sum(0))[:, None]
torch.testing.assert_close(slow, fast)
causal = A.tril() / A.tril().sum(-1, keepdim=True) @ V
S, Z = torch.zeros(4, 4, dtype=torch.double), torch.zeros(4, dtype=torch.double)
for i in range(10):
    S, Z = S + phi(K[i])[:, None] * V[i], Z + phi(K[i])
    torch.testing.assert_close(phi(Q[i]) @ S / (phi(Q[i]) @ Z), causal[i])
assert torch.linalg.matrix_rank(A / A.sum(-1, keepdim=True)) <= 4
assert torch.linalg.matrix_rank((Q @ K.T).softmax(-1)) > 4
x = torch.tensor([2., -1.])
torch.testing.assert_close(phi(x), torch.stack([x[0] + 1, x[1].exp()]))

q, keys = torch.tensor([3., 0.]), torch.tensor([[3., 0.], [0., 3.]])
sharp = (keys @ q).softmax(0)[0].item()
soft = phi(keys) @ phi(q)
print("matching key", sharp, (soft[0] / soft.sum()).item())
assert round(100 * sharp, 2) == 99.99 and soft.tolist() == [17, 8] and round(100 * 17 / 25) == 68

n, c, m = 4096, 64, 64
assert n * n * (c + m) / (2 * n * c * m) == 64 == n / c
assert 64 * 64 + 64 == 4160 and 128 * 32 < 4160 < 128 * 33

ones = torch.ones(10, 1, dtype=torch.double)
masked = (ones @ ones.T).tril()
assert torch.linalg.matrix_rank(masked / masked.sum(1, keepdim=True)) == 10
assert round(100 * ((keys @ q) / 2**0.5).softmax(0)[0].item(), 2) == 99.83

# With one feature every query reads the same average of its prefix.
Q1, K1 = phi(Q[:, :1]), phi(K[:, :1])
W = Q1 @ K1.T
torch.testing.assert_close(W / W.sum(1, keepdim=True), (K1.T / K1.sum()).expand(10, 10))
