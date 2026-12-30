import torch

graphs = []
def spy(graph, inputs):
    calls = [n for n in graph.graph.nodes if n.op in ("call_function", "call_method")]
    graphs.append(len(calls))
    return graph.forward

def smooth(x):
    return x.sin().add(1).sqrt()

def branchy(x):
    y = x * 2
    if y.sum() > 0:
        y = y + 1
    return y.relu()

x = torch.ones(8)
torch.compile(smooth, backend=spy)(x)
print("smooth", graphs)
graphs.clear()
torch.compile(branchy, backend=spy)(x)
print("branchy", graphs)

assert len(graphs) == 2
def straight(x):
    y = x * 2
    return torch.where(y.sum() > 0, y + 1, y).relu()
for value in (torch.ones(8), -torch.ones(8)):
    graphs.clear(); torch.compiler.reset()
    torch.testing.assert_close(torch.compile(straight, backend=spy)(value), branchy(value))
    assert len(graphs) == 1
def noisy(x):
    y = x * 2
    print(end="")
    return y + 1
graphs.clear(); torch.compile(noisy, backend=spy)(x); assert len(graphs) == 2

def recordings(**options):
    torch.compiler.reset(); graphs.clear()
    f, counts = torch.compile(smooth, backend=spy, **options), []
    for n in (8, 9, 10, 11):
        f(torch.ones(n)); counts.append(len(graphs))
    return counts
assert recordings() == [1, 2, 2, 2]               # the second length opens the dimension
assert recordings(dynamic=False) == [1, 2, 3, 4]
# traffic: k operations alone move 2kn words, fused 2n
assert 2 * 3 == 6 and 40 / .020 == 2000
assert round(1 / 280e3 * 1e6, 1) == 3.6
# Ansel et al. Table 3, TorchInductor on A100: the abstract's means are over these six
from statistics import geometric_mean
assert round(geometric_mean([2.73, 1.47, 2.48, 2.59, 1.91, 2.77]), 2) == 2.27
assert round(geometric_mean([1.38, 1.24, 1.38, 1.50, 1.45, 1.50]), 2) == 1.41
# size at which moving 8n bytes on an A100 40 GB takes one 3.6 us dispatch
assert round(3.6e-6 * 1555e9 / 8, -5) == 700_000
assert round(80e3 / 1555e9 * 1e6, 2) == 0.05
print("ok")
