def packets(address):
    return len({address(k) // 32 for k in range(32)})

rows = {"neighbours": (lambda k: 4 * k, 4, 100), "shifted": (lambda k: 4 * (k + 1), 5, 80),
        "stride 2": (lambda k: 8 * k, 8, 50), "stride 8": (lambda k: 32 * k, 32, 12.5),
        "struct of 4": (lambda k: 16 * k, 16, 25), "stride 100": (lambda k: 400 * k, 32, 12.5)}
for name, (f, p, used) in rows.items():
    assert packets(f) == p and 128 / (32 * p) * 100 == used, name
    print(name, p, used)
for s in range(1, 9):
    assert packets(lambda k: 4 * s * k) == 4 * s
assert packets(lambda k: 0) == 1
assert packets(lambda k: 32 * (k // 2)) == 16
assert 4 * len({0 for _ in range(32)}) / 32 == 1 / 8
assert 4 / 5 == 0.8
assert packets(lambda k: 4 * ((k * 7) % 32)) == 4
assert 32 * 32 == 1024 and round(1555 / 8) == 194
# float16 with stride two
assert packets(lambda k: 2 * 2 * k) == 4 and 32 * 2 / (4 * 32) == .5
# offsets that are multiples of 8 floats stay aligned
assert [packets(lambda k: 4 * (k + o)) for o in range(9)] == [4] + [5] * 7 + [4]
# figure geometry: 48 units per packet, 6 per float
assert 48 / 8 == 6 and 6 + 32 * 6 == 198 and 4 * 48 == 192
print("ok")
