import math

alexnet = 4.69e17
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
