import math

hours = 10000 * 14.8 * 24
gpt3 = hours * 330 * 1.10 / 1e9
print("GPT-3 chip hours", hours, "GWh", gpt3)
assert round(gpt3, 2) == 1.29

chips = 30.84e6 * 700 / 1e9
print("Llama 3.1 405B chips only, GWh", chips)
assert round(chips, 1) == 21.6
server = 10.2 / 8
print("kW per GPU in a server", server, "MW for 16000", 16000 * 0.7 / 1000, 16000 * server / 1000)
assert round(16000 * 0.7 / 1000, 1) == 11.2 and round(16000 * server / 1000, 1) == 20.4
whole = 30.84e6 * server / 1e6
print("whole server estimate, GWh", whole)
assert round(whole) == 39

joule = lambda gwh, flops: gwh * 3.6e12 / flops * 1e12
old, new = joule(hours * 330 / 1e9, 3.14e23), joule(chips, 3.8e25)
print("picojoules per operation, chip only", old, new, old / new)
assert round(old, 1) == 13.4 and round(new, 1) == 2.0 and round(old / new, 1) == 6.6

need = lambda compute, chip, longer: compute / chip / longer
print("power growth per year", need(5, 1.4, 1.5), need(4, 1.4, 1.26), need(4.5, 1.4, 1.4))
assert round(need(4.5, 1.4, 1.4), 1) == 2.3
print("five years at 2.2 and 2.9", 2.2**5, 2.9**5)
