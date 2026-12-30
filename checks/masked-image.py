"""Recompute the numbers of the masked-image chapter. Standard library only."""
import random
from math import comb


def macs(n, d, layers):
    # 12 d^2 per token for projections and MLP, 2 n d per token for attention.
    return layers * (12 * n * d * d + 2 * n * n * d)


print("visible", 196 - 147, "pair ratio", (196 / 49) ** 2, "target size", 16 * 16 * 3)
enc_all, enc_vis, dec = macs(197, 1024, 24), macs(50, 1024, 24), macs(197, 512, 8)
print("encoder all", f"{enc_all/1e9:.2f}G", "visible", f"{enc_vis/1e9:.2f}G", "decoder", f"{dec/1e9:.2f}G")
print("encoder ratio", round(enc_all / enc_vis, 3), "total ratio", round((enc_all + dec) / (enc_vis + dec), 3), "decoder/encoder per token", round(dec / enc_all, 4))
for ratio, hidden in ((.15, 29), (.4, 78), (.6, 118), (.75, 147), (.9, 176)):
    print(ratio, hidden, "all 4 neighbours hidden", round(comb(hidden - 1, 4) / comb(195, 4), 5), "all 8", round(comb(hidden - 1, 8) / comb(195, 8), 5))
# Values +1 and -1 equally likely given the visible part.
for guess in (0, 1):
    print("guess", guess, "mse", ((1 - guess) ** 2 + (-1 - guess) ** 2) / 2)
# Exchange one bit per patch: agreement q between hidden and visible bits.
for q in (.5, .75, .9, 1):
    m = 2 * q - 1
    print("agreement", q, "best prediction", round(m, 3), "best mse", round(1 - m * m, 4))
# Masked and full averaging of the same errors.
print("mean over masked", .8, "over all if visible error 0", .8 * 147 / 196)

# Only patch 2 is visible. The inverse permutation restores the original grid.
order = [2, 0, 3, 1]
restore = sorted(range(4), key=order.__getitem__)
shuffled = ["h2", "m", "m", "m"]
assert restore == [1, 3, 0, 2]
assert [shuffled[i] for i in restore] == ["m", "m", "h2", "m"]
errors = [1, -2, 100, 2]
assert sum(errors[i]**2 for i in order[1:]) / 3 == 3
assert sum(e**2 for e in errors) / 4 == 2502.25
assert 147 * 768 == 112896 and 147 * 8192 == 1204224
assert 2 * 3 * (3 * 2 - 4) == 12

# At a corner two neighbours suffice. Interior sites have four.
p_isolated = sum(count * comb(146, j) / comb(195, j)
                 for count, j in [(144, 4), (48, 3), (4, 2)]) / 196
assert round(p_isolated, 4) == .3421
print("whole grid, hidden and no side neighbour given hidden", p_isolated)

# U predicts magnitude without moving the conditional mean.
conditional = [[-(1 + u), 1 + u] for u in (0, 1)]
assert all(sum(ys) == 0 for ys in conditional)
assert sum(y*y for ys in conditional for y in ys) / 4 == 2.5

# Further numbers printed in the chapter.
assert round(enc_all / 1e9, 1) == 61.4 and round(enc_vis / 1e9, 1) == 15.2 and round(dec / 1e9, 1) == 5.3
assert round((enc_all + dec) / (enc_vis + dec), 1) == 3.3 and round(enc_all / enc_vis) == 4
table = [(29, .0004, 0.0), (78, .023, .0005), (118, .127, .015), (147, .311, .094), (176, .646, .414)]
for hidden, four, eight in table:
    assert round(comb(hidden - 1, 4) / comb(195, 4), 4 if hidden == 29 else 3) == four
    digits = 4 if hidden in (29, 78) else 3
    assert round(comb(hidden - 1, 8) / comb(195, 8), digits) == eight
assert round(147 * p_isolated / (147 / 196) * .75) == 50

# The grid figure: one draw of 49 visible patches.
random.seed(0)
visible = set(random.sample(range(196), 49))
def neighbours(i):
    r, c = divmod(i, 14)
    return [14 * (r + a) + c + b for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))
            if 0 <= r + a < 14 and 0 <= c + b < 14]
isolated = [i for i in range(196) if i not in visible and visible.isdisjoint(neighbours(i))]
assert len(isolated) == 58
