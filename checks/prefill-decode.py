P, size, speed, band = 7.24e9, 2, 989.5e12, 3.35e12
cache_token = 131072
compute = lambda tokens: 2 * P * tokens / speed
read = lambda sequences, length: (P * size + sequences * length * cache_token) / band

prefill = compute(1000), read(1, 0)
decode = compute(1), read(1, 1000)
ms = lambda t: round(t * 1e3, 3)
print("prefill 1000 tokens, ms", [ms(t) for t in prefill], "decode one token, ms", [ms(t) for t in decode])
assert [round(t * 1e3, 1) for t in prefill] == [14.6, 4.3]
assert ms(decode[0]) == 0.015 and round(decode[1] * 1e3, 1) == 4.4
print("share of time computing in decode", decode[0] / decode[1])
assert round(decode[0] / decode[1] * 100, 1) == 0.3

rows = {}
for b in (1, 8, 64):
    step = max(compute(b), read(b, 1000))
    rows[b] = (round(step * 1e3, 1), round(b / step), round(1 / step))
print("batch: step ms, tokens per second in total, per user", rows)
assert rows == {1: (4.4, 229, 229), 8: (4.6, 1726, 216), 64: (6.8, 9375, 146)}
even = 1000 * read(1, 0) / compute(1000)
print("prompt length where both limits meet", even)
assert round(even) == 295

# Time to answer for the two traces, best case and one request.
for name, prompt, out in (("coding", 1500, 13), ("conversation", 1020, 129)):
    first = max(compute(prompt), read(1, 0)); rest = (out - 1) * read(1, prompt)
    print(name, round(first * 1e3), round(rest * 1e3), round(rest / (first + rest), 2))
assert round(2 * P * 1000 / 1e12, 1) == 14.5
