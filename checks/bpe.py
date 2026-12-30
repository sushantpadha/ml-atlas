from collections import Counter

corpus = {"low": 5, "lowest": 2, "newer": 6, "wider": 3}
words = {tuple(w) + (".",): n for w, n in corpus.items()}

def glue(symbols, pair):
    out, i = [], 0
    while i < len(symbols):
        if tuple(symbols[i:i + 2]) == pair:
            out.append(symbols[i] + symbols[i + 1])
            i += 2
        else:
            out.append(symbols[i])
            i += 1
    return tuple(out)

assert glue(tuple("aaa"), ("a", "a")) == ("aa", "a")

size = lambda: sum(len(w) * n for w, n in words.items())
start = {s for w in words for s in w}
merges, sizes = [], [size()]
order = lambda pair: tuple(p.replace(".", "~") for p in pair)
for _ in range(4):
    pairs = Counter()
    for w, n in words.items():
        for pair in zip(w, w[1:]):
            pairs[pair] += n
    best = min(pairs, key=lambda p: (-pairs[p], order(p)))
    merges.append((best, pairs[best]))
    words = {glue(w, best): n for w, n in words.items()}
    sizes.append(size())
print(merges, sizes)
assert merges == [(("e", "r"), 9), (("er", "."), 9), (("l", "o"), 7), (("lo", "w"), 7)]
assert sizes == [88, 79, 70, 63, 56]
assert len(start) == 11 and len(start | {"".join(p) for p, _ in merges}) == 15

def encode(word):
    symbols = tuple(word) + (".",)
    for pair, _ in merges:
        symbols = glue(symbols, pair)
    return symbols
assert encode("lower") == ("low", "er.")
assert encode("dust") == ("d", "u", "s", "t", ".")

# Applying the same merges in reverse order gives other pieces.
symbols = tuple("lower") + (".",)
for pair, _ in reversed(merges):
    symbols = glue(symbols, pair)
assert symbols == ("lo", "w", "er", ".")

# Prediction prompt: ten copies of west.
pairs = Counter()
for w, n in {**corpus, "west": 10}.items():
    s = tuple(w) + (".",)
    for pair in zip(s, s[1:]):
        pairs[pair] += n
assert pairs[("w", "e")] == 18 and pairs[("s", "t")] == 12 and pairs.most_common(1)[0][0] == ("w", "e")
