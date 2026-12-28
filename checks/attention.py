import torch

q = torch.tensor([1., 0.])
K = torch.tensor([[2., 0.], [1., 1.], [0., 1.]])
V = torch.tensor([[4., 0.], [0., 4.], [1., 1.]])
weights = (K @ q).softmax(0)
print(weights, weights @ V)

K = K / K.norm(dim=1, keepdim=True)
gauss = (-0.5 * (q - K).square().sum(1)).softmax(0)
print(torch.allclose(gauss, (K @ q).softmax(0)))

K = torch.tensor([[2., 0.], [1., 1.], [0., 1.]])
s = K @ q
assert s.tolist() == [2, 1, 0]
assert [round(x, 3) for x in s.exp().tolist()] == [7.389, 2.718, 1.0]
assert round(s.exp().sum().item(), 3) == 11.107
assert [round(100 * x, 2) for x in weights.tolist()] == [66.52, 24.47, 9.0]
assert [round(140 * x, 1) for x in weights.tolist()] == [93.1, 34.3, 12.6]
y = weights @ V
assert [round(x, 2) for x in y.tolist()] == [2.75, 1.07]
assert torch.allclose(gauss, ((K / K.norm(dim=1, keepdim=True)) @ q).softmax(0))
# Unequal key lengths break the exact match.
assert not torch.allclose((-0.5 * (q - K).square().sum(1)).softmax(0), weights)

# Order, shifts, equal values, missing match.
perm = torch.tensor([2, 0, 1])
torch.testing.assert_close((K[perm] @ q).softmax(0) @ V[perm], y)
torch.testing.assert_close((s + 10).softmax(0), weights)
torch.testing.assert_close(weights @ torch.ones(3, 2), torch.ones(2))
torch.testing.assert_close(torch.zeros(3).softmax(0) @ V, V.mean(0))

# Separate projections make the two directions differ.
torch.manual_seed(0)
X, WQ, WK, WV = torch.randn(5, 4), torch.randn(4, 3), torch.randn(4, 3), torch.randn(4, 3)
S = (X @ WQ) @ (X @ WK).T
assert not torch.allclose(S, S.T) and torch.allclose(X @ X.T, (X @ X.T).T)
Y = S.softmax(-1) @ (X @ WV)
torch.testing.assert_close(S.softmax(-1).sum(-1), torch.ones(5))
row = sum(S[1].softmax(0)[j] * (X[j] @ WV) for j in range(5))
torch.testing.assert_close(Y[1], row)
assert 1024**2 == 1_048_576

# Prediction prompt: a fourth token shares the first key and carries a zero value.
K4, V4 = torch.cat([K, K[:1]]), torch.cat([V, torch.zeros(1, 2)])
assert [round(x, 2) for x in ((K4 @ q).softmax(0) @ V4).tolist()] == [1.65, 0.64]
