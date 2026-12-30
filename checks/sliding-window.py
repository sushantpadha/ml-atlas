import torch

def window(n, w):
    full = torch.ones(n, n, dtype=torch.bool)
    return full.tril() & full.triu(1 - w)

M = window(8, 3)
print(M.int(), M.sum().item())
assert M.sum() == 21 == 8 * 3 - 3 * 2 // 2 and torch.ones(8, 8).tril().sum() == 36
assert M[7].nonzero().flatten().tolist() == [5, 6, 7]
page = open("book/chapters/sliding-window.mdx").read()
assert page.count('height="22" opacity="0.5"') == 21 and page.count('height="22" fill="none"') == 15

reach = torch.eye(8, dtype=torch.long)
earliest = []
for layer in range(1, 4):
    reach = (M.long() @ reach > 0).long()
    earliest.append(reach[7].nonzero().min().item())
    assert reach[7].sum() == 1 + layer * 2
print("earliest token seen by 7", earliest)
assert earliest == [5, 3, 1]
assert 1 + 32 * 4095 == 131_041 and 32 * 4096 == 131_072

# The rolling cache gives the same output as the masked square.
torch.manual_seed(0)
q, k, v = (torch.randn(8, 4) for _ in range(3))
want = torch.nn.functional.scaled_dot_product_attention(q[None], k[None], v[None], attn_mask=M)[0]
keys, values = torch.zeros(3, 4), torch.zeros(3, 4)
for i in range(8):
    keys[i % 3], values[i % 3] = k[i], v[i]
    n = min(i + 1, 3)
    out = (keys[:n] @ q[i] / 2).softmax(0) @ values[:n]
    torch.testing.assert_close(out, want[i])
assert [i % 3 for i in (5, 6, 7)] == [2, 0, 1]

n, w = 32768, 4096
some, full = n * w - w * (w - 1) // 2, n * (n + 1) // 2
print(some, full, full / some)
assert round(some / 1e6) == 126 and round(full / 1e6) == 537 and 4 < full / some < 4.5

# Layers needed for the last of 100000 tokens to depend on the first.
assert 1 + 98 * 1023 >= 100000 > 1 + 97 * 1023
