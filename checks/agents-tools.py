"""Numbers for the agents-tools chapter."""

import datetime
import math
import random

p = 0.95
print("20 steps", p**20, "half after", math.log(0.5) / math.log(p), "needed for 100", 0.5 ** (1 / 100))
assert round(p**20, 2) == 0.36 and round(math.log(0.5) / math.log(p), 1) == 13.5
assert round(0.5 ** (1 / 100), 4) == 0.9931

print("per step for 80% over 50 steps", 0.8 ** (1 / 50))
assert round(0.8 ** (1 / 50), 4) == 0.9955
assert round(math.log(2), 2) == 0.69

# The revision question.
assert round(0.99**20, 2) == 0.82

# A step whose failure is noticed can be tried once more.
again = 1 - (1 - p) ** 2
print("with one retry", again, again**20)
assert round(again, 4) == 0.9975 and round(again**20, 2) == 0.95
seen = 0.5  # only half of the failures are noticed
half = p + (1 - p) * seen * p
print("half noticed", half, half**20)
assert round(half**20, 2) == 0.59

rng = random.Random(0)
runs = sum(all(rng.random() < p for _ in range(20)) for _ in range(40000)) / 40000
assert abs(runs - p**20) < 0.01

# A transcript that is read again before every step.
start, step, n = 2000, 1000, 20
read = sum(start + step * k for k in range(n))
new = start + step * (n - 1)
print("tokens read", read, "distinct", new, read / new)
assert read == n * start + step * n * (n - 1) // 2
assert read == 230_000 and new == 21_000 and round(read / new) == 11

# Does the published doubling time agree with its end points?
doublings = math.log2(39 * 60 / 2)
days = (datetime.date(2024, 12, 5) - datetime.date(2019, 2, 14)).days
print("doublings", doublings, "days each", days / doublings)
assert round(doublings, 1) == 10.2 and round(days / doublings) == 208


# A minimal loop with one tool.
def model(text):
    if "Observation: 5535" in text: return "Answer: 5535"
    return "Action: calc 123*45"


def agent(task, limit=5):
    text = task
    for _ in range(limit):
        out = model(text)
        text += "\n" + out
        if out.startswith("Answer:"): return text
        a, b = out.split()[-1].split("*")
        text += f"\nObservation: {int(a) * int(b)}"
    return text + "\nStopped"


trace = agent("Task: 123 times 45")
print(trace)
assert trace.endswith("Answer: 5535") and trace.count("Action") == 1
