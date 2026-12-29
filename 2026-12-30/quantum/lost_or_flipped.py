"""Why knowing WHERE an error happened makes it easier to correct.

A toy model with the simplest code there is: copy one bit n times, then recover it.
  flipped: some copies change value and nobody tells you which. Take a majority vote.
  lost:    some copies vanish and you can see the gaps. Any survivor gives the answer.

Both cases use the same error rate p. This is a classical repetition code, not a
simulation of a quantum computer and not the decoder from the paper.
Run: python lost_or_flipped.py
"""
import random

TRIALS = 200_000


def flipped_fails(n, p, rng):
    """Majority vote fails when more than half of the copies flipped."""
    return sum(rng.random() < p for _ in range(n)) > n // 2


def lost_fails(n, p, rng):
    """If every copy is lost we can only guess, and half of the guesses are wrong."""
    return all(rng.random() < p for _ in range(n)) and rng.random() < 0.5


def rate(fails, n, p, seed=1):
    rng = random.Random(seed)
    return sum(fails(n, p, rng) for _ in range(TRIALS)) / TRIALS


if __name__ == "__main__":
    p = 0.10
    print(f"Error rate per copy: {p:.0%}, {TRIALS:,} trials")
    print("copies   flipped, place unknown   lost, place known")
    for n in (1, 3, 5):
        print(f"{n:>6}   {rate(flipped_fails, n, p):>22.3%}   {rate(lost_fails, n, p):>17.3%}")
