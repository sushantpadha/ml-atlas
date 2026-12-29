import torch

n = 4096
B, P = 1.555e12, 19.5e12
naive = 2 * n**3 * 4
assert round(naive / 1e9) == 550 and round(naive / B * 1e3) == 354
assert 2 * n == 8192
arithmetic = 2 * n**3 / P
assert round(arithmetic * 1e3) == 7
def traffic(b):
    return 2 * n**3 // b * 4


output_bytes = 4 * n**2
assert round(output_bytes / 1e6, 1) == 67.1
assert round(2 * n**3 / (traffic(32) + output_bytes), 1) == 8.0
assert round(traffic(32) / 1e9) == 17 and round(traffic(32) / B * 1e3) == 11
assert round(traffic(64) / B * 1e3, 1) == 5.5 and traffic(64) / B < arithmetic < traffic(32) / B
assert 8 * 64**2 == 32 * 1024 and 8 * 128**2 == 128 * 1024
assert 32**2 == 1024 and 32**3 == 32768 and 32**3 / 1024 == 32 and 64**2 == 4096
assert 4096 // 1024 == 4
assert 32 / 4 == 8 and round(P / B, 1) == 12.5 and round(P / (2 * B), 1) == 6.3

def block_matmul(A, B, T):
    """the CUDA loop, one thread block at a time, with a load counter"""
    n, loads = A.size(0), 0
    C = torch.empty_like(A)
    for i in range(0, n, T):
        for j in range(0, n, T):
            total = A.new_zeros(T, T)
            for k in range(0, n, T):
                a, b = A[i:i+T, k:k+T].clone(), B[k:k+T, j:j+T].clone()
                loads += a.numel() + b.numel()
                for t in range(T):
                    total += a[:, t:t+1] * b[t:t+1, :]
            C[i:i+T, j:j+T] = total
    return C, loads

torch.manual_seed(1)
A, D = torch.randn(64, 64, dtype=torch.double), torch.randn(64, 64, dtype=torch.double)
for T in (8, 16, 32):
    C, loads = block_matmul(A, D, T)
    torch.testing.assert_close(C, A @ D)
    assert loads == 2 * 64**3 // T
    print(T, loads)
print("ok")
