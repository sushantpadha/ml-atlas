import torch

flags = torch.tensor([[0., 0.], [1., 0.], [0., 1.], [1., 1.]])
W1 = torch.tensor([[1., 1.], [1., 1.]])
b1 = torch.tensor([0., -1.])
W2 = torch.tensor([[1.], [-2.]])
print(((flags @ W1 + b1).relu() @ W2).squeeze())
print((flags @ W1 @ W2).squeeze())

want = torch.tensor([[0.], [1.], [1.], [0.]])
hidden = (flags @ W1 + b1).relu()
assert hidden.tolist() == [[0, 0], [1, 0], [1, 0], [2, 1]]
assert torch.equal(hidden @ W2, want)
assert (W1 @ W2).squeeze().tolist() == [-1, -1]
line = torch.linalg.lstsq(torch.cat([flags, torch.ones(4, 1)], 1), want).solution
torch.testing.assert_close(torch.cat([flags, torch.ones(4, 1)], 1) @ line, torch.full((4, 1), 0.5))

# Sum over key and value pairs, and independence between tokens.
torch.manual_seed(0)
A, B, x = torch.randn(4, 16), torch.randn(16, 4), torch.randn(5, 4)
ffn = lambda t: torch.nn.functional.gelu(t @ A) @ B
one = sum(torch.nn.functional.gelu(x[0] @ A[:, u]) * B[u] for u in range(16))
torch.testing.assert_close(ffn(x)[0], one)
y = x.clone(); y[2] += 1
changed = (ffn(x) - ffn(y)).abs().amax(-1) > 0
assert changed.tolist() == [False, False, True, False, False]
perm = torch.tensor([3, 0, 4, 1, 2])
torch.testing.assert_close(ffn(x[perm]), ffn(x)[perm])
conv = torch.nn.functional.conv1d(x.T[None], A.T[:, :, None])[0].T
torch.testing.assert_close(conv, x @ A)

g = torch.nn.functional.gelu(torch.tensor([1., -1.]))
assert [round(v, 3) for v in g.tolist()] == [0.841, -0.159]

d = 512
mlp, attention = 2 * d * 4 * d, 4 * d * d
assert mlp == 8 * d * d == 2_097_152 and mlp / (mlp + attention) == 2 / 3
n = 2 * d
assert 8 * d * d == 4 * d * d + 2 * n * d and n == 1024
assert 1 - (4 + 4) / (4 + 8) == 1 / 3 or abs(1 - 8 / 12 - 1 / 3) < 1e-12

# With half the pairs skipped, attention matches the MLP near N = 4d.
assert 4 * d * d + (4 * d) * d == 8 * d * d
z = torch.linspace(-3, 3, 7)
torch.testing.assert_close(z.relu() + (-z).relu(), z.abs())
