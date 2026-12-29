import torch

prompt, new = 1000, 500
without = sum(prompt + i for i in range(new))
with_cache = prompt + new - 1
print("token passes", without, with_cache, without / with_cache)
assert (without, with_cache) == (624750, 1499) and round(without / with_cache) == 417

per_token = 2 * 32 * 8 * 128 * 2
print("bytes per token", per_token, "for 8192 tokens, GiB", per_token * 8192 / 2**30)
assert per_token == 128 * 1024 and per_token * 8192 == 2**30

# Score entries of one head: every pass recomputed, against each entry once.
recomputed = sum(t * (t + 1) // 2 for t in range(prompt, prompt + new))
once = with_cache * (with_cache + 1) // 2
print("score entries", recomputed, once, recomputed / once)
assert round(recomputed / 1e8, 2) == 3.96 and round(once / 1e6, 2) == 1.12

# Bandwidth bound. Weights from Table 1 of Mistral 7B: embeddings, output layer and 32 layers.
params = 2 * 32000 * 4096 + 32 * (2 * 4096**2 + 2 * 4096 * 1024 + 3 * 4096 * 14336 + 2 * 4096) + 4096
assert round(params / 1e9, 2) == 7.24
W, C, band, memory = 7.24e9 * 2, per_token * 8192, 3.35e12, 80e9
rate = lambda b, W=W, C=C: b * band / (W + b * C)
largest = int((memory - W) // C)
print("one sequence", rate(1), "largest batch", largest, rate(largest), "limit", band / C)
assert int(rate(1)) == 215 and largest == 61 and round(rate(61)) == 2555 and round(band / C, -1) == 3120
# Application question.
c = 2 * 40 * 8 * 128 * 2
C2 = c * 32000
b = int((80e9 - 30e9) // C2)
print("bytes per token", c, "batch", b, "total rate", rate(b, 30e9, C2))
assert c == 163840 and b == 9 and round(rate(b, 30e9, C2)) == 391 and round(rate(b, 30e9, C2) / b) == 43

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
