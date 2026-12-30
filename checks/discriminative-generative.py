import math
import torch

late_fog, late_clear, time_fog, time_clear = 16, 4, 8, 72
assert late_fog + late_clear == 20 and time_fog + time_clear == 80
direct = late_fog / (late_fog + time_fog)
bayes = lambda prior: 0.8 * prior / (0.8 * prior + 0.1 * (1 - prior))
print("late given fog", direct, bayes(0.2), "winter", bayes(0.5))
assert late_fog / 20 == 0.8 and time_fog / 80 == 0.1
assert math.isclose(direct, 2 / 3) and math.isclose(bayes(0.2), direct) and round(bayes(0.5), 2) == 0.89
a = math.log(0.8 / 0.1) + math.log(0.2 / 0.8)
assert math.isclose(1 / (1 + math.exp(-a)), direct)
assert 2**20 == 1_048_576
# A probability model can be moved to a new class share if the old share is known.
odds = direct / (1 - direct) / (0.2 / 0.8) * (0.5 / 0.5)
assert math.isclose(odds, 8) and math.isclose(odds / (1 + odds), bayes(0.5))

# The race. Twelve clues agree with the class 62 percent of the time. Two of them appear three more times.
torch.manual_seed(0)
clues, copies, reps = 12, 3, 200

def draw(n, r):
    y = (torch.rand(r, n) < 0.5).float()
    base = (torch.rand(r, n, clues) < torch.where(y[..., None] > 0, 0.62, 0.38)).float()
    return torch.cat([base] + [base[..., :2]] * copies, -1), y

Xt, Yt = (t[0] for t in draw(20000, 1))
d = Xt.shape[1]
assert d == 18

def generative(x, y):
    n1, n0 = y.sum(1, keepdim=True), (1 - y).sum(1, keepdim=True)
    p1 = (torch.einsum("rnd,rn->rd", x, y) + 1) / (n1 + 2)
    p0 = (torch.einsum("rnd,rn->rd", x, 1 - y) + 1) / (n0 + 2)
    w = (p1 / (1 - p1)).log() - (p0 / (1 - p0)).log()
    return w, ((1 - p1) / (1 - p0)).log().sum(1) + ((n1 + 1) / (n0 + 1)).log()[:, 0]

def discriminative(x, y):
    X = torch.cat([x, torch.ones(*x.shape[:2], 1)], -1)
    w = torch.zeros(len(x), d + 1)
    for _ in range(12):  # Newton steps with a tiny penalty, since small sets can be separable
        p = torch.sigmoid(torch.einsum("rnd,rd->rn", X, w))
        g = torch.einsum("rnd,rn->rd", X, p - y) + 0.01 * w
        H = torch.einsum("rnd,rn,rne->rde", X, p * (1 - p), X) + 0.01 * torch.eye(d + 1)
        w = w - torch.linalg.solve(H, g)
    return w[:, :-1], w[:, -1]

error = lambda w, c: ((Xt @ w.T + c > 0).float() != Yt[:, None]).float().mean().item()
sizes = [8, 16, 32, 64, 128, 256, 512, 1024]
gen, dis = [], []
for n in sizes:
    x, y = draw(n, reps)
    gen.append(error(*generative(x, y)))
    dis.append(error(*discriminative(x, y)))
print("generative", [round(e, 3) for e in gen])
print("discriminative", [round(e, 3) for e in dis])
votes = (2 * Xt[:, :clues] - 1).sum(1)
floor = torch.where(votes == 0, 0.5, ((votes > 0).float() != Yt).float()).mean().item()
print("best possible", floor)
# x, y are the largest sets. Columns 0, 12, 14 and 16 are one clue.
w = discriminative(x, y)[0].mean(0)
same = w[[0, 12, 14, 16]]
assert (same - same[0]).abs().max() < 1e-3
assert abs(same.sum().item() - w[2:12].mean().item()) < 0.1
assert gen[0] < dis[0] and gen[1] < dis[1] and gen[2] < dis[2]
assert all(g > e + 0.03 for g, e in zip(gen[4:], dis[4:]))
assert round(100 * gen[0]) == 36 and round(100 * dis[0]) in (43, 44) and gen[-1] > 0.24 and 0.2 <= dis[-1] < 0.21 and 0.2 <= floor < 0.21

# Population limits of the two fits on the clue problem, summed over all 2^12 patterns.
grid = torch.cartesian_prod(*[torch.tensor([0.0, 1.0], dtype=torch.double)] * clues)
p1 = torch.where(grid > 0, 0.62, 0.38).prod(1)
p0 = torch.where(grid > 0, 0.38, 0.62).prod(1)
signs = 2 * grid - 1
unit = math.log(0.62 / 0.38)

def limit_error(score):
    wrong1 = torch.where(score.abs() < 1e-9, 0.5, (score < 0).double())
    return (0.5 * p1 * wrong1 + 0.5 * p0 * (1 - wrong1)).sum().item()

counted = unit * (signs.sum(1) + copies * signs[:, :2].sum(1))
print("limits", limit_error(counted), limit_error(unit * signs.sum(1)))
assert round(limit_error(counted), 3) == 0.246 and round(limit_error(unit * signs.sum(1)), 3) == 0.204

# Union bound over 2d frequencies.
need = lambda d: math.ceil(math.log(4 * d / 0.05) / (2 * 0.05**2))
assert need(20) == 1476 and need(20000) == 2858

# Efron's relative efficiency at equal priors: A0 * (1 + Delta^2 / 4), eq. 3.23.
u = torch.linspace(-12, 12, 24001, dtype=torch.double)
phi = torch.exp(-u * u / 2) / math.sqrt(2 * math.pi)

def efficiency(D):
    f = math.exp(-D * D / 8) * phi / torch.cosh(D * u / 2)
    return torch.trapezoid(f, u).item() * (1 + D * D / 4)

assert [round(efficiency(D), 3) for D in (1, 2, 3, 4)] == [0.995, 0.899, 0.641, 0.343]

PX = lambda n: 56 + 43.5 * (math.log2(n) - 3)
PY = lambda e: 176 - 520 * (e - 0.15)
path = lambda v: "M" + "L".join(f"{PX(n):.1f} {PY(e):.0f}" for n, e in zip(sizes, v))
print([PX(n) for n in (8, 32, 128, 512)])
fig = {"nb": path(gen), "lr": path(dis)}
page = open("book/chapters/discriminative-generative.mdx").read()
assert all(p in page for p in fig.values())
