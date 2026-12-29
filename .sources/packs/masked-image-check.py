"""Recompute the numbers in masked-image.md. Standard library only."""
from math import comb


def macs(n, d, layers):
    # 12 d^2 per token for projections and MLP, 2 n d per token for attention.
    return layers * (12 * n * d * d + 2 * n * n * d)


print("visible", 196 - 147, "pair ratio", (196 / 49) ** 2, "target size", 16 * 16 * 3)
enc_all, enc_vis, dec = macs(197, 1024, 24), macs(50, 1024, 24), macs(197, 512, 8)
print("encoder all", f"{enc_all/1e9:.2f}G", "visible", f"{enc_vis/1e9:.2f}G", "decoder", f"{dec/1e9:.2f}G")
print("encoder ratio", round(enc_all / enc_vis, 3), "total ratio", round((enc_all + dec) / (enc_vis + dec), 3), "decoder/encoder per token", round(dec / enc_all, 4))
for ratio, hidden in ((.15, 29), (.4, 78), (.6, 118), (.75, 147), (.9, 176)):
    print(ratio, hidden, "all 4 neighbours hidden", round(comb(hidden - 1, 4) / comb(195, 4), 5), "all 8", round(comb(hidden - 1, 8) / comb(195, 8), 5))
# Values +1 and -1 equally likely given the visible part.
for guess in (0, 1):
    print("guess", guess, "mse", ((1 - guess) ** 2 + (-1 - guess) ** 2) / 2)
# Exchange one bit per patch: agreement q between hidden and visible bits.
for q in (.5, .75, .9, 1):
    m = 2 * q - 1
    print("agreement", q, "best prediction", round(m, 3), "best mse", round(1 - m * m, 4))
# Masked and full averaging of the same errors.
print("mean over masked", .8, "over all if visible error 0", .8 * 147 / 196)
