import math

reserve, used, block = 2048, 300, 16
blocks = math.ceil(used / block)
print("blocks", blocks, "slots", blocks * block, "wasted", blocks * block - used, "against", reserve - used)
assert (blocks, blocks * block - used, reserve - used) == (19, 4, 1748)
assert round(used / reserve * 100) == 15 and round(used / (blocks * block) * 100) == 99

per_token = 131072
budget = 8 * 2**30
print("requests in 8 GiB", budget // (reserve * per_token), budget // (blocks * block * per_token))
assert (budget // (reserve * per_token), budget // (blocks * block * per_token)) == (32, 215)

class Pool:
    def __init__(self, n): self.free, self.count = list(range(n))[::-1], {}
    def take(self): b = self.free.pop(); self.count[b] = 1; return b
    def share(self, b): self.count[b] += 1; return b
    def drop(self, b):
        self.count[b] -= 1
        if not self.count[b]: del self.count[b]; self.free.append(b)
    def write(self, table, i):
        b = table[i]
        if self.count[b] > 1: self.count[b] -= 1; table[i] = self.take()      # copy on write

pool = Pool(8)
a = [pool.take() for _ in range(3)]                    # one prompt in three blocks, the last one half full
b = [pool.share(x) for x in a]                         # a second answer to the same prompt
pool.write(b, 2)
print("tables", a, b, "blocks in use", len(pool.count))
assert a[:2] == b[:2] and a[2] != b[2] and len(pool.count) == 4
for x in a: pool.drop(x)
assert len(pool.count) == 3
for x in b: pool.drop(x)
assert len(pool.free) == 8

# Ten samples of one 1600 token prompt, each with 160 tokens of its own.
apart, shared = 10 * (100 + 10), 100 + 10 * 10
print("blocks apart and shared", apart, shared)
assert (apart, shared) == (1100, 200)
waste = sum(-n % block for n in range(1, 1601)) / 1600
assert waste == 7.5
