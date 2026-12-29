import math

hours = 2.788e6
print("DeepSeek-V3 bill", hours * 2)
assert hours * 2 == 5.576e6 and 2664 + 119 + 5 == 2788
work = 6 * 37e9 * 14.8e12
rate = work / (2.664e6 * 3600)
print("counted work", work, "per GPU second", rate, "per dollar", work / 5.328e6)
assert round(work / 1e24, 1) == 3.3 and round(rate / 1e12) == 343 and round(work / 5.328e6 / 1e17, 1) == 6.2

spend = 5 / 1.49
print("spending growth needed", spend)
assert round(spend, 1) == 3.4 and 2.8 < spend < 4.4
print("without better hardware", 5, "years to double per dollar", math.log(2) / math.log(1.49))
assert round(math.log(2) / math.log(1.49), 1) == 1.7
three = 5**3, 1.49**3, spend**3
print("three years", three)
assert [round(v, 1) for v in three] == [125, 3.3, 37.8]

# Same chip, same price, half the achieved rate gives half the work per dollar.
per = lambda rate, price: rate * 3600 / price
assert per(343e12, 2) == 2 * per(171.5e12, 2) and round(per(343e12, 2) / 1e17, 1) == 6.2
assert 44 + 29 + 17 + 9 == 99
# Cottier et al.: GPT-4 hardware acquisition against amortised hardware and energy.
assert 800e6 / 40e6 == 20
