"""Verify the entropy, loss floor and plug-in bias examples."""

from math import comb, exp, isclose, lgamma, log, log2

import torch

def entropy(p):
    return torch.special.entr(p).sum(-1)  # entr(0) = 0, unit: nats

joint = torch.tensor([[0.25, 0.25], [0.0, 0.5]], dtype=torch.double)  # rows: V, columns: X = U or V
pv = joint.sum(1)
h_x = entropy(joint.sum(0))
h_x_given_v = entropy(joint / pv[:, None])
print(h_x.item(), h_x_given_v, (pv * h_x_given_v).sum().item())


def shannon(probabilities):
    return -sum(p * log(p) for p in probabilities if p > 0)


assert round(h_x.item() / log(2), 3) == 0.811
assert isclose((pv * h_x_given_v).sum().item() / log(2), 0.5)
assert isclose(h_x_given_v[0].item(), log(2))
assert h_x_given_v[1].item() == 0

same = 5 / 8
teacher_rows = [(0.5, 0.5), (0.9, 0.1)]
student_rows = [(0.5, 0.5), (0.75, 0.25)]
weights = [same, 1 - same]
joint_mass = [weight * p for weight, row in zip(weights, teacher_rows) for p in row]
probability_own = sum(joint_mass[::2])
h_s, h_j = shannon(weights), shannon([probability_own, 1 - probability_own])
h_j_given_s = sum(weight * shannon(row) for weight, row in zip(weights, teacher_rows))
h_sj = shannon(joint_mass)
assert isclose(probability_own, 0.65)
assert isclose(h_sj, h_s + h_j_given_s)
assert tuple(round(value, 4) for value in (h_s, h_j, h_j_given_s, h_sj)) == (0.6616, 0.6474, 0.5551, 1.2167)
assert round(h_j - h_j_given_s, 4) == 0.0923
assert round(shannon(teacher_rows[0]), 4) == 0.6931
assert round(shannon(teacher_rows[1]), 4) == 0.3251
assert round(shannon(teacher_rows[1]) / log(2), 3) == 0.469
assert round(sum(map(shannon, teacher_rows)) / 2, 4) == 0.5091

loss = -sum(weight * sum(p * log(q) for p, q in zip(teacher, student))
            for weight, teacher, student in zip(weights, teacher_rows, student_rows))
assert round(loss, 4) == 0.5823
assert round(loss - h_j_given_s, 4) == 0.0272
assert log2(32_768) == 15

grouped = shannon([0.5, 1 / 3, 1 / 6])
assert isclose(grouped, log(2) + 0.5 * shannon([2 / 3, 1 / 3]))
assert round(grouped / log(2), 3) == 1.459
assert isclose(shannon([0.5, 0.25, 0.125, 0.125]) / log(2), 1.75)
assert round(shannon([0.5, 0.25, 0.25]), 4) == 1.0397
assert round(1 / log(2), 4) == 1.4427
assert round(-log2(0.001)) == 10
assert round(shannon([0.01, 0.99]) / log(2), 3) == 0.081
assert round(shannon([0.01, 0.99]) / log(2) + 0.01 * log2(10**6), 3) == 0.280

for n, expected in ((1, 0), (2, 0.5), (4, 0.781), (10, 0.923)):
    plugin = sum(comb(n, k) / 2**n * shannon([k / n, 1 - k / n]) for k in range(n + 1))
    assert round(plugin / log(2), 3) == expected

assert round(log2(26), 2) == 4.70
assert round(log2(500), 2) == 8.97
assert round(log(10_000), 2) == 9.21
assert round(log(50_000), 2) == 10.82

# Paninski figure 1: mean plug-in entropy, uniform law on 500 outcomes, n = 1000.
n, m = 1000, 500
mean_plugin = -m * sum(
    exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * log(1 / m) + (n - k) * log(1 - 1 / m))
    * (k / n) * log2(k / n)
    for k in range(1, n + 1))
assert round(mean_plugin, 1) == 8.6
