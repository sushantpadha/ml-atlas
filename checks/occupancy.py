from math import isclose

L = 375 / 1.38e9
B, sms = 900e9, 80
assert round(L * 1e9) == 272
flight = B * L
assert round(flight / 1e3) == 245
assert round(flight / sms / 1e3, 1) == 3.1
need = flight / sms / 128
assert round(need) == 24
assert 64 * 1024 == 65536 == 256 * 1024 // 4

def resident(regs, block_warps=8, shared=0, total=96 * 1024):
    by_warps = 64 // block_warps
    by_registers = 65536 // (32 * regs * block_warps)
    by_shared = total // shared if shared else float("inf")
    return block_warps * min(by_warps, by_registers, by_shared, 32)

for r, w, occ, share in [(32, 64, 100, 100), (64, 32, 50, 100), (128, 16, 25, 67), (192, 8, 12.5, 33)]:
    assert resident(r) == w and w / 64 * 100 == occ
    print(r, w, occ, min(1, w / need))
    assert round(min(1, w / need) * 100) == share
assert resident(32, 8, 32 * 1024) == 24
assert resident(32, 8, 33 * 1024) == 16
assert isclose(flight / sms / 512, need / 4) and round(need / 4) == 6
assert 4 * 4 == 16

# a small simulation of Little's law: each warp waits `latency` steps per load,
# the memory accepts one load per step
def served(warps, latency, steps=20000):
    ready = [0] * warps
    done = 0
    for t in range(steps):
        for i in range(warps):
            if ready[i] <= t:
                ready[i] = t + latency
                done += 1
                break
    return done / steps
for w in (1, 6, 12, 24, 40):
    assert abs(served(w, 24) - min(1, w / 24)) < .01
print("ok")
