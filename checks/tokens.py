import torch

def patchify(image, p):
    b, c, h, w = image.shape
    x = image.reshape(b, c, h // p, p, w // p, p)
    x = x.permute(0, 2, 4, 1, 3, 5)
    return x.reshape(b, h * w // p**2, c * p * p)

image = torch.arange(16).reshape(1, 1, 4, 4)
print(patchify(image, 2)[0])
print(image.reshape(1, 4, 4)[0])

assert patchify(image, 2)[0].tolist() == [[0,1,4,5],[2,3,6,7],[8,9,12,13],[10,11,14,15]]
assert image.reshape(1, 4, 4).shape == patchify(image, 2).shape
for r in range(4):
    for c in range(4):
        n = (r // 2) * (4 // 2) + c // 2
        assert image[0, 0, r, c] in patchify(image, 2)[0, n]

sentence = "the ferry left the pier"
pieces = ["the", "left", "pier", "ferr", "ies", "y"] + sorted(set(sentence) - {" "})
def cut(word):
    out = []
    while word:
        match = max((p for p in pieces if word.startswith(p)), key=len)
        out.append(match)
        word = word[len(match):]
    return out
counts = [len(sentence), len(sentence.split()), sum(len(cut(w)) for w in sentence.split())]
print("characters, words, pieces", counts)
assert counts == [23, 5, 6] and [n * n for n in counts] == [529, 25, 36]
assert round(529 / 25) == 21
assert cut("ferry") == ["ferr", "y"] and cut("ferries") == ["ferr", "ies"]
vocabulary = {"the": 0, "ferry": 1, "left": 2, "pier": 3}
assert [vocabulary[w] for w in sentence.split()] == [0, 1, 2, 0, 3]

assert 224**2 == 50176 and round(224**4 / 1e9, 1) == 2.5
assert (224 // 16) ** 2 == 196 and 16 * 16 * 3 == 768
assert patchify(torch.zeros(2, 3, 224, 224), 16).shape == (2, 196, 768)
assert (224 // 8) ** 2 == 4 * 196 and (224 // 8) ** 4 == 16 * 196**2
assert (384 // 16) ** 2 == 576 and 576**2 == 331776 and 196**2 == 38416
assert round(331776 / 38416, 1) == 8.6

# Renumbering the ids and moving the table rows together changes nothing.
table, ids = torch.randn(4, 3), torch.tensor([0, 1, 2, 0, 3])
new = torch.tensor([2, 0, 3, 1])
moved = torch.empty_like(table)
moved[new] = table
assert torch.equal(moved[new[ids]], table[ids])

# Video exercise: patches per frame against blocks of two frames.
assert 16 * 196 == 3136 and 8 * 196 == 1568 and (3136 / 1568) ** 2 == 4
