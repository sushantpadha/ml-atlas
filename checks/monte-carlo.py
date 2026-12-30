"""Verify the Monte Carlo examples by binomial enumeration."""

from math import comb, erf, exp, isclose, lgamma, log, log1p, sqrt


def binomial_pmf(n, p):
    log_n_factorial = lgamma(n + 1)
    log_p, log_q = log(p), log1p(-p)
    for k in range(n + 1):
        log_choose = log_n_factorial - lgamma(k + 1) - lgamma(n - k + 1)
        yield exp(log_choose + k * log_p + (n - k) * log_q)


def coverage(n, p, repeats=1):
    """Coverage for a two-point law with each independent observation logged repeats times."""
    return sum(
        weight
        for k, weight in enumerate(binomial_pmf(n, p))
        if abs(k / n - p) <= 1.96 * sqrt(k * (n - k) / (n * n * (n * repeats - 1)))
    )


same_loss = log(2)
different_loss = -0.9 * log(0.75) - 0.1 * log(0.25)
same_probability = 0.75**2 + 0.25**2
mean = same_probability * same_loss + (1 - same_probability) * different_loss
sd = sqrt(same_probability * (1 - same_probability)) * (same_loss - different_loss)
assert same_probability == 5 / 8
assert round(same_loss, 4) == 0.6931
assert round(different_loss, 4) == 0.3975
assert round(mean, 4) == 0.5823
assert round(sd, 4) == 0.1431

for n, batch_pct, row_pct in ((30, 94.2, 86.8), (100, 95.0, 81.8),
                               (1000, 95.0, 83.0), (10_000, 95.0, 83.4)):
    assert round(100 * coverage(n, same_probability), 1) == batch_pct
    assert round(100 * coverage(n, same_probability, repeats=2), 1) == row_pct

assert round(100 * erf(1.96 / 2), 1) == 83.4


def row_loss(matches, size):
    teacher_denominator = 9 * matches + size - matches
    student_denominator = 3 * matches + size - matches
    teacher_mass_on_matches = 9 * matches / teacher_denominator
    return log(student_denominator) - teacher_mass_on_matches * log(3)


size = 8
batches = [
    (comb(size, count) * 0.75**count * 0.25**(size - count),
     [row_loss(count, size)] * count + [row_loss(size - count, size)] * (size - count))
    for count in range(size + 1)
]
mean8 = sum(weight * sum(rows) / size for weight, rows in batches)
batch_variance = sum(weight * (sum(rows) / size - mean8)**2 for weight, rows in batches)
row_variance = sum(weight * sum((x - mean8)**2 for x in rows) / size for weight, rows in batches)
ratio = batch_variance / (row_variance / size)
assert round((ratio - 1) / (size - 1), 2) == 0.40
assert round(ratio, 2) == 3.83
assert round(100 * erf(1.96 / sqrt(2 * ratio))) == 68

rare_probability = 0.001
rare_sd = 50 * sqrt(rare_probability * (1 - rare_probability))
assert isclose(0.5 + 50 * rare_probability, 0.55)
assert round(rare_sd, 2) == 1.58
for n, no_event, interval_coverage, se, digits in (
    (1000, 36.8, 63.2, 0.050, 3),
    (10_000, 0.0045, 92.6, 0.0158, 4),
):
    assert round(100 * (1 - rare_probability)**n, 4 if n == 10_000 else 1) == no_event
    assert round(100 * coverage(n, rare_probability), 1) == interval_coverage
    assert round(rare_sd / sqrt(n), digits) == se

assert 100 + log(32_768) < 110.4
accuracy, n = 0.614, 50_000
se = sqrt(accuracy * (1 - accuracy) / (n - 1))
assert round(se, 4) == 0.0022
assert round(100 * 1.96 * se, 2) == 0.43
assert round(100 * sqrt(log(2 / 0.05) / (2 * n)), 2) == 0.61
assert round(-1000 * (0.05**(1 / 1000) - 1), 1) == 3.0
assert 2 / sqrt(400) == 0.1
assert 2 / sqrt(6400) == 0.025
assert round(100 * 1.96 * sqrt(0.9 * 0.1 / 2500), 2) == 1.18
