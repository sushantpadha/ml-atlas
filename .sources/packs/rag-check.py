"""Recompute the numbers in rag.md. Standard library only."""
import math

docs = {
    "A": "first tay bridge fell storm 28 december 1879 train crossing",
    "B": "tacoma narrows bridge collapse 7 november 1940 film bridge collapse shown engineers",
    "C": "dundee city north bank firth tay",
}
query = "tay bridge collapse".split()
toks = {k: v.split() for k, v in docs.items()}
N, avg = len(toks), sum(map(len, toks.values())) / len(toks)


def idf(t):
    n = sum(t in d for d in toks.values())
    return math.log(1 + (N - n + .5) / (n + .5))


def bm25(d, k1=1.2, b=.75):
    norm = k1 * (1 - b + b * len(d) / avg)
    return sum(idf(t) * d.count(t) / (norm + d.count(t)) for t in query)


print("lengths", {k: len(v) for k, v in toks.items()}, "mean", avg)
print("idf", {t: round(idf(t), 4) for t in query})
print("rsj idf", {t: round(math.log((N - n + .5) / (n + .5)), 4) for t in query for n in [sum(t in d for d in toks.values())]})
print("bm25", {k: round(bm25(v), 4) for k, v in toks.items()})
print("saturation tf/(1.2+tf)", [round(f / (1.2 + f), 3) for f in (1, 2, 4, 8)])

prior = (.6, .4)
p1, p2 = (.9, .1), (.1, .9)
seq = sum(p * a * b for p, a, b in zip(prior, p1, p2))
tok = sum(p * a for p, a in zip(prior, p1)) * sum(p * b for p, b in zip(prior, p2))
print("sequence", round(seq, 4), "token", round(tok, 4))
like = (.02, .5)
z = sum(p * l for p, l in zip(prior, like))
post = [p * l / z for p, l in zip(prior, like)]
print("evidence", round(z, 4), "posterior", [round(x, 4) for x in post], "gradient", [round(x - p, 4) for x, p in zip(post, prior)])

cells = {"both": (.24, .83), "gain": (.17, .88), "loss": (.10, .14), "neither": (.49, .11)}
recall = sum(w * r for w, r in cells.values())
hit = sum(cells[c][0] * cells[c][1] for c in ("both", "gain"))
right = cells["both"][0] + cells["gain"][0]
print("Mallen: closed", .24 + .10, "with", right, "recall", round(recall, 4))
print("correct given hit", round(hit / recall, 4), "given miss", round((right - hit) / (1 - recall), 4), "correct with miss", round(right - hit, 4))

d, L, P = 4096, 32, 8e9
for k in (5, 20, 100):
    n = 150 * k
    print(k, "passages", n, "tokens", f"linear {2*P*n:.3g} quadratic {2*d*L*n*n:.3g}", "cache MiB", n * 128 / 1024)
v = 21_015_324
print("index GB", round(v * 768 * 4 / 1e9, 2), "exact MACs", f"{v*768:.3g}")
