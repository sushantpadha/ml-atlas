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

# A fresh process finds the real package and runs kernels on the CPU.
test = r'''
import re, sys
try:
    import triton
except ImportError:
    sys.exit(print("triton is not installed, kernels skipped"))
import torch
text = open("src/chapters/triton.mdx").read()
scope = {}
for sample in re.findall(r"~~~py\n(.*?)\n~~~", text, re.S):
    exec(compile(sample, "triton sample", "exec"), scope)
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
