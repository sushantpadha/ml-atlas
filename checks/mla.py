import torch

heads, width, groups, latent, position = 128, 128, 8, 512, 64
rows = {"multi-head": 2 * heads * width, "grouped": 2 * groups * width,
        "latent": latent + position, "multi-query": 2 * width}
print(rows, rows["multi-head"] / rows["latent"])
assert list(rows.values()) == [32768, 2048, 576, 256]
assert round(rows["multi-head"] / rows["latent"]) == 57
assert rows["latent"] == 4.5 * width and heads * width == 16_384
size = lambda per: per * 60 * 131072 * 2 / 2**30
print(size(576), size(32768))
assert round(size(576), 1) == 8.4 and size(32768) == 480

# Tiny version: d = 12, latent 3, two heads of width 4.
torch.manual_seed(0)
H = torch.randn(6, 12, dtype=torch.double)
down, up_k = torch.randn(3, 12, dtype=torch.double), torch.randn(2, 4, 3, dtype=torch.double)
q = torch.randn(2, 4, dtype=torch.double)
c = H @ down.T
keys = torch.einsum("hwr,nr->hnw", up_k, c)
slow = torch.einsum("hw,hnw->hn", q, keys)
fast = torch.einsum("hwr,hw->hr", up_k, q) @ c.T
torch.testing.assert_close(slow, fast)
assert torch.linalg.matrix_rank(keys.permute(1, 0, 2).reshape(6, 8)) == 3

# A rotation per position blocks one shared regrouping.
def turn(x, n):
    a = n * torch.tensor([1.0, 0.01], dtype=torch.double)
    e, o = x[..., 0::2], x[..., 1::2]
    return torch.stack((e * a.cos() - o * a.sin(), o * a.cos() + e * a.sin()), -1).flatten(-2)
rotated = torch.stack([torch.einsum("hw,hw->h", turn(q, 5), turn(keys[:, n], n)) for n in range(6)], 1)
absorbed = torch.einsum("hwr,hw->hr", up_k, turn(q, 5)) @ c.T
assert not torch.allclose(rotated, absorbed)
per_token = torch.stack([(torch.einsum("hwr,hw->hr", up_k, turn(turn(q, 5), -n)) @ c[n]) for n in range(6)], 1)
torch.testing.assert_close(rotated, per_token)

up_v = torch.randn_like(up_k)
weights = (slow / q.size(-1)**0.5).softmax(-1)
values = torch.einsum("hwr,nr->hnw", up_v, c)
torch.testing.assert_close(torch.einsum("hn,hnw->hw", weights, values),
                           torch.einsum("hwr,hr->hw", up_v, weights @ c))

# Multiply-accumulates per cached token, ordinary heads against the regrouped latent.
plain, regrouped = 2 * heads * width, 2 * heads * latent + heads * position
print("arithmetic", regrouped / plain, "per number read", regrouped / rows["latent"])
assert (plain, regrouped) == (32_768, 139_264) and regrouped / plain == 4.25
assert round(regrouped / rows["latent"]) == 242
