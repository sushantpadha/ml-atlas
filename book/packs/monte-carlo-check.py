# Checks every computed number in monte-carlo.md and draws the two "ours" figures.
# Toy values throughout: not TinyCLIP's data, scores or measurements.
from math import comb, log, sqrt, erf, lgamma, exp, pi
from pathlib import Path
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

Phi = lambda z: .5 * (1 + erf(z / sqrt(2)))
def pmf(n, p):
    return [exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * log(p) + (n - k) * log(1 - p))
            for k in range(n + 1)]

# Batches of two pairs: the toy of expectation.md section 8 and variance.md section 9.
a, b, p = log(2), -.9 * log(.75) - .1 * log(.25), 5 / 8
mu, v = p * a + (1 - p) * b, p * (1 - p) * (a - b) ** 2
print("B=2 values", a, b, "mean", mu, "var", v, "sd", sqrt(v))

def coverage(n):
    """Exact coverage of mean +- 1.96 se with se over batches and over rows."""
    by_batch = by_row = 0.
    for k, w in enumerate(pmf(n, p)):
        m = b + (a - b) * k / n
        s2 = (a - b) ** 2 * k * (n - k) / (n * (n - 1))        # sample variance of n batch means
        row_s2 = s2 * 2 * (n - 1) / (2 * n - 1)                # same data, each value twice
        by_batch += w * (abs(m - mu) <= 1.96 * sqrt(s2 / n))
        by_row += w * (abs(m - mu) <= 1.96 * sqrt(row_s2 / (2 * n)))
    return by_batch, by_row

for n in (30, 100, 1000, 10000):
    print("n", n, "coverage batch/row", coverage(n), "se", sqrt(v / n), "row formula", sqrt(v / (2 * n)))
print("row limit", 2 * Phi(1.96 / sqrt(2)) - 1)

def row(mine, B=8):  # anchor whose concept is shared by `mine` pairs, itself included
    soft = lambda hi: (hi / (hi * mine + B - mine), 1 / (hi * mine + B - mine))
    (tm, tn), (sm, sn) = soft(9), soft(3)
    return -(mine * tm * log(sm) + (B - mine) * tn * log(sn))
dist = [(comb(8, j) * .75 ** j * .25 ** (8 - j),
         [row(j)] * j + [row(8 - j)] * (8 - j)) for j in range(9)]
m8 = sum(w * sum(r) / 8 for w, r in dist)
vm = sum(w * (sum(r) / 8 - m8) ** 2 for w, r in dist)
v1 = sum(w * sum((x - m8) ** 2 for x in r) / 8 for w, r in dist)
ratio = vm / (v1 / 8)
print("B=8 mean", m8, "var batch", vm, "var row", v1, "ratio", ratio,
      "limit coverage", 2 * Phi(1.96 / sqrt(ratio)) - 1)

# Rare large loss: 0.5 with probability .999, 50.5 with probability .001.
q = .001
def rare(n):
    mean, cover = .5 + 50 * q, 0.
    for k, w in enumerate(pmf(n, q)):
        m = .5 + 50 * k / n
        se = sqrt(2500 * k * (n - k) / (n * (n - 1)) / n)
        cover += w * (abs(m - mean) <= 1.96 * se)
    return cover
for n in (1000, 10000):
    print("rare n", n, "P(no large)", (1 - q) ** n, "coverage", rare(n), "se", 50 * sqrt(q * (1 - q) / n))
print("loss bound at batch 32768", 2 * 50 + log(32768))

# Zero-shot top-1 of TinyCLIP ViT-45M/32 on 50,000 images.
acc, n = .614, 50000
se = sqrt(acc * (1 - acc) / n)
print("acc se", se, "half width", 1.96 * se, "Hoeffding 95%", sqrt(log(2 / .05) / (2 * n)))

out = Path(__file__).resolve().parents[2] / "public/figures/monte-carlo"
out.mkdir(parents=True, exist_ok=True)
def save(fig, name):
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=200); plt.close(fig)
    Image.open(buf).save(out / name, "WEBP", quality=90)
    print(name, (out / name).stat().st_size)
plt.rcParams.update({"font.size": 11})

ns = range(30, 2001, 10)
cov = [coverage(n) for n in ns]
fig, ax = plt.subplots(figsize=(4.2, 3.2), layout="constrained")
ax.plot(ns, [c[0] for c in cov], color="C0", label="SE over batches")
ax.plot(ns, [c[1] for c in cov], color="C3", ls="--", label="SE over rows")
ax.axhline(.95, color="0.4", lw=1, ls=":")
ax.set(xlabel="independent batches n", ylabel="coverage of nominal 95% interval", ylim=(.75, 1))
ax.legend(loc="lower right", frameon=False)
save(fig, "row-coverage.webp")

fig, axes = plt.subplots(2, 1, figsize=(4.2, 4.2), sharex=True, layout="constrained")
for ax, n in zip(axes, (1000, 10000)):
    w = pmf(n, q)
    ks = [k for k in range(n + 1) if .5 + 50 * k / n <= 1.3]
    ax.bar([.5 + 50 * k / n for k in ks], [w[k] for k in ks], width=50 / n * .8, color="C0")
    ax.axvline(.55, color="C3", ls="--", lw=1)
    ax.set(title=f"n = {n:,}", ylabel="probability")
axes[1].set_xlabel("sample mean (true mean 0.55, dashed)")
save(fig, "rare-loss.webp")
