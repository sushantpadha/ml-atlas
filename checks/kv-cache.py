import torch

prompt, new = 1000, 500
without = sum(prompt + i for i in range(new))
with_cache = prompt + new - 1
print("token passes", without, with_cache, without / with_cache)
assert (without, with_cache) == (624750, 1499) and round(without / with_cache) == 417

per_token = 2 * 32 * 8 * 128 * 2
print("bytes per token", per_token, "for 8192 tokens, GiB", per_token * 8192 / 2**30)
assert per_token == 128 * 1024 and per_token * 8192 == 2**30

# A tiny causal attention layer, whole sequence at once and one token at a time.
torch.manual_seed(0)
d, h, w = 16, 2, 8
Wq, Wk, Wv = (torch.randn(d, h * w, dtype=torch.double) for _ in range(3))
split = lambda m: m.view(-1, h, w).transpose(0, 1)
def attend(q, k, v, mask=None):
    s = q @ k.transpose(1, 2) / w**0.5
    if mask is not None: s = s.masked_fill(mask, -torch.inf)
    return s.softmax(-1) @ v
x = torch.randn(6, d, dtype=torch.double)
causal = ~torch.ones(6, 6, dtype=torch.bool).tril()
full = attend(split(x @ Wq), split(x @ Wk), split(x @ Wv), causal)
K = V = torch.empty(h, 0, w, dtype=torch.double)
for t in range(6):
    row = x[t:t + 1]
    K, V = torch.cat([K, split(row @ Wk)], 1), torch.cat([V, split(row @ Wv)], 1)
    torch.testing.assert_close(attend(split(row @ Wq), K, V)[:, 0], full[:, t])

# With two layers, changing token 2 changes the cached rows from 2 on and none before.
def second_layer_keys(x):
    y = x + attend(split(x @ Wq), split(x @ Wk), split(x @ Wv), causal).transpose(0, 1).reshape(6, h * w)
    return y @ Wk
x2 = x.clone(); x2[2] += 1
moved = (second_layer_keys(x) - second_layer_keys(x2)).abs().sum(1) > 1e-9
print("rows that change", moved.tolist())
assert moved.tolist() == [False, False, True, True, True, True]
# Without the mask every row would change, and nothing could be kept.
free = lambda x: (x + attend(split(x @ Wq), split(x @ Wk), split(x @ Wv)).transpose(0, 1).reshape(6, h * w)) @ Wk
assert ((free(x) - free(x2)).abs().sum(1) > 1e-9).all()
