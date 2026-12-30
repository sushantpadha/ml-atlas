"""Verify inverse transform, replacement and dataset construction examples."""

from fractions import Fraction
from itertools import permutations, product
from math import exp, isclose, log1p

import torch

p = torch.tensor([0.5, 0.3, 0.2], dtype=torch.double)
u = torch.tensor([0.12, 0.50, 0.61, 0.93], dtype=torch.double)
index = torch.searchsorted(p.cumsum(0), u)  # first j with cdf[j] >= u
print(index + 1)  # tensor([1, 1, 2, 3])
assert index.tolist() == [0, 0, 1, 2]
assert torch.searchsorted(torch.tensor([0.20, 0.70, 1.0]), 0.71).item() == 2

pool = ("a", "a", "a", "b")
with_replacement = list(product(range(4), repeat=2))
without_replacement = list(permutations(range(4), 2))


def probability(space, event):
    return Fraction(sum(event(outcome) for outcome in space), len(space))


counts = []
for space, expected_counts, duplicate, same in (
    (with_replacement, (Fraction(9, 16), Fraction(6, 16), Fraction(1, 16)), Fraction(1, 4), Fraction(5, 8)),
    (without_replacement, (Fraction(1, 2), Fraction(1, 2), 0), 0, Fraction(1, 2)),
):
    for position in (0, 1):
        assert probability(space, lambda pair: pool[pair[position]] == "b") == Fraction(1, 4)
    mass = tuple(probability(space, lambda pair: sum(pool[i] == "b" for i in pair) == count)
                 for count in range(3))
    assert mass == expected_counts
    counts.append(mass)
    assert probability(space, lambda pair: pair[0] == pair[1]) == duplicate
    assert probability(space, lambda pair: pool[pair[0]] == pool[pair[1]]) == same

tv = sum(abs(Fraction(1, 16) - Fraction(pair in without_replacement, 12))
         for pair in with_replacement) / 2
assert tv == Fraction(1, 4)
assert sum(abs(a - b) for a, b in zip(*counts)) / 2 == Fraction(1, 8)

epochs = list(permutations(range(4)))
assert probability(epochs, lambda epoch: 3 in epoch[:2]) == Fraction(1, 2)
assert probability(epochs, lambda epoch: 3 in epoch[:2] and 3 in epoch[2:]) == 0
assert Fraction(3, 4) ** 4 == Fraction(81, 256)
assert round(1 - exp(-1), 3) == 0.632


def no_repeat(batch_size, records):
    return exp(sum(log1p(-j / records) for j in range(batch_size)))


assert round(1 - no_repeat(1200, 1_000_000), 2) == 0.51
assert round(1 - no_repeat(32_768, 413_000_000), 3) == 0.727
assert round(32_768 * 32_767 / (2 * 413_000_000), 2) == 1.30
assert isclose(1 - no_repeat(3, 10), 0.28)
assert isclose(no_repeat(1000, 50_000), 4.3e-5, rel_tol=0.01)

assert Fraction(2, 3) / 3 == Fraction(2, 9)
assert Fraction(2, len(pool) + 1) == Fraction(2, 5)
assert round(15 / (413 + 15), 3) == 0.035
assert round((Fraction(1, 3) / 15) / (Fraction(2, 3) / 413), 1) == Fraction(138, 10)
assert 32_768 % 3 == 2
mix = Fraction(9, 11)
assert (1 - mix) / 100 == 2 * mix / 900

shards = [("a", "a"), ("b", "b")]
assert probability(shards, lambda pair: pair[0] == "a") == Fraction(1, 2)
assert probability(shards, lambda pair: pair[0] != pair[1]) == 0
assert probability(list(product("ab", repeat=2)), lambda pair: pair[0] != pair[1]) == Fraction(1, 2)
positive = Fraction(1, 4)
assert positive / 4 + Fraction(3, 4) * positive**2 == Fraction(7, 64)
