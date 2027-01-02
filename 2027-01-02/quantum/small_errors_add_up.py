"""How much does a tiny error rate matter in a long quantum calculation?

Plain Python, no installs:  python small_errors_add_up.py
A simple model: every step fails independently with the same chance.
Real machines also have errors that come in bursts, which this ignores.
"""
import math

# Reported for one stored logical qubit on Quantinuum's Helios (arXiv 2610.24077):
# 3 failures in 29,000 runs, each about 20.5 rounds of error correction.
FAILURES, RUNS, ROUNDS = 3, 29_000, 20.5


def rate(failures, runs, rounds):
    return failures / (runs * rounds)


def chance_of_no_error(p, steps):
    return math.exp(steps * math.log1p(-p))


if __name__ == "__main__":
    p = rate(FAILURES, RUNS, ROUNDS)
    spread = math.sqrt(FAILURES) / FAILURES
    print(f"Estimated error rate: {p * 1e6:.1f} per million rounds")
    print(f"Based on {FAILURES} failures, so roughly +/- {spread:.0%}\n")
    print(f"{'steps':>12} {'expected errors':>16} {'chance of none':>15}")
    for steps in (1_000, 100_000, 1_000_000, 100_000_000):
        print(f"{steps:>12,} {5e-6 * steps:>16,.3f} {chance_of_no_error(5e-6, steps):>15.1%}")
    assert abs(p * 1e6 - 5) < 0.1
    assert abs(chance_of_no_error(5e-6, 1_000_000) - math.exp(-5)) < 1e-4
