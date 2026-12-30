C = 1979e12 / 2
rows = [(3350, .3, 295), (450, 2.2, 2200), (64, 16, 15000), (50, 20, 20000)]
for rate, ms, price in rows:
    t = 1e9 / (rate * 1e9) * 1e3
    assert abs(t - ms) / ms < .03 and abs(C / (rate * 1e9) - price) / price < .04
    print(rate, round(t, 2), round(C / (rate * 1e9)))
assert 900 / 2 == 450 and 128 / 2 == 64 and 8 * 400 / 8 == 400 and 400 / 8 == 50

def time(V, L=5e-6, W=450e9):
    return L + V / W
half = 5e-6 * 450e9
assert half == 2.25e6 and abs(half / time(half) / 450e9 - .5) < 1e-12
seen = 1e5 / time(1e5) / 1e9
assert round(seen) == 19 and round(seen / 450 * 100) == 4
# packing 1000 tensors of 10 KB
apart, packed = 1000 * time(1e4), time(1e7)
print("apart and packed, microseconds", apart * 1e6, packed * 1e6)
assert apart > 100 * packed
assert 1e9 / 16e9 * 1e3 == 62.5
assert 2e9 / 50e9 == .04 and 2e9 / 400e9 == .005
hop = 7 / 8 * 2e9 / 450e9
assert round(hop * 1e3, 1) == 3.9 and round((2 * hop + .005) * 1e3) == 13
assert round(58e6 / time(58e6) / 450e9 * 100) == 96
assert 3e9 * 4 == 12e9
print("ok")
