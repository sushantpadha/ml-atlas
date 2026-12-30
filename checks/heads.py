import torch

x = torch.arange(16).reshape(4, 4)   # 4 tokens, 4 features
right = x.reshape(4, 2, 2).transpose(0, 1)
wrong = x.reshape(2, 4, 2)
print(right[0])
print(wrong[0])
assert right.shape == wrong.shape

assert torch.equal(right[0], x[:, :2]) and torch.equal(right[1], x[:, 2:])
assert torch.equal(wrong[0].flatten(), x[:2].flatten())

A, B, goal = torch.tensor([3., 1.]), torch.tensor([5., 7.]), torch.tensor([3., 7.])
t = ((goal - B) @ (A - B) / (A - B).square().sum()).clamp(0, 1)
best = B + t * (A - B)
assert [round(v, 1) for v in best.tolist()] == [4.8, 6.4]
miss = lambda p: round((p - goal).norm().item(), 2)
print("one head misses by", miss(best))
assert miss(best) == 1.9
for gap, point, distance in [(2, [3.24, 6.28], 0.75), (4, [3.04, 6.89], 0.11)]:
    w = torch.tensor([float(gap), 0.]).softmax(0)
    two = torch.stack([w[0] * A[0] + w[1] * B[0], w[1] * A[1] + w[0] * B[1]])
    print("two heads", gap, two.tolist(), miss(two))
    assert [round(v, 2) for v in two.tolist()] == point and miss(two) == distance
    if gap == 2:
        assert round(100 * w[0].item()) == 88
        # Marker position in the figure: 70 px per unit across, 22.5 px up.
        assert abs(120 + 70 * (two[0].item() - 3) - 136.7) < 0.1
        assert abs(200 - 22.5 * two[1].item() - 58.6) < 0.1

d = 512
for h in (1, 8, 16):
    assert 3 * h * d * (d // h) == 3 * d * d
    assert h * (d // h) == d
assert 4 * d * d == 1_048_576 and d // 8 == 64

# Joining heads then multiplying equals a sum over strips, in any head order.
torch.manual_seed(0)
H, W = torch.randn(3, 5, 2), torch.randn(6, 6)
joined = H.transpose(0, 1).reshape(5, 6) @ W
strips = W.reshape(3, 2, 6)
torch.testing.assert_close(joined, sum(H[m] @ strips[m] for m in range(3)))
order = [2, 0, 1]
torch.testing.assert_close(joined, H[order].transpose(0, 1).reshape(5, 6) @ strips[order].reshape(6, 6))
assert torch.linalg.matrix_rank(H[0] @ strips[0]) <= 2

# Mean of feature one and maximum of feature two with two heads.
tokens = torch.tensor([[1., 0.2], [5., 0.9], [3., 0.5]])
mean = torch.zeros(3).softmax(0) @ tokens[:, 0]
top = (200 * tokens[:, 1]).softmax(0) @ tokens[:, 1]
assert abs(mean - 3) < 1e-6 and abs(top - 0.9) < 1e-6
