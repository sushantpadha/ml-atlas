import torch

def masks(n, l):
    i, j = torch.meshgrid(torch.arange(n), torch.arange(n), indexing="ij")
    gap = i - j
    return (gap >= 0) & (gap < l), (gap >= 0) & (gap % l == 0)

local, long = masks(16, 4)
reads = lambda m, i: m[i].nonzero().flatten().tolist()
print(reads(local, 13), reads(long, 13), reads(local, 5))
assert reads(local, 13) == [10, 11, 12, 13] and reads(long, 13) == [1, 5, 9, 13]
assert 2 not in reads(local | long, 13) and 2 in reads(local, 5) and 5 in reads(long, 13)
causal = torch.ones(16, 16).tril() > 0
for n, l in [(16, 4), (16, 3), (50, 7), (64, 8)]:
    a, b = masks(n, l)
    assert torch.equal((b.float() @ a.float()) > 0, torch.ones(n, n).tril() > 0)
# One kind of link alone leaves gaps.
walk = torch.eye(16)
for _ in range(10):
    walk = ((long.float() @ walk) > 0).float()
assert walk[13].nonzero().flatten().tolist() == [1, 5, 9, 13]
assert ((local.float() @ local.float()) > 0)[13, 2] == False

page = open("book/chapters/sparse-attention.mdx").read()
assert page.count('width="12" height="12"') == (local | long).sum().item()
assert page.split('opacity="0.35">')[1].split("</g>")[0].count("<rect") == local.sum().item()

a, b = masks(1024, 32)
print("last row", (a | b)[-1].sum().item(), "total share", ((a | b).sum() / (1024 * 1025 / 2)).item())
assert (a | b)[-1].sum() == 63
a, b = masks(4096, 64)
assert (a | b)[-1].sum() == 127
cost = {l: l + 1024 / l for l in range(1, 1025)}
assert min(cost, key=cost.get) == 32 and cost[32] == 64 and 2 * 4096**0.5 == 128
assert 1 + 32 * 31 < 1000 < 1 + 33 * 31

# Three layers at spacings 1, b and b squared reach every earlier position.
b = 6
idx = torch.arange(b**3)
gap = idx[:, None] - idx[None]
walk3 = torch.eye(b**3)
for step in (1, b, b * b):
    walk3 = ((gap >= 0) & (gap % step == 0) & (gap < b * step)).float() @ walk3
assert ((walk3 > 0) == (gap >= 0)).all()
assert 3 * round(4096 ** (1 / 3)) == 48 and 64 + 4096 // 64 == 128
