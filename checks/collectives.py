import torch

def ring(vectors, log=None):
    """all-reduce on a ring, one piece per GPU, returns results and numbers sent per GPU"""
    n = len(vectors)
    state = [list(v.clone().chunk(n)) for v in vectors]
    sent = [0] * n
    def step(offset, combine):
        moves = [((g + 1) % n, (g - offset) % n, state[g][(g - offset) % n].clone()) for g in range(n)]
        for g, (to, piece, data) in enumerate(moves):
            sent[g] += data.numel()
            state[to][piece] = state[to][piece] + data if combine else data
        if log is not None:
            log.append([torch.cat(s).tolist() for s in state])
    for t in range(n - 1):
        step(t, True)
    owned = [state[g][(g + 1) % n].clone() for g in range(n)]
    for t in range(n - 1):
        step(t - 1, False)
    return [torch.cat(s) for s in state], sent, owned

v = [torch.tensor([1., 2, 3]), torch.tensor([10., 20, 30]), torch.tensor([100., 200, 300])]
log = []
result, sent, owned = ring(v, log)
want = [
    [[1, 2, 303], [11, 20, 30], [100, 220, 300]],
    [[1, 222, 303], [11, 20, 333], [111, 220, 300]],
    [[111, 222, 303], [11, 222, 333], [111, 220, 333]],
    [[111, 222, 333], [111, 222, 333], [111, 222, 333]]]
assert log == want
torch.manual_seed(0)
for n in (2, 4, 8):
    v = list(torch.randint(-9, 9, (n, 8 * n)).double())
    result, sent, owned = ring(v)
    assert all(torch.equal(r, sum(v)) for r in result)
    assert all(s == 2 * (n - 1) * 8 * n / n for s in sent)
    assert all(torch.equal(o, sum(v).chunk(n)[(g + 1) % n]) for g, o in enumerate(owned))
assert round(2 * 14e9 / 450e9 * 7 / 8 * 1e3) == 54

# the backward pass of an all-gather is a reduce-scatter
pieces = [torch.randn(3, dtype=torch.double, requires_grad=True) for _ in range(4)]
weights = torch.randn(4, 12, dtype=torch.double)
sum((w * torch.cat(pieces)).sum() for w in weights).backward()   # every GPU uses the whole vector
for p, s in zip(pieces, weights.sum(0).chunk(4)):
    torch.testing.assert_close(p.grad, s)
# a very short vector on 8 GPUs, 5 us start-up: ring steps against a reduce and broadcast tree
assert round(2 * (8 - 1) * 5e-6 * 1e6) == 70 and round(2 * 3 * 5e-6 * 1e6) == 30
print("ok")
