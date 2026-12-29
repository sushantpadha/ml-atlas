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

import math

# The entropy identity and score derivatives use fixed values.
scores = s.double().requires_grad_()
values = V.double()
a = scores.softmax(0)
answer = a @ values
p = torch.tensor([.1, .3, .6], dtype=torch.double)
kl = p @ (p.log() - a.log())
torch.testing.assert_close(scores.logsumexp(0) - p @ scores + p @ p.log(), kl)
jac = torch.autograd.functional.jacobian(lambda x: x.softmax(0) @ values, scores)
torch.testing.assert_close(jac.T, a[:, None] * (values - answer))
(-answer[1]).backward()
assert round(scores.grad[1].item(), 2) == -.72 and round(scores.grad[2].item(), 3) == .006
assert scores.grad.sum().abs() < 1e-12
assert math.isclose(weights.sum().item(), 1.0, rel_tol=1e-6)
torch.testing.assert_close((s - 1).clamp(min=0), torch.tensor([1., 0., 0.]))
for n, rounded in ((10, 4.39), (1000, 9.10)):
    gap = math.log(9 * (n - 1))
    assert round(gap, 2) == rounded
    logits = torch.zeros(n, dtype=torch.double)
    logits[0] = gap
    assert math.isclose(logits.softmax(0)[0].item(), .9)
    logits[0] = 2
    assert math.isclose(logits.softmax(0)[0].item(), 1 / (1 + (n-1) * math.exp(-2)))
for j in range(3):
    D = (values - values[j]).norm(dim=1).max()
    assert (answer - values[j]).norm() <= D * (1 - a[j]) + 1e-12
copies = torch.cat([scores[0:1].repeat(10) - math.log(10), scores[1:]])
torch.testing.assert_close(copies.softmax(0)[:10].sum(), a[0])
torch.testing.assert_close(s.repeat(2).softmax(0) @ V.repeat(2, 1), y)

# Symmetry restricts cycles. Low key width restricts log odds.
def odds(A):
    return (A[:, :-1] / A[:, -1:]).log()


sym = (X.double() @ X.double().T).softmax(1)
torch.testing.assert_close(sym[0, 1] * sym[1, 2] * sym[2, 0], sym[0, 2] * sym[2, 1] * sym[1, 0])
target = (torch.ones(3, 3) + torch.eye(3)) / 4
assert torch.linalg.matrix_rank(odds(target)).item() == 2
Q, keys = (X @ WQ).double(), (X @ WK).double()
A = (Q @ keys.T / math.sqrt(3)).softmax(1)
torch.testing.assert_close(odds(A), Q @ (keys[:-1] - keys[-1]).T / math.sqrt(3))
assert torch.linalg.matrix_rank(odds(A)) <= 3
idx = torch.tensor([4, 2, 3, 1, 0])
torch.testing.assert_close(S[idx][:, idx].softmax(1) @ (X[idx] @ WV), Y[idx])
rect = S[:2]
same = torch.ones(5, 2)
torch.testing.assert_close(rect.softmax(1) @ same, torch.ones(2, 2))
assert not torch.allclose(rect.softmax(0) @ same, torch.ones(2, 2))

# Correct the unequal key norms and check the local least squares solution.
gaussian = (-0.5 * (q - K).square().sum(1)).softmax(0)
torch.testing.assert_close((K @ q - K.square().sum(1)/2).softmax(0), gaussian)
torch.testing.assert_close((a[:, None] * (answer - values)).sum(0), torch.zeros_like(answer))
key = torch.tensor([1., 3.])
assert key.argmax() == 1 and (1 - key).square().argmin() == 0
left, right, val = Q.exp(), keys.exp(), (X @ WV).double()
kernel = left @ right.T
torch.testing.assert_close(kernel @ val / kernel.sum(1, keepdim=True),
                           left @ (right.T @ val) / (left @ right.sum(0))[:, None])

# Different positive weights can return the same output (Brunner et al. 2020).
torch.manual_seed(0)
values = torch.randn(5, 2, dtype=torch.double)
weights = torch.randn(5, dtype=torch.double).softmax(0)
null = torch.linalg.svd(torch.cat([values, torch.ones(5, 1, dtype=torch.double)], 1).T).Vh[-1]
other = weights + 0.5 * (weights / null.abs()).min() * null
assert (other > 0).all() and not torch.allclose(weights, other)
torch.testing.assert_close(other @ values, weights @ values)
torch.testing.assert_close(other.sum(), weights.sum())

# Gaps of at least delta, scores scaled by kappa log N: R <= (N-1) N^(-kappa delta).
torch.manual_seed(0)
delta, kappa = 0.5, 3.0
for n in (10, 1000):
    logits = -delta - torch.rand(n, dtype=torch.double)
    logits[0] = 0
    scaled = kappa * math.log(n) * logits
    R = (scaled[1:] - scaled[0]).exp().sum().item()
    assert R <= (n - 1) * n ** (-kappa * delta)

# Scores in [-c, c] keep every weight within a constant factor of 1/N.
c = 2.0
for n in (10, 1000, 100_000):
    logits = c * (2 * torch.rand(n, dtype=torch.double) - 1)
    scaled = n * logits.softmax(0)
    assert math.exp(-2 * c) <= scaled.min() and scaled.max() <= math.exp(2 * c)

# One unmasked head on rows within eps of a common row: output differences go as eps^3.
base, noise = torch.randn(4, dtype=torch.double), 2 * torch.rand(6, 4, dtype=torch.double) - 1
WQ, WK, WV = (torch.randn(4, 3, dtype=torch.double) for _ in range(3))


def spread(eps):
    X = base + eps * noise
    Y = ((X @ WQ) @ (X @ WK).T / math.sqrt(3)).softmax(1) @ (X @ WV)
    return (Y - Y[0]).norm().item()


assert math.isclose(spread(1e-2) / spread(1e-3), 1000, rel_tol=0.05)
