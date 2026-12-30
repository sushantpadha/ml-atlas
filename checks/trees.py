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
