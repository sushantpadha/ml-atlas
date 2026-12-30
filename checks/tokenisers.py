import math

pieces = {"ferr": 0.05, "ies": 0.04, "fer": 0.03, "ries": 0.02, "ferri": 0.001, "es": 0.05}

def cut(word):
    best, back = [0.0], [0]
    for t in range(1, len(word) + 1):
        options = [(best[s] - math.log(pieces[word[s:t]]), s) for s in range(t)
                   if word[s:t] in pieces and best[s] < math.inf]
        cost, start = min(options, default=(math.inf, 0))
        best.append(cost)
        back.append(start)
    out, t = [], len(word)
    while t:
        out.append(word[back[t]:t])
        t = back[t]
    return out[::-1], best[-1]

print(cut("ferries"))
assert cut("ferries")[0] == ["ferr", "ies"] and round(cut("ferries")[1], 2) == 6.21
cost = lambda *u: round(-math.log(math.prod(pieces[p] for p in u)), 2)
assert [cost("ferr", "ies"), cost("fer", "ries"), cost("ferri", "es")] == [6.21, 7.42, 9.9]
assert math.isclose(0.05 * 0.04, 0.002) and math.isclose(0.03 * 0.02, 0.0006) and math.isclose(0.001 * 0.05, 0.00005)

def greedy(word):
    out = []
    while word:
        p = max((p for p in pieces if word.startswith(p)), key=len)
        out.append(p)
        word = word[len(p):]
    return out
assert greedy("ferries") == ["ferri", "es"]

text = "left  the pier"
assert " ".join(text.split()) != text
mark = "\u2581"
assert text.replace(" ", mark).replace(mark, " ") == text
assert len("\u0928".encode()) == 3 and len("n".encode()) == 1
assert round((50257 - 32000) * 4096 / 1e6) == 75
assert round(1.3**2, 2) == 1.69 and "ferry".count("r") == 2

pieces = {"a": 0.5, "aa": 0.2}
assert cut("aaaa")[0] == ["a"] * 4 and greedy("aaaa") == ["aa", "aa"]
assert math.isclose(0.2 / 0.5**2, 0.8) and math.isclose(0.2**2, 0.04) and 0.5**4 == 0.0625
