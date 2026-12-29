from fractions import Fraction
from itertools import combinations

def moves(state):
    for i, j in combinations(range(len(state)), 2):
        a, b = state[i], state[j]; rest = [state[k] for k in range(len(state)) if k not in (i, j)]
        out = {a + b, a - b, b - a, a * b}
        if b: out.add(a / b)
        if a: out.add(b / a)
        for v in out: yield (a, b, v), tuple(sorted(rest + [v]))

def solvable(state, memo={}):
    if len(state) == 1: return state[0] == 24
    if state not in memo: memo[state] = any(solvable(s) for _, s in moves(state))
    return memo[state]

F = lambda *v: tuple(sorted(map(Fraction, v)))
start = F(4, 9, 10, 13)
first = {s for _, s in moves(start)}
print("first moves", len(first), "that can still reach 24", sum(map(solvable, first)))
assert (13 - 9) * (10 - 4) == 24 and solvable(start)
assert solvable(F(6, 9, 13)) and solvable(F(4, 6)) and not solvable(F(4, 9, 23)) and not solvable(F(4, 9, 130))
assert (len(first), sum(map(solvable, first))) == (36, 7)

chain = 0.2**3
beam = (1 - 0.8**10) ** 3
whole = 1 - (1 - chain) ** 10
print("one chain", chain, "ten chains", whole, "ten tries per step", beam)
assert round(chain, 3) == 0.008 and round(whole, 2) == 0.08 and round(beam, 2) == 0.71

# A judge that passes a bad step one time in ten, with ten tries per step and one kept.
ok = 0.2 / (0.2 + 0.8 * 0.1)
imperfect = ((1 - (1 - 0.28) ** 10) * ok) ** 3
print("with an imperfect judge", ok, imperfect)
assert round(ok, 2) == 0.71 and round(imperfect, 2) == 0.33

# The imperfect judge in closed form, its ceiling, and the exercise with a rarer good step.
def judged(g, beta, b, k):
    return ((1 - ((1 - g) * (1 - beta)) ** b) * g / (g + (1 - g) * beta)) ** k
assert round(judged(0.2, 0.1, 10, 3), 3) == round(imperfect, 3)
ceiling = (0.2 / 0.28) ** 3
print("ceiling", ceiling)
assert round(ceiling, 2) == 0.36 and judged(0.2, 0.1, 1000, 3) <= ceiling + 1e-12
q = 0.05 / (0.05 + 0.95 * 0.02)
assert round(q, 2) == 0.72 and round(q**10, 2) == 0.04

# A good row puts a good entry in every column: check all 2x3 grids.
from itertools import product
for cells in product((0, 1), repeat=6):
    grid = (cells[:3], cells[3:])
    if any(all(row) for row in grid):
        assert all(any(column) for column in zip(*grid))
