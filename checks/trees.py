import math
import torch

late = [2., 3., 1., 9., 10., 11.]

def error(v):
    m = sum(v) / len(v)
    return sum((a - m) ** 2 for a in v)

mean = lambda v: round(sum(v) / len(v), 1)
cuts = {k: (mean(late[:k]), mean(late[k:]), round(error(late[:k]) + error(late[k:]) + 1e-9, 1)) for k in range(1, 6)}
print("no cut", error(late), cuts)
assert error(late) == 100
assert cuts == {1: (2.0, 6.8, 80.8), 2: (2.5, 7.8, 63.3), 3: (2.0, 10.0, 4.0), 4: (3.8, 10.5, 39.3), 5: (5.0, 11.0, 70.0)}

# A small tree learner, checked against the text.
def grow(X, y, depth):
    if depth == 0 or len(y) < 2 or y.var() == 0:
        return y.mean().item()
    found = (1e-9, None)
    base = (y - y.mean()).square().sum()
    for j in range(X.shape[1]):
        v = X[:, j].unique()
        for t in (v[:-1] + v[1:]) / 2:
            m = X[:, j] <= t
            gain = (base - (y[m] - y[m].mean()).square().sum() - (y[~m] - y[~m].mean()).square().sum()).item()
            if gain > found[0]:
                found = (gain, (j, t.item()))
    if found[1] is None:
        return y.mean().item()
    j, t = found[1]
    m = X[:, j] <= t
    return (j, t, grow(X[m], y[m], depth - 1), grow(X[~m], y[~m], depth - 1))

def ask(tree, x):
    while isinstance(tree, tuple):
        j, t, left, right = tree
        tree = left if x[j] <= t else right
    return tree

W, y = torch.arange(1., 7.)[:, None], torch.tensor(late)
stump = grow(W, y, 1)
print("one question", stump)
assert stump == (0, 3.5, 2.0, 10.0) and ask(stump, [9.]) == 10
logs = grow(W.log(), y, 1)
assert logs[2:] == stump[2:]

# Fog or holiday, but not both. No first question gains anything, and two questions are perfect.
F, l = torch.tensor([[0., 0.], [0., 1.], [1., 0.], [1., 1.]]), torch.tensor([0., 1., 1., 0.])
assert grow(F, l, 5) == 0.5
two = (0, 0.5, grow(F[:2], l[:2], 1), grow(F[2:], l[2:], 1))
assert [ask(two, f) for f in F.tolist()] == l.tolist()

# Growing until every leaf holds one example memorises the noise.
torch.manual_seed(0)
X = torch.rand(60, 1) * 6
t = X[:, 0].sin() + 0.4 * torch.randn(60)
Xn = torch.rand(2000, 1) * 6
tn = Xn[:, 0].sin() + 0.4 * torch.randn(2000)
def miss(tree, A, b):
    return sum((ask(tree, a) - v) ** 2 for a, v in zip(A.tolist(), b.tolist())) / len(b)
res = {d: (round(miss(grow(X, t, d), X, t), 3), round(miss(grow(X, t, d), Xn, tn), 3)) for d in (1, 3, 30)}
print("depth: training and new error", res)
assert res[30][0] == 0 and res[30][1] > res[3][1]
gini = lambda p: sum(q * (1 - q) for q in p)
assert gini([1, 0]) == 0 and gini([0.5, 0.5]) == 0.5 > gini([0.3, 0.7])

# Prediction prompt: the crossing at force 3 was 9 minutes late.
v = [2., 3., 9., 9., 10., 11.]
left = {k: round(error(v[:k]) + error(v[k:]), 2) for k in range(1, 6)}
print("changed", left)
assert min(left, key=left.get) == 2 and left[2] == 3.25 and sum(v[:2]) / 2 == 2.5 and sum(v[2:]) / 4 == 9.75

# A midpoint cut can route a new point differently after a monotone change of units.
assert ask(stump, [3.3]) == 2 and ask(logs, [math.log(3.3)]) == 2 and ask(stump, [3.48]) == 2 and ask(logs, [math.log(3.48)]) == 10

# Gain identity on every cut of the winds, and the depth table.
for k in range(1, 6):
    L, R = late[:k], late[k:]
    assert abs(100 - error(L) - error(R) - k * (6 - k) / 6 * (sum(L) / k - sum(R) / (6 - k)) ** 2) < 1e-9
assert res == {1: (0.215, 0.251), 3: (0.122, 0.201), 30: (0.0, 0.288)}

# Size-weighted Gini of the two splits of (400, 400).
weighted = lambda kids: sum(sum(c) * gini([v / sum(c) for v in c]) for c in kids) / 800
a, b = [(300, 100), (100, 300)], [(200, 400), (200, 0)]
assert all(sum(min(c) for c in s) == 200 for s in (a, b))
assert weighted(a) == 0.375 and abs(weighted(b) - 1 / 3) < 1e-9
# One-hot squared error is n times the Gini index.
p = [0.2, 0.3, 0.5]
onehot = torch.eye(3).repeat_interleave(torch.tensor([2, 3, 5]), 0)
assert abs((onehot - onehot.mean(0)).square().sum().item() - 10 * gini(p)) < 1e-5

# Cost-complexity pruning of the winds: every subtree of the full greedy tree.
def prunings(v):
    """(error, leaves) of every pruned subtree of the greedy tree on the values v."""
    out = [(error(v), 1)]
    if len(v) > 1:
        k = min(range(1, len(v)), key=lambda k: error(v[:k]) + error(v[k:]))
        out += [(a + c, b + d) for a, b in prunings(v[:k]) for c, d in prunings(v[k:])]
    return out
trees = prunings(late)
size = lambda alpha: min(trees, key=lambda t: t[0] + alpha * t[1])[1]
assert [size(a) for a in (0.49, 0.51, 1.49, 1.51, 95.9, 96.1)] == [6, 4, 4, 2, 2, 1]
assert sorted({e for e, n in trees if n == 2})[0] == 4
# Fog or holiday: the four-leaf tree (error 0) beats the root (error 1) when alpha < 1/3.
assert error(l.tolist()) == 1 and 4 * 0.33 < 1 + 0.33 and 4 * 0.34 > 1 + 0.34
