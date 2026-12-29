jobs = [("A", 2), ("B", 6), ("C", 3), ("D", 1)]

def fixed(jobs, slots):
    now, done = 0, {}
    for i in range(0, len(jobs), slots):
        group = jobs[i:i + slots]; now += max(n for _, n in group)
        for name, _ in group: done[name] = now
    return now, done

def continuous(jobs, slots):
    waiting, running, now, done = list(jobs), {}, 0, {}
    while waiting or running:
        while waiting and len(running) < slots:
            name, n = waiting.pop(0); running[name] = n
        now += 1
        for name in list(running):
            running[name] -= 1
            if not running[name]: done[name] = now; del running[name]
    return now, done

work = sum(n for _, n in jobs)
for f in (fixed, continuous):
    end, done = f(jobs, 2)
    print(f.__name__, end, done, "slots used", round(work / (2 * end), 2), "mean finish", sum(done.values()) / 4)
assert fixed(jobs, 2) == (9, {"A": 6, "B": 6, "C": 9, "D": 9})
assert continuous(jobs, 2) == (6, {"A": 2, "C": 5, "D": 6, "B": 6})
assert round(work / 18, 2) == 0.67 and work / 12 == 1
assert sum(fixed(jobs, 2)[1].values()) / 4 == 7.5 and sum(continuous(jobs, 2)[1].values()) / 4 == 4.75

# One long answer among 31 short ones.
lengths = [1000] + [50] * 31
use = sum(lengths) / (32 * max(lengths))
print("slots used with one long answer", use)
assert round(use, 2) == 0.08

# A long prompt in one piece, or in chunks beside the running answers.
per_token = 0.0146e-3
print("stall for 30000 prompt tokens, s", 30000 * per_token, "chunks of 512", 30000 / 512, "each ms", 512 * per_token * 1e3)
assert round(30000 * per_token, 2) == 0.44 and round(512 * per_token * 1e3, 1) == 7.5

# A step holds 64 decoding tokens, with and without a 512-token chunk of a new prompt.
P, band, cache = 7.24e9, 3.35e12, 131072
step = lambda chunk: max((64 + chunk) * per_token, (2 * P + (64 * 1000 + chunk) * cache) / band)
print("step ms without and with chunk", step(0) * 1e3, step(512) * 1e3)
assert round(step(0) * 1e3, 1) == 6.8 and round(step(512) * 1e3, 1) == 8.4

# Schedule bounds on random queues, in the model with unit steps and no prefill.
import random
rng = random.Random(0)
for _ in range(3000):
    b, n = rng.randint(1, 5), rng.randint(1, 14)
    q = [(i, rng.randint(1, 12)) for i in range(n)]
    ends, late = continuous(q, b)[1], fixed(q, b)[1]
    assert all(ends[i] <= late[i] for i, _ in q)
    total, longest = sum(l for _, l in q), max(l for _, l in q)
    assert continuous(q, b)[0] <= total / b + (1 - 1 / b) * longest + 1e-9

# The two extreme queues.
for b in (2, 4, 7):
    short = [(i, 1) for i in range(b * (b - 1))]
    assert continuous(short + [("long", b)], b)[0] == 2 * b - 1
    assert continuous([("long", b)] + short, b)[0] == b
    l = 1000
    mixed = [((g, i), l if i == 0 else 1) for g in range(b) for i in range(b)]
    assert fixed(mixed, b)[0] == b * l
    best = sorted(mixed, key=lambda job: -job[1])
    assert continuous(best, b)[0] <= l + b - 1

# Reserving the maximum length, against what a 500-token request uses.
assert 8192 * 131072 == 2**30 and round(500 / 8192, 2) == 0.06
