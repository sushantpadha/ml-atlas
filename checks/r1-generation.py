gpu_hours = 64 * 8 * (198 + 80)
print("two RL runs, GPU hours", gpu_hours, "reported total 147000 at 2 dollars", 147e3 * 2)
assert round(gpu_hours, -3) == 142000 and 147e3 * 2 == 294e3
print("against pretraining", 147e3 / 2.788e6)
assert round(147 / 2788 * 100) == 5
print("R1-Zero gain", 77.9 - 15.6, "s1", 50.0 - 26.7, 56.7 - 50.0)
assert round(77.9 - 15.6, 1) == 62.3 and round(50.0 - 26.7, 1) == 23.3
assert round(7 * 2) == 14 and 800000 / 1000 == 800

assert 512 * 198 == 101376 and 512 * 80 == 40960 and 101 + 5 + 41 == 147
assert 600000 + 200000 == 800000 and 2 * 32768 == 65536
assert round(7 * 60 / 16) == 26

assert round(100 * (1 - 0.99**16)) == 15

def reward(text, answer):
    """Format and accuracy, each worth one point."""
    import re
    m = re.fullmatch(r"<think>.+</think>\s*<answer>(.+)</answer>", text, re.S)
    return (m is not None) + (m is not None and m.group(1).strip() == answer)
good = "<think>17*20=340, 17*4=68</think> <answer>408</answer>"
print(reward(good, "408"), reward(good, "407"), reward("408", "408"))
assert [reward(good, "408"), reward(good, "407"), reward("408", "408")] == [2, 1, 0]
