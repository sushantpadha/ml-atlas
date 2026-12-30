import torch

def waves(n, d):
    position = torch.arange(n, dtype=torch.double)[:, None]
    rate = 10000 ** (-torch.arange(0, d, 2, dtype=torch.double) / d)
    table = torch.empty(n, d, dtype=torch.double)
    table[:, 0::2] = torch.sin(position * rate)
    table[:, 1::2] = torch.cos(position * rate)
    return table

P = waves(50, 64)
S = P @ P.T
print(S[10, 13].item(), S[30, 33].item())

assert torch.allclose(S.diagonal(), torch.full((50,), 32., dtype=torch.double))
for k in range(1, 20):
    assert torch.allclose(S.diagonal(k), S[0, k].expand(50 - k))
rate = 10000 ** (-torch.arange(0, 64, 2, dtype=torch.double) / 64)
assert torch.allclose(S[7, 12], torch.cos(5 * rate).sum())
small = waves(5, 4)
assert round((small[1] @ small[2]).item(), 4) == 1.5403
print("small table", small[:3].numpy().round(3).tolist())
assert small[1].numpy().round(3).tolist() == [0.841, 0.54, 0.01, 1.0]

# A fixed linear map moves every position forward by k.
k = 3
M = torch.zeros(64, 64, dtype=torch.double)
for i, w in enumerate(rate):
    c, s = torch.cos(k * w), torch.sin(k * w)
    M[2*i:2*i+2, 2*i:2*i+2] = torch.tensor([[c, -s], [s, c]])
torch.testing.assert_close(P[:-k] @ M, P[k:])

# Dog bites man and man bites dog.
words = {"dog": [1., 0.], "bites": [1., 1.], "man": [0., 1.]}
def read(order, extra=None, causal=False):
    x = torch.tensor([words[w] for w in order])
    if extra is not None:
        x = x + extra
    s = x @ x.T
    if causal:
        s = s.masked_fill(~torch.ones(3, 3, dtype=torch.bool).tril(), -torch.inf)
    return (s.softmax(-1) @ x)[order.index("dog")]
r = lambda t: [round(v, 2) for v in t.tolist()]
a, b = ["dog", "bites", "man"], ["man", "bites", "dog"]
print("no positions", r(read(a)), r(read(b)))
torch.testing.assert_close(read(a), read(b))
assert r(read(a)) == [0.84, 0.58]
p = torch.tensor([[0., 0.], [0.5, 0.], [1., 0.]])
print("with positions", r(read(a, p)), r(read(b, p)))
assert r(read(a, p)) == [1.23, 0.73] and r(read(b, p)) == [1.84, 0.28]
assert not torch.allclose(read(a, causal=True), read(b, causal=True))

assert 1024 * 768 == 786_432 and 197 * 768 == 151_296
for anchor in (10, 30):
    line = "M" + "L".join(f"{30 + 6.8 * q:.0f} {170 - 4.4 * S[anchor, q].item():.0f}" for q in range(50))
    assert line in open("book/chapters/positions.mdx").read(), line

# Same row everywhere leaves the ambiguity in place.
same = torch.tensor([[0.3, -0.2]]).expand(3, 2)
torch.testing.assert_close(read(a, same), read(b, same))
assert round(2 * torch.pi * 10000 ** (510 / 512)) == 60611

# One causal layer gives the last row of "dog bites man" and "bites dog man" the same value.
c, e = ["dog", "bites", "man"], ["bites", "dog", "man"]
def rows(X, layers):
    for _ in range(layers):
        X = (X @ X.T).masked_fill(~torch.ones(3, 3, dtype=torch.bool).tril(), -torch.inf).softmax(-1) @ X
    return X
C, F = (torch.tensor([words[w] for w in s]) for s in (c, e))
torch.testing.assert_close(rows(C, 1)[-1], rows(F, 1)[-1])
assert not torch.allclose(rows(C, 2)[-1], rows(F, 2)[-1], atol=1e-3)
assert [round(v, 2) for v in rows(torch.tensor([words[w] for w in b]), 1)[-1].tolist()] == [0.84, 0.58]
