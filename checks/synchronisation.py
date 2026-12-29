from itertools import product

def orders(steps, first, second):
    """every order of the writes and reads of two threads, with the chosen barriers"""
    code = []
    for k in range(steps):
        code += [("write", k)] + ["barrier"] * first
        code += [("read", k)] + ["barrier"] * second

    def run(pc, shared, ok):
        if pc == (len(code), len(code)):
            yield ok
            return
        if all(p < len(code) and code[p] == "barrier" for p in pc):
            yield from run((pc[0] + 1, pc[1] + 1), shared, ok)
            return
        for i in (0, 1):
            if pc[i] == len(code) or code[pc[i]] == "barrier":
                continue
            op, k = code[pc[i]]
            after = (pc[0] + (i == 0), pc[1] + (i == 1))
            if op == "write":
                new = shared[:i] + (k,) + shared[i+1:]
                yield from run(after, new, ok)
            else:
                yield from run(after, shared, ok and shared[1 - i] == k)

    return list(run((0, 0), (None, None), True))

for first, second in product((0, 1), repeat=2):
    results = orders(2, first, second)
    print(first, second, sum(results), len(results))

# one step and two steps, as quoted in the chapter
count = lambda steps, a, b: (sum(orders(steps, a, b)), len(orders(steps, a, b)))
assert count(1, 0, 0) == (4, 6) and count(1, 1, 0) == (4, 4)
assert count(2, 0, 0) == (16, 70)
assert count(2, 1, 0) == (16, 24)
assert count(2, 0, 1) == (16, 36)
assert count(2, 1, 1) == (16, 16)

# tile loop: 32 * 32 threads form 32 warps of one row each
assert 32 * 32 // 32 == 32
print("ok")
