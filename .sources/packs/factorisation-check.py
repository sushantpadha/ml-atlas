"""Recompute the numbers in factorisation.md. Needs PyTorch. Times vary by run."""
import platform, statistics, time, torch
torch.set_num_threads(1)
torch.manual_seed(10)
print(platform.platform(),torch.__version__)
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

torch.set_default_dtype(torch.float64)
W = torch.diag(torch.tensor([10., 1.]))
def weighted(W, S, r):
    # S is invertible with S @ S.T = M. Returns the best rank-r map under M.
    U, s, Vh = torch.linalg.svd(W @ S)
    return (U[:, :r]*s[:r]) @ torch.linalg.solve(S.T, Vh[:r].T).T
def loss(E, M): return torch.trace(E @ M @ E.T).item()
for a in (.001, .02):
    M = torch.diag(torch.tensor([a, 1.]))
    Z = weighted(W, torch.linalg.cholesky(M), 1)
    print("a", a, "map", Z.tolist(), "loss", loss(W-Z, M))
# Correlated inputs: plain, diagonal and full weighting at rank 1.
M = torch.tensor([[1., .9], [.9, 1.]])
W = torch.tensor([[2., 0.], [0., 1.]])
plain = torch.diag(torch.tensor([2., 0.]))
diag = weighted(W, torch.diag(M.diag().sqrt()), 1)
full = weighted(W, torch.linalg.cholesky(M), 1)
print("correlated", [round(loss(W-Z, M), 4) for Z in (plain, diag, full)], "scale", loss(W, M))
print("best map", full.tolist())
w, Q = torch.linalg.eigh(M)
print("same map from symmetric root", (weighted(W, Q @ torch.diag(w.sqrt()) @ Q.T, 1)-full).abs().max().item())
