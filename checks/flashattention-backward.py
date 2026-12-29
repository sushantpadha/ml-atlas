import torch

def forward(Q, K, V, b):
    m = torch.full((len(Q), 1), -torch.inf, dtype=Q.dtype)
    z, u = torch.zeros_like(m), torch.zeros_like(Q)
    for k, v in zip(K.split(b), V.split(b)):
        s = Q @ k.T
        new = torch.maximum(m, s.amax(1, keepdim=True))
        w, c = (s - new).exp(), (m - new).exp()
        z, u, m = c * z + w.sum(1, keepdim=True), c * u + w @ v, new
    return u / z, m, z

def backward(Q, K, V, Y, dY, m, z, b):
    dQ, dK, dV = map(torch.zeros_like, (Q, K, V))
    D = (dY * Y).sum(1, keepdim=True)
    n = len(Q)
    for j in range(0, n, b):
        for i in range(0, n, b):
            r, c = slice(i, i + b), slice(j, j + b)
            P = (Q[r] @ K[c].T - m[r]).exp() / z[r]
            torch.testing.assert_close(P, (Q[r] @ K[c].T - (m[r] + z[r].log())).exp())
            dV[c] += P.T @ dY[r]
            dS = P * (dY[r] @ V[c].T - D[r])
            dQ[r] += dS @ K[c]
            dK[c] += dS.T @ Q[r]
    return dQ, dK, dV

torch.manual_seed(0)
Q, K, V = (torch.randn(24, 5, dtype=torch.double, requires_grad=True) for _ in range(3))
dY = torch.randn(24, 5, dtype=torch.double)
want = torch.autograd.grad(((Q @ K.T).softmax(1) @ V * dY).sum(), (Q, K, V))
q, k, v = Q.detach(), K.detach(), V.detach()
for b in (1, 5, 8, 24):
    Y, m, z = forward(q, k, v, b)
    for got, ref in zip(backward(q, k, v, Y, dY, m, z, b), want):
        torch.testing.assert_close(got, ref)
P = (q @ k.T).softmax(1)
torch.testing.assert_close((P * (dY @ v.T)).sum(1), (dY * Y).sum(1))
# equal values give no score gradient
same = v[:1].expand_as(v)
D = (dY * (P @ same)).sum(1, keepdim=True)
assert (P * (dY @ same.T - D)).abs().max() < 1e-12

N = 4096
assert round(N * N * 2 / 1e6, 1) == 33.6 and round(2 * N * 4 / 1e3) == 33
assert 900 < N * N * 2 / (2 * N * 4) < 1100
assert round(7 / 6 * 100) == 117 and round(75.2 / 66.6 * 100) == 113
print("ok")
