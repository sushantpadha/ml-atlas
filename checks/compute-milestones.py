import math

# Multiply-adds of one AlexNet forward pass, then 3 passes of 2 operations for 90 cycles of 1.2e6 images.
macs = (55*55*96*11*11*3 + 27*27*256*5*5*48 + 13*13*384*3*3*256 + 13*13*384*3*3*192
        + 13*13*256*3*3*192 + 9216*4096 + 4096*4096 + 4096*1000)
alexnet = 4.69e17
assert round(6 * macs * 90 * 1.2e6 / 1e17, 2) == 4.69
assert round((26.2 - 15.3) / 26.2, 1) == 0.4
gpt3 = 3.14e23
day = 86400
chips = 10000 / 2
days = 14.8 / 5.5
speed = 24.6e12 / (alexnet / (2 * 5.5 * day))
print("AlexNet per GPU second", alexnet / (2 * 5.5 * day), "ratios", chips, days, speed, chips * days * speed, gpt3 / alexnet)
assert round(alexnet / (2 * 5.5 * day) / 1e12, 2) == 0.49
assert chips == 5000 and round(days, 1) == 2.7 and round(speed) == 50
assert abs(chips * days * speed / (gpt3 / alexnet) - 1) < 0.01 and round(gpt3 / alexnet / 1e5, 1) == 6.7
share = [math.log(v) / math.log(gpt3 / alexnet) for v in (chips, days, speed)]
print("shares of the log", share)
assert [round(s, 2) for s in share] == [0.63, 0.07, 0.29]

small = 6 * 13e9 * 300e9
print("GPT-3 13B and 175B", small, 6 * 175e9 * 300e9 / small)
assert round(small / 1e22, 1) == 2.3 and round(175 / 13, 1) == 13.5
assert round(6 * 70e9 * 1.4e12 / 1e23, 1) == 5.9 and round(6 * 280e9 * 300e9 / 1e23, 1) == 5.0
assert round(2e25 / gpt3) == 64 and round(67.6 - 60.0, 1) == 7.6
assert 4 * 1 * 2 == 8 and round(math.log(4, 8), 3) == 0.667
assert round(math.log(2) / math.log(gpt3 / alexnet), 2) == 0.05
