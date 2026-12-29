import itertools
import math
import sys
from pathlib import Path
import torch


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/metrics") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


# Rows are images A and B, columns are captions 1 to 5.
S = torch.tensor([[.20, .90, .50, .80, .10],
                  [.70, .30, .60, .40, .65]])
relevant = [{0, 2, 3}, {1, 4}]  # captions of A, captions of B


def ranking(scores):
    return sorted(range(len(scores)), key=lambda j: (-scores[j], j))


def recall(scores, sets, k):
    hits = [min(ranking(row.tolist()).index(j) + 1 for j in rel) <= k for row, rel in zip(scores, sets)]
    return sum(hits) / len(hits)


reverse = [{0}, {1}, {0}, {0}, {1}]
for k in (1, 2, 3):
    print(k, recall(S, relevant, k), recall(S.T, reverse, k))
assert [ranking(r.tolist()) for r in S] == [[1, 3, 2, 0, 4], [0, 4, 2, 3, 1]]
assert [recall(S, relevant, k) for k in (1, 2)] == [0.0, 1.0]
assert [ranking(r.tolist()) for r in S.T] == [[1, 0], [0, 1], [1, 0], [0, 1], [1, 0]]
assert [recall(S.T, reverse, k) for k in (1, 2)] == [0.4, 1.0]
# Fraction of relevant captions retrieved at K=2, a different quantity.
frac = [len(set(ranking(r.tolist())[:2]) & rel) / len(rel) for r, rel in zip(S, relevant)]
assert abs(sum(frac) / 2 - (1 / 3 + 1 / 2) / 2) < 1e-12


def chance(G, m, K):
    return 1 - math.comb(G - m, K) / math.comb(G, K)


for G, m, K in ((5, 2, 2), (6, 3, 3), (7, 1, 4)):
    combos = list(itertools.combinations(range(G), K))
    assert abs(chance(G, m, K) - sum(any(i < m for i in c) for c in combos) / len(combos)) < 1e-12
assert abs(chance(5, 3, 1) - 0.6) < 1e-12 and abs(chance(5, 2, 1) - 0.4) < 1e-12
assert abs(chance(5000, 5, 1) - 0.001) < 1e-12 and abs(chance(1000, 1, 1) - 0.001) < 1e-12
print(chance(5000, 5, 10), chance(1000, 1, 10))
assert abs(chance(5000, 5, 10) - 0.00996) < 5e-5

exec('''
import torch

def recall_at_k(scores, relevant, k):
    # scores [queries, gallery]; relevant is a boolean tensor of the same shape
    order = scores.argsort(dim=1, descending=True, stable=True)   # ties keep index order
    top = relevant.gather(1, order[:, :k])
    return top.any(dim=1).float().mean()

scores = torch.tensor([[.20, .90, .50, .80, .10], [.70, .30, .60, .40, .65]])
relevant = torch.tensor([[1, 0, 1, 1, 0], [0, 1, 0, 0, 1]], dtype=torch.bool)
print(recall_at_k(scores, relevant, 2), recall_at_k(scores.T, relevant.T, 1))
assert recall_at_k(scores, relevant, 2) == 1.0
assert torch.isclose(recall_at_k(scores.T, relevant.T, 1), torch.tensor(.4))
''', {})


def box(x, y, label, good):
    fill, stroke = ("#cfe0f5", "#2563b0") if good else ("#fff", "#999")
    return (f'<rect x="{x}" y="{y}" width="60" height="34" fill="{fill}" stroke="{stroke}"/>'
            f'<text x="{x + 30}" y="{y + 22}" text-anchor="middle">{label}</text>')


body = '<text x="8" y="16">Captions in rank order, best first</text>'
for i, name in enumerate("AB"):
    y = 30 + 76 * i
    body += f'<text x="8" y="{y + 16}">Image {name}: {len(relevant[i])} valid captions</text>'
    for r, j in enumerate(ranking(S[i].tolist())):
        body += box(8 + 70 * r, y + 24, f"c{j + 1}" + (" ✓" if j in relevant[i] else ""), j in relevant[i])
body += '<path d="M73 50V92M73 126V168" stroke="#1a1a1a" stroke-dasharray="4 3"/><text x="80" y="208">dashed line: K = 1</text>'
body += '<text x="80" y="226">No valid caption left of it, so R@1 = 0.</text>'
figure("gallery.svg", 236, body)
print("metrics ok")

assert 5 / 5000 == 1 / 1000 and 5 / 25000 == 1 / 5000
