from math import isclose, isqrt, log2, log10
import torch

K = 1024
sm = 192 * K
assert sm // 2 == 98304 and isqrt(sm // 2) == 313
chip = 108 * sm
assert round(chip / 1e6, 1) == 21.2 and round(chip / K**2) == 20 and isqrt(chip // 2) == 3258
assert isqrt(164 * K // 2) == 289 and isqrt(192 * K // 4) == 221
assert round(65536**2 * 2 / 1e9, 1) == 8.6 and round(16 * 65536**2 * 2 / 1e9) == 137
d = 64
size = lambda n: (3 * n * d * 2 / 1e6, n * n * 2 / 1e6)
assert round(size(256)[0], 1) == .1 and round(size(256)[1], 2) == .13
assert round(size(65536)[0]) == 25 and round(size(65536)[1]) == 8590
for n in (1024, 65536):
    assert isclose(size(n)[1] / size(n)[0], n / (3 * d))
assert round(1024 / (3 * d)) == 5 and round(65536 / (3 * d)) == 341
assert round(64 * 16 * 1024**2 * 2 / 1e9, 1) == 2.1
# scores have rank at most d, the softmax weights can have more
torch.manual_seed(0)
S = torch.randn(40, 4).double() @ torch.randn(4, 40).double()
assert torch.linalg.matrix_rank(S) == 4 and torch.linalg.matrix_rank(S.softmax(1)) > 4
# figure
X = lambda n: round(52 + 40 * (log2(n) - 8), 1)
Y = lambda mb: round(142 - 28.98 * log10(mb), 1)
assert [X(n) for n in (256, 1024, 4096, 16384, 65536)] == [52, 132, 212, 292, 372]
assert (Y(sm / 1e6), Y(chip / 1e6)) == (162.5, 103.5)
assert (Y(size(256)[1]), Y(size(65536)[1])) == (167.6, 28.0)
assert (Y(size(256)[0]), Y(size(65536)[0])) == (171.2, 101.4)
print("ok")
