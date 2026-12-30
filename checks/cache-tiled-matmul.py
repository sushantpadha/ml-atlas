from collections import OrderedDict

def traffic(accesses, capacity, line=4):
    """words filled and written back by a fully associative LRU cache"""
    cache, fills, backs = OrderedDict(), 0, 0
    for address, write in accesses:
        tag = address // line
        if tag in cache:
            cache.move_to_end(tag)
        else:
            fills += 1
            cache[tag] = False
            if len(cache) > capacity // line:
                backs += cache.popitem(last=False)[1]
        cache[tag] |= write
    backs += sum(cache.values())
    return fills * line, backs * line

def a(i, j, n): return i * n + j
def b_(i, j, n): return n * n + i * n + j
def c(i, j, n): return 2 * n * n + i * n + j

def ijk(n):
    for i in range(n):
        for j in range(n):
            for k in range(n):
                yield a(i, k, n), False
                yield b_(k, j, n), False
            yield c(i, j, n), True

def ikj(n):
    for i in range(n):
        for k in range(n):
            yield a(i, k, n), False
            for j in range(n):
                yield b_(k, j, n), False
                yield c(i, j, n), True

def tiles(n, t):                       # one tile each of A, B and C
    for i0 in range(0, n, t):
        for j0 in range(0, n, t):
            for k0 in range(0, n, t):
                for i in range(i0, i0 + t):
                    for k in range(k0, k0 + t):
                        yield a(i, k, n), False
                        for j in range(j0, j0 + t):
                            yield b_(k, j, n), False
                            yield c(i, j, n), True

n, b = 96, 8
for capacity in (240, 256):            # words; three tiles are 192
    print(capacity, traffic(tiles(n, b), capacity))

def one_tile(n, t):                    # only the tile of B stays
    for j0 in range(0, n, t):
        for k0 in range(0, n, t):
            for i in range(n):
                for j in range(j0, j0 + t):
                    for k in range(k0, k0 + t):
                        yield a(i, k, n), False
                        yield b_(k, j, n), False
                    yield c(i, j, n), True

n, S, L = 96, 256, 4
results = {name: traffic(order, S) for name, order in [
    ("ijk", ijk(n)), ("ikj", ikj(n)),
    ("three tiles, b=8", tiles(n, 8)), ("one tile, b=12", one_tile(n, 12))]}
for name, (read, written) in results.items():
    print(name, read, written)

# ijk: a new line of B at every step, a new line of A every L steps
assert n**3 * (L + 1) <= results["ijk"][0] < n**3 * (L + 1) * 1.02
# ikj: B is read once per i, everything else is small
assert n**3 <= results["ikj"][0] < n**3 * 1.05
# three tiles: 2n^3/b for A and B, n^2 for C in, n^2 for C out
assert results["three tiles, b=8"] == (2 * n**3 // 8 + n * n, n * n)
# 3 b^2 = 192 words is not enough for LRU here: B's old and new tiles overlap
assert traffic(tiles(n, 8), 240)[0] > 1.3 * results["three tiles, b=8"][0]
# one tile: n^3/b each for A and C, n^2 for B; C is written back n/b times
assert results["one tile, b=12"] == (2 * n**3 // 12 + n * n, n**3 // 12)

# numbers on the page: n = 2048 float32, 64-byte lines, a 32 KiB cache
n, S, L, word = 2048, 8192, 16, 4
assert S * word == 32 * 1024
assert n / L * L * word == 8192 and n * L * word == 128 * 1024
assert round(word * n**3 * (L + 1) / 1e9) == 584
assert round(word * n**3 / 1e9) == 34
assert max(t for t in range(L, 200, L) if 3 * t * t <= S) == 48
assert max(t for t in range(L, 200, L) if 4 * t * t <= S) == 32
assert round(word * (2 * n**3 / 32 + n**2) / 1e9, 1) == 2.2
assert round(word * n**2 / 1e9, 3) == 0.017
assert max(t for t in range(L, 200, L) if t * t + 2 * t <= S) == 80
q = (n + 80 - 1) // 80
assert q == 26
assert round(word * (2 * q + 1) * n**2 / 1e9, 2) == 0.89
assert round(word * q * n**2 / 1e9, 2) == 0.44
assert L + 1 == 17 and 32 / 2 == 16
# 32 KiB, 8 ways, 64-byte lines: 64 sets. Rows of B sit n words apart.
sets = 32 * 1024 // (8 * 64)
assert sets == 64
assert {(r * n * word // 64) % sets for r in range(32)} == {0}
assert {(r * 32 * word // 64) % sets for r in range(32)} == set(range(0, 64, 2))
# Smith et al., Corollary 3.8, with M = S words
assert round(word * (2 * n**3 / S**0.5 - n**2 - 2 * S) / 1e9, 2) == 0.74
# a 32 x 32 tile of B at stride n has 64 lines in two sets, 16 ways in all
lines = {(r * n + j) * word // 64 for r in range(32) for j in range(32)}
assert len(lines) == 64 and {t % sets for t in lines} == {0, 1}
# at n = 2000 the first lines of the rows spread over many sets
assert len({r * 2000 * word // 64 % sets for r in range(32)}) == 32
print("ok")
