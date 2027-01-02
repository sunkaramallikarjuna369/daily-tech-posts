"""Does generated code run, or is it right? Two different questions.

Plain Python, no installs:  python runs_or_right.py
The three functions are hand-written examples of typical mistakes, not model output.
Replace them with code from your own assistant, and CASES with your own rules.
"""


# Task: split a bill in paise between n people. Shares must add up to the total.
def split_a(total, n):
    return [total // n] * n


def split_b(total, n):
    return [round(total / n)] * n


def split_c(total, n):
    base, extra = divmod(total, n)
    return [base + 1] * extra + [base] * (n - extra)


CASES = [(900, 3), (1000, 3), (1, 2), (0, 4), (99_999, 7)]


def runs(fn):
    """Smoke test: no exception on the easy case."""
    try:
        fn(*CASES[0])
        return True
    except Exception:
        return False


def failures(fn):
    """Behaviour test: check the rules, on awkward inputs too."""
    bad = []
    for total, n in CASES:
        try:
            shares = fn(total, n)
            ok = len(shares) == n and sum(shares) == total and max(shares) - min(shares) <= 1
        except Exception:
            ok = False
        if not ok:
            bad.append((total, n))
    return bad


if __name__ == "__main__":
    for fn in (split_a, split_b, split_c):
        bad = failures(fn)
        print(f"{fn.__name__}: runs={runs(fn)}  right={not bad}  fails on={bad}")
    assert all(runs(f) for f in (split_a, split_b, split_c))
    assert failures(split_a) and failures(split_b) and not failures(split_c)
