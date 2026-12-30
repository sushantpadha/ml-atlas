"""Recompute the numbers of the factorisation chapter. Needs PyTorch.

Pass --time to repeat the batch-one timing. Times vary by machine and run.
"""
import platform, statistics, sys, time, torch
torch.manual_seed(10)
with torch.inference_mode():
    U = torch.linalg.qr(torch.randn(512,512)).Q
    V = torch.linalg.qr(torch.randn(512,512)).Q
    s = torch.cat((torch.arange(9.,1.,-1.),torch.tensor([1.]),torch.zeros(503)))
    W = ((U*s) @ V.T).contiguous()
    P = (U[:,:8]*s[:8]).contiguous()
    A = V[:,:8].T.contiguous()
    x = torch.randn(1,512)
    dense = lambda: x @ W.T
    thin = lambda: (x @ A.T) @ P.T
    print((thin()-x@(P@A).T).abs().max().item())
    if "--time" in sys.argv:
        torch.set_num_threads(1)
        print(platform.platform(),torch.__version__)
        def block(f):
            start = time.perf_counter_ns()
            for _ in range(1000):
                f()
            return (time.perf_counter_ns()-start)/1e6
        times = {dense:[], thin:[]}
        for j in range(22):
            for f in ((dense,thin) if j%2==0 else (thin,dense)):
                t = block(f)
                if j>=2: times[f].append(t)
        for t in times.values():
            print(statistics.median(t),statistics.quantiles(t,n=4,method="inclusive"))
    # The same rank-eight factors lose the entire ninth output direction.
    residual = W - P @ A
    torch.testing.assert_close(residual.square().sum() / W.square().sum(), torch.tensor(1/285))
    x = V[:, 8].reshape(1, -1)
    torch.testing.assert_close(dense(), U[:, 8].reshape(1, -1))
    torch.testing.assert_close(thin(), torch.zeros_like(x), atol=1e-5, rtol=0)

F = torch.float64
W = torch.diag(torch.tensor([10., 1.], dtype=F))
def weighted(W, S, r):
    # S is invertible with S @ S.T = M. Returns the best rank-r map under M.
    U, s, Vh = torch.linalg.svd(W @ S)
    return (U[:, :r]*s[:r]) @ torch.linalg.solve(S.T, Vh[:r].T).T
def loss(E, M): return torch.trace(E @ M @ E.T).item()
for a in (.001, .02):
    M = torch.diag(torch.tensor([a, 1.], dtype=F))
    Z = weighted(W, torch.linalg.cholesky(M), 1)
    print("a", a, "map", Z.tolist(), "loss", loss(W-Z, M))
# Correlated inputs: plain, diagonal and full weighting at rank 1.
M = torch.tensor([[1., .9], [.9, 1.]], dtype=F)
W = torch.tensor([[2., 0.], [0., 1.]], dtype=F)
plain = torch.diag(torch.tensor([2., 0.], dtype=F))
diag = weighted(W, torch.diag(M.diag().sqrt()), 1)
full = weighted(W, torch.linalg.cholesky(M), 1)
print("correlated", [round(loss(W-Z, M), 4) for Z in (plain, diag, full)], "scale", loss(W, M))
print("best map", full.tolist())
w, Q = torch.linalg.eigh(M)
print("same map from symmetric root", (weighted(W, Q @ torch.diag(w.sqrt()) @ Q.T, 1)-full).abs().max().item())

# Check the threshold, including a rectangular layer where it is fractional.
for m, n, last in ((512, 512, 255), (2048, 512, 409)):
    assert last * (m+n) < m*n <= (last+1) * (m+n)
assert 512 * 512 == 32 * (8 * (512 + 512))
assert (torch.linalg.matrix_rank(full) == 1).item()
assert abs(loss(W-full, M) - (5-(25-3.04)**.5)/2) < 1e-12
torch.testing.assert_close(diag, plain)

# A singular moment leaves one direction unconstrained.
W = torch.diag(torch.tensor([10., 1.], dtype=F))
S = torch.diag(torch.tensor([0., 1.], dtype=F))
Z = W @ S @ torch.linalg.pinv(S)
assert loss(W-Z, S @ S.T) == 0
assert loss(W-Z, torch.eye(2, dtype=F)) == 100
for a in (.001, .01, .02):
    M = torch.diag(torch.tensor([a, 1.], dtype=F))
    Z = weighted(W, M.sqrt(), 1)
    assert abs(loss(W-Z, M) - min(100*a, 1)) < 1e-12
ridge = .9 / 99
assert abs(100 * (.001 + ridge) - (1 + ridge)) < 1e-12

# A small squared layer error can erase the classification signal.
epsilon = 0.01
inputs = torch.tensor([[1., epsilon], [1., -epsilon]], dtype=F)
dense_outputs = inputs @ W.T
rank_one_outputs = inputs @ torch.diag(torch.tensor([10., 0.], dtype=F))
labels = inputs[:, 1] >= 0
assert ((dense_outputs[:, 1] >= 0) == labels).sum().item() == 2
assert ((rank_one_outputs[:, 1] >= 0) == labels).sum().item() == 1
torch.testing.assert_close(
    (dense_outputs - rank_one_outputs).square().sum(dim=1),
    torch.full((2,), epsilon**2, dtype=F),
)

# Further numbers printed in the chapter.
assert 512 * 512 * 2 == 524288 and (512 * 512 + 8192) * 2 == 540672
assert 512 * 512 + 8192 == 270336 and 409 * 2560 < 2048 * 512 < 410 * 2560 == 1049600
merged = torch.eye(512, dtype=F)
merged[:8, :8] += torch.eye(8, dtype=F)
assert torch.linalg.matrix_rank(merged).item() == 512
assert round(1 / 101 ** .5, 4) == .0995
assert round(1 / (.9 + .1 / 5), 3) == 1.087 and round(1 / .9, 3) == 1.111
assert round(1 / (1 - (.0066 + .0014 + .0006)), 3) == 1.009
assert round(1 / .97, 3) == 1.031
assert 768 * 3072 == 2359296 and 256 * 3840 == 983040 and 768 * 1536 == 1179648
assert 4096 ** 2 * 4 / 2 ** 20 == 64

# The chapter's code sample.
import torch
torch.manual_seed(0)
W, b = torch.randn(6, 5), torch.randn(6)
x = torch.randn(4, 5)                        # [batch, n]
U, s, Vh = torch.linalg.svd(W, full_matrices=False)
r = 2
P, A = U[:, :r] * s[:r], Vh[:r]              # [m, r], [r, n]
y = (x @ A.T) @ P.T + b                      # two products, one bias
torch.testing.assert_close(y, x @ (P @ A).T + b)
