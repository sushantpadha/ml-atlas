assert 17 * 20 == 340 and 17 * 4 == 68 and 340 + 68 == 408 == 17 * 24

chains = [(0.5, 0.9), (0.3, 0.2), (0.2, 0.6)]          # chance of the chain, chance of the right answer after it
right = sum(z * a for z, a in chains)
print("right answer over all chains", right)
assert abs(sum(z for z, _ in chains) - 1) < 1e-12 and round(right, 2) == 0.63

layers = 32
print("layers in a row", layers, layers * 50)
assert layers * 50 == 1600
print("ten steps", {q: round(q**10, 2) for q in (0.95, 0.99)})
assert round(0.95**10, 2) == 0.60 and round(0.99**10, 2) == 0.90

# Parity of a bit string: one running bit after each symbol gives the answer.
bits = [1, 0, 1, 1, 0, 1]
state, trace = 0, []
for b in bits:
    state ^= b; trace.append(state)
print(trace)
assert state == sum(bits) % 2 == 0
assert round(56.9 - 17.9) == 39 and 46.9 - 15.6 > 31 and 4.1 < 4.9

assert round(0.95**5, 2) == 0.77

# Longest chain of layers from the question to the answer. A layer reads the layer below at the same
# or an earlier position; only a token the model chooses links the top of one position to the bottom of the next.
def depth(L, n, chosen):
    top = 0
    for _ in range(n + 1):                  # the question's last position, then n written positions
        start = top if chosen else 0        # longest path carried by the input token
        top = max(start + L, top if not chosen else 0)
    return top
assert depth(32, 50, True) == 32 * 51 == 32 + 1600 and depth(32, 50, False) == 32
