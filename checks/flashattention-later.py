products = 2 * 2 * 128**3
assert products / 8192 == 1024 and 128**2 / 16 == 1024
assert products / 4096 == 2048
assert round(1613 / 2250 * 100) == 72
assert 128**2 / 32 == 512
# shared memory: 128 bytes per cycle, three 128 by 128 BF16 operand tiles read
assert 3 * 128 * 128 * 2 / 128 == 768

# the exponential doubles: products then bound the tile
assert max(1024, 768, 128**2 / 32) == 1024
for b in (64, 128, 256):
    for d in (64, 128, 256):
        assert (4 * b * b * d / 8192) / (b * b / 16) == d / 128
print("ok")
