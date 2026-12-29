"""Checks for .sources/packs/vit.md. Run: python3 .sources/packs/vit-check.py (NumPy only).

Every attention here uses position-only scores, so it does not implement a ViT block.
"""
import numpy as np

rng = np.random.default_rng(0)


def softmax(a):
    a = a - a.max(axis=-1, keepdims=True)
    e = np.exp(a)
    return e / e.sum(axis=-1, keepdims=True)


def grid(H, W):
    return np.array([(i, j) for i in range(H) for j in range(W)])


def conv_same(X, K):
    """X is H x W x C, K is k x k x C x D. Zero padding, stride 1."""
    r = K.shape[0] // 2
    H, W, C = X.shape
    Z = np.zeros((H + 2 * r, W + 2 * r, C))
    Z[r:H + r, r:W + r] = X
    out = np.zeros((H, W, K.shape[3]))
    for i in range(H):
        for j in range(W):
            out[i, j] = np.einsum('abc,abcd->d', Z[i:i + 2 * r + 1, j:j + 2 * r + 1], K)
    return out


def shift_attention(pos, offset, alpha):
    """A[q,k] = softmax_k(-alpha |k - q - offset|^2)."""
    d = pos[None, :, :] - pos[:, None, :] - np.array(offset)
    return softmax(-alpha * (d ** 2).sum(-1).astype(float))


OFFSETS = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]

# ---- 1. Worked example: 4x4 one-channel image, 3x3 kernel, nine heads ----
X = np.array([[1, 2, 0, 1], [0, 3, 1, 2], [2, 1, 4, 0], [1, 0, 2, 3]], float)
K = np.array([[1, 0, -1], [2, 0, -2], [1, 0, -1]], float)  # Sobel, cross-correlation order
Y = conv_same(X[..., None], K[..., None, None])[..., 0]
print('X=\n', X, '\nK=\n', K, '\nconv (zero padding)=\n', Y)

pad = np.zeros((6, 6))
pad[1:5, 1:5] = X
pos = grid(6, 6)
inner = [n for n, (i, j) in enumerate(pos) if 1 <= i <= 4 and 1 <= j <= 4]


def nine_heads(alpha):
    out = np.zeros(36)
    for off in OFFSETS:
        out += shift_attention(pos, off, alpha) @ pad.reshape(36) * K[off[0] + 1, off[1] + 1]
    return out[inner].reshape(4, 4)


print('\nalpha  max|error|  target weight (interior)  bound on error')
for alpha in [1, 2, 4, 8, 16, 46]:
    err = np.abs(nine_heads(alpha) - Y).max()
    A = shift_attention(pos, (0, 0), alpha)
    w = A[inner, inner].min()
    theta = sum(np.exp(-alpha * n * n) for n in range(-50, 51))
    eps = 1 - 1 / theta ** 2
    bound = 2 * eps * np.abs(K).sum() * np.abs(pad).max()
    print(f'{alpha:5} {err:11.3e} {w:14.10f} {bound:18.3e}')
    assert err <= bound + 1e-12
for alpha in (4, 8):
    print(f'\noutput at alpha={alpha}\n', np.round(nine_heads(alpha), 4))

# one query in detail: pixel (1,1) of the image = (2,2) padded; head offset (0,1)
q = 2 * 6 + 2
for alpha in (1, 4):
    a = shift_attention(pos, (0, 1), alpha)[q].reshape(6, 6)
    print(f'\nalpha={alpha}: head (0,+1), image pixel (1,1): weight on target {a[2,3]:.4f}, '
          f'on each of 4 neighbours of target {a[1,3]:.2e}')

# ---- 2. The alpha = 46 remark ----
print('\nexp(-46) =', np.exp(-46.0), ' exp(-103.3) =', np.exp(-103.3))
print('float32 exp(-46) =', np.exp(np.float32(-46)), ' float32 exp(-104) =', np.exp(np.float32(-104)))
print('smallest positive float32 =', np.nextafter(np.float32(0), np.float32(1)))
assert np.exp(np.float32(-46)) > 0 and np.exp(np.float32(-104)) == 0

# ---- 3. Quadratic encoding as v.r_delta (Cordonnier eq. 9) ----
for _ in range(100):
    D = rng.integers(-3, 4, 2); d = rng.integers(-5, 6, 2); al = rng.random() * 5
    v = -al * np.array([1, -2 * D[0], -2 * D[1]]); r = np.array([d @ d, d[0], d[1]])
    assert np.isclose(v @ r, -al * ((d - D) @ (d - D) - D @ D))

# ---- 4. Patches: conv on pixels = sum of nine patch shifts ----
P, C, Do, gh, gw, k = 4, 3, 2, 3, 3, 3
H, W = gh * P, gw * P
img = rng.standard_normal((H, W, C))
ker = rng.standard_normal((k, k, C, Do))
target = conv_same(img, ker)


def patches(a, p):
    h, w, c = a.shape
    return np.array([a[i:i + p, j:j + p].reshape(-1) for i in range(0, h, p) for j in range(0, w, p)])


def block_matrix(ker, P, off):
    """M[u, v]: weight of input coordinate u of the patch at `off` on output coordinate v."""
    r = ker.shape[0] // 2
    _, _, C, Do = ker.shape
    M = np.zeros((P * P * C, P * P * Do))
    for i in range(P):
        for j in range(P):
            for a in range(-r, r + 1):
                for b in range(-r, r + 1):
                    si, sj = i + a - off[0] * P, j + b - off[1] * P
                    if 0 <= si < P and 0 <= sj < P:
                        M[(si * P + sj) * C:(si * P + sj + 1) * C,
                          (i * P + j) * Do:(i * P + j + 1) * Do] += ker[a + r, b + r]
    return M


Ms = {o: block_matrix(ker, P, o) for o in OFFSETS}
xp = patches(img, P)
big = np.pad(xp.reshape(gh, gw, -1), ((1, 1), (1, 1), (0, 0))).reshape((gh + 2) * (gw + 2), -1)
ppos = grid(gh + 2, gw + 2)
pin = [n for n, (i, j) in enumerate(ppos) if 1 <= i <= gh and 1 <= j <= gw]
out = sum(shift_attention(ppos, o, 50) @ big @ Ms[o] for o in OFFSETS)
assert np.allclose(out[pin], patches(target, P), atol=1e-10)
print('\nrelative-position patch construction: max error', np.abs(out[pin] - patches(target, P)).max())

# ---- 5. Same with ViT's additive absolute positions (ours) ----
dx = P * P * C
d = dx + 4                       # three position coordinates and one constant
E = np.zeros((dx, d))
E[:, :dx] = np.linalg.qr(rng.standard_normal((dx, dx)))[0]   # injective patch embedding
table = np.zeros((len(ppos), d))
table[:, dx:] = np.c_[ppos[:, 0], ppos[:, 1], (ppos ** 2).sum(1), np.ones(len(ppos))]
Z = big @ E + table
E_right = np.linalg.pinv(E)      # E @ E_right = I on patch space; zero on position coordinates
alpha = 50.0
acc = 0
for o in OFFSETS:
    WK = np.zeros((d, 3)); WK[dx:dx + 3] = np.eye(3)
    WQ = np.zeros((d, 3))
    WQ[dx, 0] = WQ[dx + 1, 1] = 2 * alpha
    WQ[dx + 3] = [2 * alpha * o[0], 2 * alpha * o[1], -alpha]
    A = softmax((Z @ WQ) @ (Z @ WK).T)
    acc = acc + A @ Z @ (E_right @ Ms[o])
assert np.allclose(acc[pin], patches(target, P), atol=1e-8)
print('absolute-position patch construction: max error', np.abs(acc[pin] - patches(target, P)).max())


# ---- 6. Ranks of the nine patch blocks: how wide must a head be? ----
def ranks(P, C, Do, k=3):
    ker = rng.standard_normal((k, k, C, Do))
    return {o: int(np.linalg.matrix_rank(block_matrix(ker, P, o))) for o in OFFSETS}


for Do in (1, 3):
    rk = ranks(16, 3, Do)
    need = sum(-(-v // 64) for v in rk.values())
    print(f'P=16, C=3, D_out={Do}: centre {rk[(0,0)]}, edge {rk[(0,1)]}, corner {rk[(1,1)]}; '
          f'heads of width 64 needed by this construction: {need}')
r1 = ranks(16, 3, 1); r3 = ranks(16, 3, 3)
assert (r1[(0, 0)], r1[(0, 1)], r1[(1, 1)]) == (256, 16, 1)
assert (r3[(0, 0)], r3[(0, 1)], r3[(1, 1)]) == (768, 48, 3)

# ---- 7. Exactness is impossible with finite scores and K^2 heads ----
pos = grid(5, 5)
q = 12
A = np.array([shift_attention(pos, o, 2.0)[q] for o in OFFSETS])            # 9 x 25
E9 = np.array([(np.all(pos == pos[q] + np.array(o), axis=1)).astype(float) for o in OFFSETS])
res = E9 - (E9 @ np.linalg.pinv(A)) @ A
print('\nfinite alpha=2: least-squares residual of nine indicators in row space of A:', np.linalg.norm(res))
assert np.linalg.norm(res) > 1e-3

# ---- 8. Patch arithmetic ----
for side in (224, 384):
    for p in (32, 16, 14, 8):
        if side % p == 0:
            N = (side // p) ** 2
            print(f'side {side} P {p}: N={N}, scores (N+1)^2={(N+1)**2}')


def params(L, d, mlp, P, C=3, side=224, classes=1000):
    N = (side // P) ** 2
    embed = (P * P * C + 1) * d + d + (N + 1) * d
    block = 4 * d * d + 4 * d + 2 * d * mlp + d + mlp + 4 * d
    return embed + L * block + 2 * d + (d + 1) * classes


for name, L, dd, mlp, P in [('B/16', 12, 768, 3072, 16), ('B/32', 12, 768, 3072, 32),
                            ('L/16', 24, 1024, 4096, 16), ('H/14', 32, 1280, 5120, 14)]:
    print(name, params(L, dd, mlp, P))
assert params(12, 768, 3072, 16) == 86_567_656

s = softmax(np.array([2.0, 0, 0]))
print('class-token example weights', s.round(3))

# ---- 9. Exact at finite scores with K^2 + 1 heads (ours) ----
pos = grid(6, 6)
M = len(pos)
flat = pad.reshape(36)


def table_attention(offset):
    """score(q,k) = log 2 if k - q == offset else 0; offset None gives the uniform head."""
    s = np.zeros((M, M))
    if offset is not None:
        s[np.all(pos[None, :, :] - pos[:, None, :] == np.array(offset), axis=2)] = np.log(2)
    return softmax(s)


A_uni = table_attention(None)
out = sum(K[o[0] + 1, o[1] + 1] * ((M + 1) * table_attention(o) - M * A_uni) @ flat for o in OFFSETS)
print('\nten heads, finite scores: max error', np.abs(out[inner].reshape(4, 4) - Y).max())
assert np.abs(out[inner].reshape(4, 4) - Y).max() < 1e-11
print('value weights: heads 1-9 are', M + 1, '* K, head 0 is', -M, '* sum(K)')

# ---- 10. Multiplications per image, ViT-B (attention 4Nd^2 + 2N^2 d, MLP 8Nd^2) ----
for side, p in [(224, 32), (224, 16), (224, 8), (384, 16)]:
    N, d = (side // p) ** 2 + 1, 768
    scores = 12 * 2 * N * N * d
    total = 12 * 12 * N * d * d + scores
    print(f'side {side} P {p}: total {total/1e9:.1f}e9, score and value part {scores/1e9:.1f}e9 ({100*scores/total:.0f}%)')
