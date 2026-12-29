# Checks every number in sampling.md and draws the two "ours" figures.
from fractions import Fraction as F
from itertools import product, permutations
from math import prod, exp
from pathlib import Path
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

pool = ["a", "a", "a", "b"]
wr = list(product(range(4), repeat=2))
wor = list(permutations(range(4), 2))
def P(space, event): return F(sum(map(event, space)), len(space))
for name, s in (("with", wr), ("without", wor)):
    k = [P(s, lambda t: [pool[i] for i in t].count("b") == c) for c in (0, 1, 2)]
    same = P(s, lambda t: pool[t[0]] == pool[t[1]])
    rep = P(s, lambda t: t[0] == t[1])
    print(name, "K", k, "same concept", same, "repeat", rep,
          "marginals", P(s, lambda t: pool[t[0]] == "b"), P(s, lambda t: pool[t[1]] == "b"))
tv = sum(abs(F(wr.count(t), 16) - F(wor.count(t), 12)) for t in wr) / 2
print("TV ordered", tv)
perms = list(permutations(range(4)))
print("epoch: b in batch1", P(perms, lambda p: 3 in p[:2]),
      "in both", P(perms, lambda p: 3 in p[:2] and 3 in p[2:]))
print("b never in 4 wr draws", F(3, 4) ** 4, float(F(3, 4) ** 4))
# construction
print("mix 2:1 per a-pair", F(2, 3) / 3, "b", F(1, 3))
print("union shares YFCC", 15 / (413 + 15), "per-pair ratio", (1 / 3 / 15) / (2 / 3 / 413))
print("32768/3", 32768 / 3)
B, n = 32768, 413_000_000
p = 1 - exp(sum(__import__("math").log1p(-j / n) for j in range(B)))
print("P(repeat) B=32768 n=413M", p, "bound", B * (B - 1) / (2 * n))
for B2 in (1024, 4096):
    print(B2, 1 - prod(1 - j / n for j in range(B2)))
print("bootstrap", 1 - (1 - 1 / 1000) ** 1000, 1 - exp(-1))
# inverse CDF
pmf = [F(1, 2), F(3, 10), F(1, 5)]
cdf = [sum(pmf[:i + 1]) for i in range(3)]
for u in (F(12, 100), F(50, 100), F(61, 100), F(93, 100)):
    print("u", float(u), "->", next(i for i, c in enumerate(cdf) if u <= c) + 1)

out = Path(__file__).resolve().parents[2] / "public/figures/sampling"
out.mkdir(parents=True, exist_ok=True)
def save(fig, name):
    b = io.BytesIO(); fig.savefig(b, format="png", dpi=200); plt.close(fig)
    Image.open(b).save(out / name, "WEBP", quality=90)
    print(name, (out / name).stat().st_size)
plt.rcParams.update({"font.size": 11})

fig, ax = plt.subplots(figsize=(4.2, 3.4), layout="constrained")
edges = [0, .5, .8, 1]
for i in range(3):
    ax.hlines(edges[i + 1], i + 1, i + 2, color="C0", lw=2)
    ax.plot(i + 1, edges[i + 1], "o", color="C0")
    ax.plot(i + 1, edges[i], "o", mfc="white", color="C0")
    ax.plot([i + 1] * 2, edges[i:i + 2], ":", color="C0")
ax.hlines(0, 0.3, 1, color="C0", lw=2)
ax.annotate("", (2, .61), (0.3, .61), arrowprops=dict(arrowstyle="->", color="C3"))
ax.annotate("", (2, 0), (2, .61), arrowprops=dict(arrowstyle="->", color="C3"))
ax.text(.35, .64, "u = 0.61", color="C3"); ax.text(2.07, .05, "X = 2", color="C3")
ax.set(xlim=(.3, 4), ylim=(-.03, 1.06), xlabel="x", ylabel="F(x)", xticks=[1, 2, 3], yticks=edges)
save(fig, "inverse-cdf.webp")

fig, axes = plt.subplots(2, 1, figsize=(4.2, 5), layout="constrained")
x = range(3)
for off, vals, lab, h in ((-.2, [9/16, 6/16, 1/16], "with replacement", ""), (.2, [1/2, 1/2, 0], "without", "//")):
    bars = axes[0].bar([i + off for i in x], vals, .4, label=lab, hatch=h)
    axes[0].bar_label(bars, labels=[f"{v:.3g}" for v in vals], fontsize=9)
axes[0].set(xticks=list(x), ylim=(0, .75), xlabel="number of b pairs in a batch of 2", ylabel="probability", title="Same pool, two rules")
axes[0].legend(frameon=False, fontsize=9)
bars = axes[1].bar(["uniform over\nall 4 pairs", "sources\nmixed 2:1", "a$_3$ removed\nby a filter"], [1/4, 1/3, 1/3], .6, color="C2")
axes[1].bar_label(bars, labels=["1/4", "1/3", "1/3"])
axes[1].set(ylim=(0, .42), ylabel="P(concept b)", title="One draw, three constructions")
save(fig, "batch-laws.webp")
