import math
import torch

boats = torch.tensor([0., 1., 2., 9., 10., 14.])

def rounds(x, c):
    out = []
    while True:
        d = torch.cdist(x, c) ** 2
        k = d.argmin(1)
        out.append((c.squeeze(1).tolist() if c.shape[1] == 1 else c.tolist(), round(d.min(1).values.sum().item(), 1), k.tolist()))
        new = torch.stack([x[k == j].mean(0) for j in range(len(c))])
        if torch.equal(new, c):
            return out
        c = new

trace = rounds(boats[:, None], torch.tensor([[0.], [1.]]))
for row in trace:
    print(row)
# The cost right after a move, with the old choices still in place.
after = lambda k, c: sum((b - c[j]) ** 2 for b, j in zip(boats.tolist(), k))
assert trace[0][1] == 315 and trace[0][2] == [0, 1, 1, 1, 1, 1]
assert [round(v, 1) for v in trace[1][0]] == [0.0, 7.2] and round(after(trace[0][2], trace[1][0]), 1) == 122.8
assert trace[2][0] == [1, 11] and trace[2][1] == 16 and len(trace) == 3 and trace[1][1] == 62.3

# A rectangle with a bad resting place.
R = torch.tensor([[0., 0.], [0., 1.], [4., 0.], [4., 1.]])
bad, good = rounds(R, torch.tensor([[2., 0.], [2., 1.]])), rounds(R, torch.tensor([[0., .5], [4., .5]]))
print("rectangle", bad[-1][1], good[-1][1])
assert len(bad) == 1 and bad[0][1] == 16 and good[-1][1] == 1

# The cost never rises, and falls with every added centre for the best grouping of the boats.
torch.manual_seed(0)
X = torch.randn(300, 2)
costs = [r[1] for r in rounds(X, X[:5].clone())]
assert all(a >= b for a, b in zip(costs, costs[1:]))
s = boats.tolist()
def best(points, k):
    if k == 1:
        m = sum(points) / len(points)
        return sum((p - m) ** 2 for p in points)
    return min(best(points[:i], 1) + best(points[i:], k - 1) for i in range(1, len(points) - k + 2))
table = [round(best(s, k), 2) for k in range(1, 7)]
print("best cost for 1 to 6 groups", table)
assert table[1] == 16 and table[-1] == 0 and all(a > b for a, b in zip(table, table[1:]))
assert math.log2(512) == 9

# Prediction prompt: the last boat moves from 14 to 32.
far = rounds(torch.tensor([[0.], [1.], [2.], [9.], [10.], [32.]]), torch.tensor([[1.], [11.]]))
print("far boat", far[-1])
assert far[-1][0][0] == 4.4 or math.isclose(far[-1][0][0], 4.4, rel_tol=1e-6)
assert far[-1][0][1] == 32

fig = {"b1": f"M{24 + 20 * 0} 106l-6 11h12zM{24 + 20 * 7.2:.0f} 106", "b2": f"M{24 + 20 * 1} 164l-6 11h12zM{24 + 20 * 11} 164"}
page = open("src/chapters/k-means.mdx").read()
assert all(p in page for p in fig.values())
