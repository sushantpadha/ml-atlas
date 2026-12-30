import torch

torch.manual_seed(0)
answers = torch.randint(2, (100,))
guesses = torch.randint(2, (100, 100))
scores = (guesses == answers).float().mean(1)
winner = scores.argmax()
fresh_answers = torch.randint(2, (100000,))
fresh_guesses = torch.randint(2, (100000,))
print("best of 100 on the validation set", scores[winner].item())
print("the winner on fresh questions", (fresh_guesses == fresh_answers).float().mean().item())
assert scores[winner] > 0.58 and abs((fresh_guesses == fresh_answers).float().mean().item() - 0.5) < 0.01

import math
se = lambda a, n: math.sqrt(a * (1 - a) / n)
assert math.isclose(se(0.9, 100), 0.03) and math.isclose(se(0.9, 10000), 0.003) and math.isclose(se(0.9, 400), 0.015)
hits = (torch.rand(20000, 100) < 0.9).float().mean(1)
assert abs(hits.std().item() - 0.03) < 1e-3 and ((hits - 0.9).abs() <= 0.0601).float().mean() > 0.94

# Training and new error of least squares at the same inputs.
B, d = 20, 10
X = torch.randn(B, d, dtype=torch.double)
H = X @ torch.linalg.pinv(X)
assert abs(H.trace().item() - d) < 1e-9
e, f = torch.randn(200000, B, dtype=torch.double), torch.randn(200000, B, dtype=torch.double)
train, new = (e - e @ H).square().mean().item(), (f - e @ H).square().mean().item()
print("train and new error in units of the noise", round(train, 3), round(new, 3))
assert abs(train - 0.5) < 5e-3 and abs(new - 1.5) < 1e-2

# Expected best score of M guessing models on n questions, from the binomial distribution.
def best(n, M):
    log = [math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) - n * math.log(2) for k in range(n + 1)]
    total = below = cdf = 0.0
    for k in range(n + 1):
        cdf = min(1.0, cdf + math.exp(log[k]))
        total += k * (cdf**M - below)
        below = cdf**M
    return total / n
print({(n, M): round(best(n, M), 4) for n in (100, 1000, 10000) for M in (1, 100, 1000)})
assert round(best(100, 100), 3) == 0.625 and round(best(100, 1000), 2) == 0.66 and round(best(10000, 1000), 3) == 0.516
many = (torch.rand(2000, 100, 100) < 0.5).float().mean(2).max(1).values.mean().item()
assert abs(many - best(100, 100)) < 3e-3

# Prediction prompt: ten models instead of a hundred.
print("best of ten", best(100, 10))
assert round(best(100, 10), 2) == 0.58

marks = [round(10 ** (i / 6)) for i in range(19)]
PX = lambda M: 52 + 103 * math.log10(M)
PY = lambda s: 160 - 700 * (s - 0.5)
path = lambda n: "M" + "L".join(f"{PX(M):.1f} {PY(best(n, M)):.1f}" for M in marks)
fig = {"small": path(100), "middle": path(1000), "large": path(10000)}
page = open("book/chapters/generalisation.mdx").read()
assert all(p in page for p in fig.values())

# Deviation bounds: one model, k fixed models, adaptive submissions, VC classes.
eps = lambda k, n=10000, delta=0.05: math.sqrt(math.log(2 * k / delta) / (2 * n))
table = {k: round(eps(k), 4) for k in (1, 10, 100, 1000, 10**6)}
print("fixed list", table)
assert table == {1: 0.0136, 10: 0.0173, 100: 0.0204, 1000: 0.023, 10**6: 0.0296}
assert math.ceil(math.log(2 / 0.05) / (2 * 0.01**2)) == 18445
assert round(1.96 * math.sqrt(0.9 * 0.1 / 10000), 3) == 0.006
assert round(math.sqrt(math.log(2 / 0.05) / (2 * 10000) + 32 * 1000 * math.log(2) / (2 * 10000)), 2) == 1.05

def adaptive(k, r, n=10000, delta=0.05):
    size = sum(r**t for t in range(k))  # models that could ever be submitted
    return math.sqrt((math.log(2 * size) - math.log(delta)) / (2 * n))

tree = {k: (round(adaptive(k, 2), 3), round(adaptive(k, 10001), 3)) for k in (10, 100, 1000)}
print("adaptive", tree)
assert tree == {10: (0.023, 0.066), 100: (0.06, 0.214), 1000: (0.187, 0.678)}

vc = lambda n, D=10: 2 * math.sqrt(2 * D * math.log(math.e * n / D) / n) + math.sqrt(math.log(1 / 0.05) / (2 * n))
print("VC bound", vc(10**4), vc(10**6))
old = math.sqrt(8 / 10**4 * math.log(4 * sum(math.comb(20000, i) for i in range(11)) / 0.05))
print("1971 bound", old)
assert round(math.sqrt(math.log(2 * 20 / 0.05) / (2 * 500)), 3) == 0.082

# The attack of Blum and Hardt: keep the random vectors that beat chance, take their majority.
import numpy as np
rng = np.random.default_rng(0)
def attack(k, repeats, n=10000):
    out = []
    for _ in range(repeats):
        y = rng.integers(0, 2, n) * 2 - 1
        vote = np.zeros(n)
        for _ in range(k):
            u = rng.integers(0, 2, n) * 2 - 1
            vote += u if (u == y).mean() > 0.5 else -u
        out.append(((np.where(vote >= 0, 1, -1)) == y).mean())
    return float(np.mean(out))
got = {k: attack(k, r) for k, r in ((100, 20), (1000, 20), (10000, 3))}
print("majority attack", got)
assert abs(got[100] - 0.533) < 0.004 and abs(got[1000] - 0.601) < 0.004 and abs(got[10000] - 0.788) < 0.006
