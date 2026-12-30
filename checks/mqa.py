import torch

K = torch.eye(2)
Q = 2**0.5 * torch.tensor([[2., 0.], [0., 2.]])
w = (Q @ K.T / 2**0.5).softmax(-1)
print(w)
assert [round(100 * v) for v in w.flatten().tolist()] == [88, 12, 12, 88]

def cache(kv_heads, layers=32, width=128, tokens=8192, size=2):
    return 2 * layers * kv_heads * width * tokens * size

print(cache(32) / 2**30, "GiB", cache(1) / 2**20, "MiB")
assert cache(32) == 4 * 2**30 and cache(1) == 128 * 2**20
assert cache(32) // (8192 * 2) == 262_144 and cache(1) // (8192 * 2) == 8192

# Order-of-growth ratios from the text.
b, n, d, h = 16, 500, 1024, 8
full = (b * n**2 * d + n * d**2) / (b * n * d**2)
shared = (b * n * d + b * n**2 * (d // h) + n * d**2) / (b * n * d**2)
assert abs(full - (n / d + 1 / b)) < 1e-12 and abs(shared - (1 / d + n / (d * h) + 1 / b)) < 1e-12
assert sum(2 * t * d for t in range(1, n + 1)) == n * (n + 1) * d

# Broadcasting one key table equals copying it to each head.
torch.manual_seed(0)
q, k, v = torch.randn(2, 4, 1, 8), torch.randn(2, 1, 5, 8), torch.randn(2, 1, 5, 8)
attend = torch.nn.functional.scaled_dot_product_attention
shared_out = (q @ k.transpose(-1, -2) / 8**0.5).softmax(-1) @ v
torch.testing.assert_close(shared_out, attend(q, k.expand(2, 4, 5, 8), v.expand(2, 4, 5, 8)))
assert (q @ k.transpose(-1, -2)).shape == (2, 4, 1, 5)
assert cache(1, width=64) == cache(1) // 2
