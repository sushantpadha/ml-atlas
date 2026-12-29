"""Numbers for the contamination chapter."""

import re

c, m, s = 0.3, 0.95, 0.6
seen = c * m + (1 - c) * s
print("reported", seen, "gap", seen - s)
assert round(seen, 3) == 0.705

# Three unknowns, one reported score. Other mixtures give the same number.
other = 0.5 * 0.91 + 0.5 * 0.5
assert round(other, 3) == round(seen, 3)

assert round(seen - s, 3) == round(c * (m - s), 3) == 0.105

# Overlap of ten-word pieces finds copies and misses a paraphrase.
test = "a farmer has 17 sheep and buys 5 more sheep at the market before he sells 8 of them how many sheep are left"
copy = "homework 12 " + test + " answer 14"
para = "14 sheep remain when a shepherd who owned 17 of them purchases another 5 at the fair and later gives away 8 for money"
same = "a farmer has 40 goats and buys 5 more goats at the market before he sells 9 of them how many goats are left"


def grams(text, n=10):
    w = re.findall(r"\w+", text.lower())
    return {" ".join(w[i : i + n]) for i in range(len(w) - n + 1)}


hit = lambda a, b, n=10: len(grams(a, n) & grams(b, n)) / len(grams(a, n))
print("copy", hit(test, copy), "paraphrase", hit(test, para), "same template", hit(test, same), hit(test, same, 3))
assert hit(test, copy) == 1 and hit(test, para) == 0 and hit(test, same) == 0
assert len(test.split()) == 24 and len(grams(test)) == 15
print("three words", hit(test, para, 3), hit(test, same, 3))
assert round(hit(test, same, 3), 2) == 0.41 and hit(test, para, 3) == 0

# A fresh test of the same difficulty shows the gap.
import math

se = math.sqrt(0.705 * 0.295 / 1000 + 0.6 * 0.4 / 1000)
print("gap in standard errors", 0.105 / se)
assert round(0.105 / se, 1) == 5.0
