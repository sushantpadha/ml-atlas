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
page = open("src/chapters/generalisation.mdx").read()
assert all(p in page for p in fig.values())
