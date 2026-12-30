"""Numbers and derivations in book/chapters/expectation.mdx."""

from fractions import Fraction as F
from itertools import permutations, product
from math import exp, isclose, log, prod

assert F(5, 8) * 1 + F(2, 8) * 3 + F(1, 8) * 5 == 2 == F(sum([1, 1, 1, 1, 1, 3, 3, 5]), 8)
assert (64 + 32) / 2 == 48

# St. Petersburg: E N = 2 and the payment capped at 2^40.
assert isclose(sum(n * 0.5**n for n in range(1, 200)), 2)
assert sum(F(min(2**n, 2**40), 2**n) for n in range(1, 41)) + F(2**40, 2**40) == 41
assert round(2**40 / 1e12, 1) == 1.1

# Fixed points of a random permutation.
for n in range(1, 7):
    ps = list(permutations(range(n)))
    assert F(sum(v == i for p in ps for i, v in enumerate(p)), len(ps)) == 1

# Matching ordered pairs in a batch of four.
p = F(3, 4)
em = sum(
    prod(p if t == 0 else 1 - p for t in b)
    * sum(b[i] == b[j] for i in range(4) for j in range(4) if i != j)
    for b in product((0, 1), repeat=4)
)
assert em == F(15, 2) and p**2 + (1 - p) ** 2 == F(5, 8)

# Random number of terms chosen after looking.
assert F(1, 2) * 1 + F(1, 2) * 0 == F(1, 2)

# Jensen figure.
g = lambda x: x * x - 3 * x + 3
assert g(2) == 1 and (g(1) + g(3)) / 2 == 2

# Selection among two classifiers with independent errors.
assert sum(F(min(a, b), 4) for a, b in product((0, 1), repeat=2)) == F(1, 4)


def soft(row):
    total = sum(map(exp, row))
    return [exp(v) / total for v in row]


def batch(B, p=0.75):
    """Yield (probability, concepts, affinity row losses, hard row losses, q)."""
    for b in product((0, 1), repeat=B):
        pr = prod(p if t == 0 else 1 - p for t in b)
        aff, hard, q = [], [], []
        for i in range(B):
            s = soft([log(3) if b[i] == c else 0 for c in b])
            t = soft([log(9) if b[i] == c else 0 for c in b])
            aff.append(-sum(x * log(y) for x, y in zip(t, s)))
            hard.append(-log(s[i]))
            q.append(s[i])
        yield pr, b, aff, hard, q


def mean(B, k, p=0.75):
    return sum(row[0] * sum(row[k]) / B for row in batch(B, p))


table = {1: (0, 0), 2: (0.5823, 0.5411), 3: (0.9533, 0.8942), 4: (1.2246, 1.1554)}
for B, (a, h) in table.items():
    assert round(mean(B, 2), 4) == a and round(mean(B, 3), 4) == h
assert [round(log(B), 4) for B in (2, 3, 4)] == [0.6931, 1.0986, 1.3863]
assert round(-0.9 * log(0.75) - 0.1 * log(0.25), 4) == 0.3975
assert round(log(4 / 3), 4) == 0.2877

for k, expected in ((2, (0.6192, 0.4714)), (3, (0.5918, 0.3890))):
    for concept, pc, value in ((0, 0.75, expected[0]), (1, 0.25, expected[1])):
        cond = sum(pr * row[0] for pr, b, *rows in batch(2) if b[0] == concept
                   for row in [rows[k - 2]]) / pc
        assert round(cond, 4) == value

eq = mean(2, 4)
assert isclose(eq, 19 / 32)
assert round(-log(eq), 4) == 0.5213 and round(mean(2, 3) + log(eq), 4) == 0.0198

# Check yourself.
assert round(mean(2, 3, 0.5), 4) == 0.4904
partner = 0.75 * (1 - 0.25**3) + 0.25 * (1 - 0.75**3)
assert round(partner, 4) == 0.8828 and round(4 * partner, 2) == 3.53
assert isclose(0.01 * 0.5, 0.005)
print("expectation ok")
