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

# Contiguous room for exactly the used tokens, for comparison.
assert budget // (used * per_token) == 218
assert block * per_token == 2 * 2**20 and budget // (block * per_token) == 4096
assert blocks * block * per_token == 38 * 2**20

# A prompt that ends inside a block: 1608 tokens, ten answers of 160.
span, full = math.ceil((1608 + 160) / block), 1608 // block
pool = Pool(2000)
prompt = [pool.take() for _ in range(math.ceil(1608 / block))]
tables = [[pool.share(x) for x in prompt] for _ in range(10)]
for x in prompt: pool.drop(x)                          # the prompt's own table is released
copies = 0
for t in tables:
    before = t[full]
    pool.write(t, full)
    copies += t[full] != before
    t += [pool.take() for _ in range(span - len(t))]
print("span", span, "blocks", len(pool.count), "copies", copies, "apart", 10 * span)
assert (span, len(pool.count), copies, 10 * span) == (111, 210, 9, 1110)

# Mean waste of 215 sequences for two block sizes, in GiB.
lost = {s: 215 * (s - 1) / 2 * per_token / 2**30 for s in (16, 256)}
print("waste in GiB", lost)
assert round(lost[16], 1) == 0.2 and round(lost[256], 1) == 3.3

assert round(100_000 * per_token / 2**30) == 12
shared_blocks = 2000 // block
assert shared_blocks == 125 and shared_blocks * block * per_token == 250 * 2**20
assert round(500 * 250 / 1024) == 122
