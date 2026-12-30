"""Numbers and derivations in book/chapters/mle.mdx. Entropy units are nats."""

import itertools
import math

import numpy as np
import torch
from scipy import integrate, optimize, stats

z = 1.96
Phi = stats.norm.cdf


def near(value, shown, places):
    assert round(float(value), places) == shown, (float(value), shown)


def quad(f, a=-np.inf, b=np.inf):
    return integrate.quad(f, a, b, limit=400)[0]


# Ten tosses, seven heads.
L = lambda t: t**7 * (1 - t) ** 3
assert math.isclose(sum(0.3 ** sum(s) * 0.7 ** (10 - sum(s))
                        for s in itertools.product([0, 1], repeat=10)), 1)
assert math.isclose(quad(L, 0, 1), 1 / 1320)
near(L(0.7) / L(0.5), 2.277, 3)
assert math.comb(10, 7) == 120
near(math.sqrt(0.7 * 0.3 / 10), 0.145, 3)
near(0.7 - z * math.sqrt(0.021), 0.416, 3)
near(0.7 + z * math.sqrt(0.021), 0.984, 3)

# Gaussian variance: bias and variance of the maximum likelihood estimate.
rng = np.random.default_rng(0)
for n in (2, 5):
    v = rng.standard_normal((2_000_000, n)).var(axis=1)
    assert abs(v.mean() - (n - 1) / n) < 0.003
    assert abs(v.var() - 2 * (n - 1) / n**2) < 0.01


# Fisher information table, by quadrature or enumeration.
def bern(x, t):
    return t if x else 1 - t


t = 0.3
assert math.isclose(sum(bern(x, t) * ((x - t) / (t * (1 - t))) ** 2 for x in (0, 1)),
                    1 / (t * (1 - t)))
# In the logit eta the score is x - t, with information t(1-t).
assert math.isclose(sum(bern(x, t) * (x - t) ** 2 for x in (0, 1)), t * (1 - t))
pmf = stats.binom(2, t).pmf
assert math.isclose(sum(pmf(k) * ((k - 2 * t) / (t * (1 - t))) ** 2 for k in range(3)),
                    2 / (t * (1 - t)))
mu, v = 0.4, 1.7
dens = stats.norm(mu, math.sqrt(v)).pdf
s = [lambda x: (x - mu) / v, lambda x: -1 / (2 * v) + (x - mu) ** 2 / (2 * v * v)]
I = np.array([[quad(lambda x: dens(x) * a(x) * b(x)) for b in s] for a in s])
assert np.allclose(I, np.diag([1 / v, 1 / (2 * v * v)]))
cauchy = stats.cauchy.pdf
I_c = quad(lambda x: cauchy(x) * (2 * x / (1 + x * x)) ** 2)
assert math.isclose(I_c, 0.5)
assert math.isclose(1 / (4 * cauchy(0) ** 2), math.pi**2 / 4)
near((1 / I_c) / (math.pi**2 / 4), 0.811, 3)

# KL between nearby members is half the quadratic form (Bernoulli).
for h in (1e-2, 1e-3):
    kl = t * math.log(t / (t + h)) + (1 - t) * math.log((1 - t) / (1 - t - h))
    assert abs(kl / (0.5 * h * h / (t * (1 - t))) - 1) < 3 * h

# Natural gradient: h = -sqrt(2 eps / g'I^-1 g) I^-1 g minimises g'h on the ellipsoid.
A = np.array([[3.0, 1.0], [1.0, 0.5]])
g, eps = np.array([1.0, -2.0]), 0.1
h = -math.sqrt(2 * eps / (g @ np.linalg.solve(A, g))) * np.linalg.solve(A, g)
root = np.linalg.cholesky(np.linalg.inv(A))
circle = [math.sqrt(2 * eps) * root @ [math.cos(a), math.sin(a)]
          for a in np.linspace(0, 2 * math.pi, 20001)]
assert math.isclose(h @ A @ h / 2, eps) and g @ h <= min(g @ c for c in circle) + 1e-9

# Hardy-Weinberg model on counts (6, 1, 3) of K = 2, 1, 0.
k = torch.tensor([2.0] * 6 + [1.0] + [0.0] * 3, dtype=torch.float64)
theta = k.mean().item() / 2
var_k = k.var(unbiased=False).item()
assert math.isclose(theta, 0.65)
near(var_k, 0.81, 4)
near(var_k / 4, 0.2025, 4)
near(theta * (1 - theta) / 2, 0.11375, 5)
near((var_k / 4) / (theta * (1 - theta) / 2), 1.780, 3)
near(math.sqrt(theta * (1 - theta) / 20), 0.107, 3)
near(math.sqrt(var_k / 40), 0.142, 3)

sample = """import torch

k = torch.tensor([2.0] * 6 + [1.0] + [0.0] * 3, dtype=torch.float64)  # [10]
theta = k.mean() / 2  # 0.65

def log_q(t):  # one log probability per individual, [10]
    ways = 1 + (k == 1).double()
    return ways.log() + k * t.log() + (2 - k) * (1 - t).log()

scores = torch.autograd.functional.jacobian(log_q, theta)  # [10]
H = -torch.autograd.functional.hessian(lambda t: log_q(t).mean(), theta)
J = (scores**2).mean()
model_se = (1 / (len(k) * H)).sqrt()      # 0.107
sandwich_se = (J / H**2 / len(k)).sqrt()  # 0.142"""
scope = {}
exec(sample, scope)
near(scope["model_se"], 0.107, 3)
near(scope["sandwich_se"], 0.142, 3)


# Coverage of theta for the Hardy-Weinberg fit, truth P(K = 0,1,2) = (.3,.1,.6).
def hw_coverage(n):
    model = sandwich = 0.0
    for n0 in range(n + 1):
        n1 = np.arange(n - n0 + 1)
        n2 = n - n0 - n1
        p = stats.binom.pmf(n0, n, 0.3) * stats.binom.pmf(n1, n - n0, 0.1 / 0.7)
        th = (n1 + 2 * n2) / (2 * n)
        vk = (n1 + 4 * n2) / n - (2 * th) ** 2
        miss = np.abs(th - 0.65)
        model += p[miss <= z * np.sqrt(th * (1 - th) / (2 * n))].sum()
        sandwich += p[miss <= z * np.sqrt(np.clip(vk, 0, None) / (4 * n))].sum()
    return 100 * model, 100 * sandwich


for n, shown in {10: (83.3, 86.6), 100: (85.1, 94.6), 400: (85.1, 94.9)}.items():
    got = hw_coverage(n)
    near(got[0], shown[0], 1)
    near(got[1], shown[1], 1)
near(100 * (2 * Phi(z / math.sqrt(0.2025 / 0.11375)) - 1), 85.8, 1)

# Exponential model on Gamma(shape 1/2, scale 2) data, i.e. chi-square with 1 df.
assert stats.gamma(0.5, scale=2).stats() == (1.0, 2.0)
for n, shown in {25: 84.5, 100: 83.7, 400: 83.5}.items():
    half = z / math.sqrt(n)
    chi = stats.chi2(n)
    near(100 * (chi.cdf(n * (1 + half)) - chi.cdf(n * (1 - half))), shown, 1)
near(100 * (2 * Phi(z / math.sqrt(2)) - 1), 83.4, 1)


def exp_sandwich(n, reps=200_000, chunk=20_000):
    gen = np.random.default_rng(1)
    hits = 0
    for _ in range(reps // chunk):
        x = gen.gamma(0.5, 2.0, (chunk, n))
        m = x.mean(axis=1)
        lam = 1 / m
        se = lam**2 * x.std(axis=1) / math.sqrt(n)
        hits += (np.abs(lam - 1) <= z * se).sum()
    return 100 * hits / reps


for n, shown in {25: 92.2, 100: 94.1, 400: 94.7}.items():
    got = exp_sandwich(n)
    assert abs(got - shown) < 0.25, (n, got)


# Correct binomial model, interval x/n +- 1.96 sqrt(t(1-t)/n).
def binom_coverage(n, p):
    x = np.arange(n + 1)
    th = x / n
    ok = np.abs(th - p) <= z * np.sqrt(th * (1 - th) / n)
    return 100 * stats.binom.pmf(x, n, p)[ok].sum()


for n, p, shown in [(10, 0.5, 89.1), (20, 0.1, 87.6), (100, 0.05, 87.7),
                    (100, 0.5, 94.3), (1000, 0.01, 92.7)]:
    near(binom_coverage(n, p), shown, 1)

# Freedman's curved logit fitted by a straight one, x uniform on [0, 10].
nodes, weights = np.polynomial.legendre.leggauss(200)
x, w = 5 * (nodes + 1), weights / 2
p = 1 / (1 + np.exp(-(-3 * x + 0.5 * x**2)))
X = np.stack([np.ones_like(x), x], 1)


def loss(beta):
    eta = X @ beta
    return w @ (np.logaddexp(0, eta) - p * eta)


def grad(beta):
    return X.T @ (w * (1 / (1 + np.exp(-X @ beta)) - p))


beta = optimize.minimize(loss, [-5.0, 1.0], jac=grad, method="BFGS", tol=1e-10).x
near(beta[0], -5.37, 2)
near(beta[1], 0.95, 2)


# Hodges with alpha = 0: n * mean squared error at sqrt(n) * theta = m.
def hodges(n, m):
    c = n**0.25
    a, b = -c - m, c - m  # |Z + m| < c  iff  a < Z < b
    phi = stats.norm.pdf
    inside = Phi(b) - Phi(a) if a < 0 else stats.norm.sf(a) - stats.norm.sf(b)
    # E[Z^2 ; a < Z < b] = P + a phi(a) - b phi(b); take the complement stably.
    outside_z2 = (stats.norm.cdf(a) - a * phi(a)) + (stats.norm.sf(b) + b * phi(b))
    return outside_z2 + m * m * inside


near(hodges(100, 0), 0.019, 3)
assert 1e-22 < hodges(10**4, 0) < 1e-20 and hodges(10**6, 0) < 1e-100
for n, shown, places in [(100, 5.6, 1), (10**4, 68.9, 1), (10**6, 858, 0)]:
    grid = np.linspace(0, n**0.25 + 4, 400_001)
    near(max(hodges(n, m) for m in grid[::200]), shown, places)

# Efron: logistic regression against the joint Gaussian fit, equal priors.
# Ratio of asymptotic variances of a slope orthogonal to the mean difference:
# (4 + D^2)/n against 1/(n E[p(1-p)]).
for D, shown in [(2, 0.899), (3, 0.641), (4, 0.343)]:
    Epq = math.exp(-D * D / 8) / 4 * quad(
        lambda u: stats.norm.pdf(u) / math.cosh(D * u / 2), -40, 40)
    near((4 + D * D) * Epq, shown, 3)

# Buja et al., PercIndustrial: same estimate, two standard errors.
near(2.82 * 0.321 / 0.592, 1.53, 2)

# Uniform(0, theta) with theta = 1: max against twice the mean.
for n in (1, 2, 3, 10):
    mse_max = quad(lambda m: (m - 1) ** 2 * n * m ** (n - 1), 0, 1)
    assert math.isclose(mse_max, 2 / ((n + 1) * (n + 2)))
    assert math.isclose(4 * (1 / 12) / n, 1 / (3 * n))
n = 10**6
assert abs((1 - 1.5 / n) ** n - math.exp(-1.5)) < 1e-5

# Neyman-Scott, sigma^2 = 1.
pairs = np.random.default_rng(2).standard_normal((2, 1_000_000))
assert abs(((pairs[0] - pairs[1]) ** 2).sum() / (4 * pairs.shape[1]) - 0.5) < 0.005

# Two-component mixture with one mean on a data point: unbounded as sigma -> 0.
data = np.array([-1.5, -1.0, 0.0, 0.5, 2.0])
ll = [np.log(0.5 * stats.norm.pdf(data) + 0.5 * stats.norm.pdf(data, 2.0, sd)).sum()
      for sd in (1e-1, 1e-3, 1e-5)]
assert ll[0] < ll[1] < ll[2]
assert math.isclose(ll[2] - ll[1], math.log(100), rel_tol=1e-2)

# Lines fitted to x^2 under uniform inputs.
for lo, shown in [(0, (-1 / 6, 1)), (1, (-13 / 6, 3))]:
    moment = lambda j: quad(lambda u: u**j, lo, lo + 1)
    a, b = np.linalg.solve([[1, moment(1)], [moment(1), moment(2)]],
                           [moment(2), moment(3)])
    assert np.allclose((a, b), shown)

# H = J under a wrong model: N(theta, 1) fitted to Laplace data of variance one.
lap = stats.laplace(scale=1 / math.sqrt(2)).pdf
assert math.isclose(quad(lambda u: u * u * lap(u), -np.inf, 0) * 2, 1, rel_tol=1e-8)
# No such example on {0, 1, 2}: total mass, mean and second moment fix the pmf.
assert abs(np.linalg.det([[1, 1, 1], [0, 1, 2], [0, 1, 4]])) > 1

# Natural gradient under theta = theta(phi) with Jacobian J: J h_phi = h_theta.
jac = np.array([[2.0, 0.3], [-1.0, 1.5]])
h_phi = np.linalg.solve(jac.T @ A @ jac, jac.T @ g)
assert np.allclose(jac @ h_phi, np.linalg.solve(A, g))

# Median of Laplace(0, b) samples: n Var tends to b^2, slowly. The median of
# n = 2k + 1 uniforms is Beta(k + 1, k + 1), which gives the exact variance.
ratios = []
for n in (1001, 10001, 100001):
    k, w = (n - 1) // 2, 8 / math.sqrt(n)
    dens = stats.beta(k + 1, k + 1).pdf
    v = quad(lambda u: dens(u) * stats.laplace.ppf(u, scale=2) ** 2, 0.5 - w, 0.5) * 2
    ratios.append(n * v / 4)
assert ratios[0] > ratios[1] > ratios[2] and abs(ratios[2] - 1) < 0.01

print("mle checks passed")
