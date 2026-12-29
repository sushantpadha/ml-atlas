from collections import OrderedDict

def misses(order, capacity):
    cache, count = OrderedDict(), 0
    for word in order:
        if word in cache:
            cache.move_to_end(word)
        else:
            count += 1
            cache[word] = None
            if len(cache) > capacity:
                cache.popitem(last=False)
    return count

n, S, p = 4096, 1024, 8
passes = [i for _ in range(p) for i in range(n)]
blocked = [i for start in range(0, n, S)
           for _ in range(p) for i in range(start, start + S)]
print(sorted(passes) == sorted(blocked))
print(4 * misses(passes, S), 4 * misses(blocked, S))

K, M = 2**10, 2**20
assert sorted(passes) == sorted(blocked)
assert 4 * misses(passes, S) == 128 * K == 8 * 16 * K
assert 4 * misses(blocked, S) == 16 * K
# quiz: 8 KB scratch does not help, 16 KB does
assert 4 * misses(passes, 2 * S) == 128 * K
assert 4 * misses(passes, 4 * S) == 16 * K

# A100 40 GB whitepaper: 108 SMs, 256 KB registers, 192 KB L1, 40 MB L2, 40 GB
sms, threads = 108, 64 * 32
assert threads == 2048
assert 256 * K * sms == 27648 * K == 27 * M
assert round(192 * K * sms / M) == 20
assert 256 * K // threads == 128 and 128 // 4 == 32
assert 192 * K // threads == 96
assert round(40 * M / sms / K) == 379
assert round(40 * M / sms / threads) == 190
assert round(40e9 / sms / 1e6) == 370
assert round(40e9 / sms / threads / 1e3) == 181
# V100 latencies measured by Jia et al.
assert 375 / 4 == 93.75
# quiz: one word more than the scratch space brings back every miss
assert misses(passes, n) == n and misses([i for _ in range(p) for i in range(n + 1)], n) == p * (n + 1)
print("ok")
