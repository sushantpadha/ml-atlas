import torch

def cache(kv_heads, layers=32, width=128, tokens=8192, size=2):
    return 2 * layers * kv_heads * width * tokens * size

print([cache(g) / 2**30 for g in (32, 8, 1)])
assert cache(32) == 4 * 2**30 and cache(8) == 2**30 and cache(1) == 128 * 2**20
assert 2 * 4096 * 8 * 128 == 8_388_608 and 2 * 4096**2 == 33_554_432
assert [m * 2 // 4 for m in range(4)] == [0, 0, 1, 1]

groups = torch.tensor([0, 1])
assert groups.repeat_interleave(2).tolist() == [0, 0, 1, 1]
assert groups.repeat(2).tolist() == [0, 1, 0, 1]

torch.manual_seed(0)
q, k, v = torch.randn(1, 4, 5, 8), torch.randn(1, 2, 5, 8), torch.randn(1, 2, 5, 8)
attend = torch.nn.functional.scaled_dot_product_attention
grouped = attend(q, k.repeat_interleave(2, 1), v.repeat_interleave(2, 1))
for m in range(4):
    g = m * 2 // 4
    torch.testing.assert_close(grouped[:, m], attend(q[:, m], k[:, g], v[:, g]))
wrong = attend(q, k.repeat(1, 2, 1, 1), v.repeat(1, 2, 1, 1))
assert wrong.shape == grouped.shape
assert [torch.allclose(wrong[:, m], grouped[:, m]) for m in range(4)] == [True, False, False, True]

x, W = torch.randn(3, 8), torch.randn(2, 8, 4)
torch.testing.assert_close(x @ W.mean(0), (x @ W).mean(0))
assert torch.tensor([[1., 0.], [-1., 0.]]).mean(0).tolist() == [0, 0]

# The largest head count within 10 GiB at 80 layers and 32768 tokens.
assert 2 * 80 * 128 * 32768 * 2 / 2**30 == 1.25
assert max(g for g in range(1, 41) if 40 % g == 0 and 1.25 * g <= 10) == 8
