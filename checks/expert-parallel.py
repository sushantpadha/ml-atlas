import torch

C, W = 989.5e12, 450e9
assert round(64 / 4 * C / W, -3) == 35000
assert round(C / W * 7 / 8, -2) == 1900
n, k, d, F, Z = 4096, 4, 2048, 4096, 8
compute, send = 4 * n * k * d * F / C, 4 * n * k * d / W * (Z - 1) / Z
assert (compute > send) == (F > C / W * (Z - 1) / Z)
assert round(1 - 1 / 1.5, 2) == .33

# token threshold of the expert weights under data parallelism: (E / (Z k)) C / W
E_, k_, d_, F_ = 64, 4, 2048, 4096
for Z_ in (1, 8, 16):
    n_ = E_ / (Z_ * k_) * C / W
    backward = 8 * n_ * k_ * d_ * F_ / C                 # per GPU
    reduce_ = 2 * (E_ / Z_) * (2 * d_ * F_ * 2) / W      # two bytes per weight, sent twice
    assert abs(backward / reduce_ - 1) < 1e-12
assert round(16 * C / W, -3) == 35000 and round(16 / 8 * C / W, -2) == 4400

# distinct remote GPUs that a token must visit, E = 64, Z = 8, k = 4
from math import comb
distinct = 7 * (1 - comb(56, 4) / comb(64, 4))
assert round(distinct, 2) == 2.95 and 4 * 7 / 8 == 3.5

# gated experts have three matrices, so arithmetic per token is 6 d F
assert round(4 / 6 * C / W * 7 / 8, -2) == 1300
# across servers: eight GPUs share 400 GB/s of network egress
alpha = C / (400e9 / 8)
assert round(alpha, -2) == 19800
assert round(alpha * (16 - 8) / 16, -2) == 9900 and round(alpha * (64 - 8) / 64, -2) == 17300

# route tokens between GPUs, run local experts, send answers back
torch.manual_seed(0)
Z, E, d, n, k = 4, 8, 6, 10, 2
experts = [torch.nn.Sequential(torch.nn.Linear(d, 12), torch.nn.GELU(), torch.nn.Linear(12, d)).double() for _ in range(E)]
gate = torch.nn.Linear(d, E).double()
x = [torch.randn(n, d).double() for _ in range(Z)]
home = lambda e: e // (E // Z)

def direct(tokens):
    top, idx = gate(tokens).topk(k, dim=1)
    w, y = top.softmax(1), torch.zeros_like(tokens)
    for i in range(len(tokens)):
        for j in range(k):
            y[i] += w[i, j] * experts[idx[i, j]](tokens[i])
    return y

routes = [gate(t).topk(k, dim=1) for t in x]
mail = [[[] for _ in range(Z)] for _ in range(Z)]      # mail[from][to]
for g, (top, idx) in enumerate(routes):
    for i in range(n):
        for j in range(k):
            e = idx[i, j].item()
            mail[g][home(e)].append((i, j, e, x[g][i]))
arrived = [[mail[g][z] for g in range(Z)] for z in range(Z)]
answers = [[[(i, j, experts[e](row)) for i, j, e, row in pile] for pile in piles] for piles in arrived]
for g, (top, idx) in enumerate(routes):
    w, y = top.softmax(1), torch.zeros(n, d).double()
    for z in range(Z):
        for i, j, out in answers[z][g]:
            y[i] += w[i, j] * out
    torch.testing.assert_close(y, direct(x[g]))
load = [sum(map(len, piles)) for piles in arrived]
assert sum(load) == Z * n * k
print("rows per GPU", load, "slowest over average", max(load) / (n * k))

# with random routing a share (Z - 1) / Z leaves home
dest = torch.randint(8, (200000,)); start = torch.randint(8, (200000,))
assert abs((dest != start).double().mean() - 7 / 8) < .005
print("ok")
