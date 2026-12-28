import torch

C, W = 989.5e12, 450e9
assert round(64 / 4 * C / W, -3) == 35000
assert round(C / W * 7 / 8, -2) == 1900
n, k, d, F, Z = 4096, 4, 2048, 4096, 8
compute, send = 4 * n * k * d * F / C, 4 * n * k * d / W * (Z - 1) / Z
assert (compute > send) == (F > C / W * (Z - 1) / Z)
assert round(1 - 1 / 1.5, 2) == .33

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
