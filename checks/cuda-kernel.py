"""Index arithmetic and numbers in book/chapters/cuda-kernel.mdx. CPU only."""
import random

def launch(n, T, G):
    visits = [0] * max(n, G * T)
    blocks = list(range(G))
    random.shuffle(blocks)
    for b in blocks:
        for t in range(T):
            i = b * T + t
            if i < n:
                visits[i] += 1
    return visits[:n]

print(set(launch(1000, 256, 4)), sum(launch(1000, 256, 3)))

blocks = lambda n, T: n // T + (n % T != 0)
for T in (1, 7, 32, 256):
    for n in range(1, 700):
        G = blocks(n, T)
        assert G == (n + T - 1) // T and 0 <= G * T - n < T
        assert launch(n, T, G) == [1] * n
assert blocks(1000, 256) == 4 and 4 * 256 - 1000 == 24
assert sum(launch(1000, 256, 3)) == 768
last_warp = range(4 * 256 - 32, 4 * 256)
assert last_warp[0] == 992 and sum(i < 1000 for i in last_warp) == 8
assert blocks(10**6, 256) == 3907 and 3907 * 256 == 1_000_192

# grid stride: P = 512 threads, each element has one owner
owners = [list(range(i0, 1000, 512)) for i0 in range(512)]
assert sorted(sum(owners, [])) == list(range(1000))
assert owners[0] == [0, 512] and owners[511] == [511]
print("ok")
