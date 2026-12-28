import math

products = 2 * 2 * 128**3
assert products / 8192 == 1024 and 128**2 / 16 == 1024
# operations per cycle and SM: 4 tensor cores at 1024 (H100) or 2048 (B200)
assert 4 * 1024 == 4096 and 4 * 2048 == 8192
assert products / 4096 == 2048
assert round(1605 / 2250 * 100) == 71 and 2250 / 989.5 > 2.2
assert 128**2 / 32 == 512
# shared memory: 128 bytes per cycle, three 128 by 128 float16 tiles read or written
assert 3 * 128 * 128 * 2 / 128 == 768

# the idea behind the polynomial: split x into whole and fractional parts
def exp2(x, coeff=(1.0, 0.6951, 0.2276, 0.0771)):
    n = math.floor(x)
    f = x - n
    p = coeff[0] + f * (coeff[1] + f * (coeff[2] + f * coeff[3]))
    return math.ldexp(p, n)
worst = max(abs(exp2(-i / 100) / 2 ** (-i / 100) - 1) for i in range(2000))
print("largest relative error of the cubic", worst)
assert worst < 1e-3
print("ok")
