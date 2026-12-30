if __name__ != "__main__":
    # Same name as the package. Step aside if torch looks for triton.
    raise ImportError("this is the chapter check, not the triton package")

import os
import subprocess
import sys

# traffic of a softmax built from five operations, in words read plus written
def naive(M, N):
    return (M * N + M) + (2 * M * N + M) + 2 * M * N + (M * N + M) + (2 * M * N + M)
assert naive(3, 7) == 8 * 21 + 12
assert abs(naive(4096, 4096) / (2 * 4096**2) - 4) < 1e-3
assert round(1405 / 338, 1) == 4.2 and 32 * 32 == 1024
assert 1314 > .9 * 1405 and 245 / 220 > 1.1
# input blocks fetched for the first nine output blocks of a 9 by 9 by 9 matmul
def loads(blocks, K=9):
    return len({("A", i, k) for i, j in blocks for k in range(K)} | {("B", k, j) for i, j in blocks for k in range(K)})
assert loads([(0, j) for j in range(9)]) == 90
assert loads([(i, j) for i in range(3) for j in range(3)]) == 54

# surplus positions of a 50-wide row in a tile of 64, and the softmax ratio
assert 64 - 50 == 14 and naive(4096, 4096) / (2 * 4096**2) == 4 + 2 / 4096
# attention traffic requested from global memory
n, D, B = 4096, 64, 128
assert round((2 * n * D + 2 * n * D * (n // B)) / 1e6, 1) == 17.3
assert round(n * n / 1e6, 1) == 16.8 and round(2 * n * n / 1e6, 1) == 33.6
assert 1_000_000 * 4 == 4e6
# row RMS normalisation: square, mean, root, divide
def rms(M, N):
    return 2 * M * N + (M * N + M) + 2 * M + (2 * M * N + M)
assert rms(3, 7) == 5 * 21 + 4 * 3

# A fresh process finds the real package and runs kernels on the CPU.
test = r'''
import re, sys
try:
    import triton
except ImportError:
    sys.exit(print("triton is not installed, kernels skipped"))
import torch
scope = {}
for chapter in ("triton", "flashattention"):
    text = open(f"book/chapters/{chapter}.mdx").read()
    for sample in re.findall(r"~~~py\n(.*?)\n~~~", text, re.S):
        exec(compile(sample, chapter, "exec"), scope)
torch.manual_seed(0)
x = torch.randn(7, 50)
out = torch.empty_like(x)
scope["softmax"][(7,)](x, out, 50, 50, WIDTH=64)
torch.testing.assert_close(out, x.softmax(1))
n, B, D = 50, 16, 8
Q, K, V = torch.randn(3, n, D)
Y = torch.empty(n, D)
scope["attend"][(triton.cdiv(n, B),)](Q, K, V, Y, n, B=B, D=D)
torch.testing.assert_close(Y, (Q @ K.T).softmax(1) @ V)
print("both kernels match in the interpreter, triton", triton.__version__)
'''
environment = {**os.environ, "TRITON_INTERPRET": "1"}
subprocess.run([sys.executable, "-c", test], env=environment, check=True)
print("ok")
