"""How the auto-suspend setting changes a Snowflake warehouse bill.

A virtual warehouse is the compute that runs your queries. It is billed per second
while it runs, with a 60-second minimum each time it starts or resumes.
This is a model of that rule. It does not connect to Snowflake.
Run: python warehouse_bill.py
"""

CREDITS_PER_HOUR = {"X-Small": 1, "Small": 2, "Medium": 4, "Large": 8}


def billed_seconds(queries, auto_suspend):
    """queries: (start, length) in seconds, one at a time and in order."""
    total = 0
    began, idle_from = None, None
    for start, length in queries:
        if began is None:
            began = start
        elif start > idle_from + auto_suspend:
            total += max(60, idle_from + auto_suspend - began)
            began = start
        idle_from = start + length
    if began is not None:
        total += max(60, idle_from + auto_suspend - began)
    return total


def every(minutes, seconds, hours=8):
    """A query of the given length, repeated through a working day."""
    return [(t, seconds) for t in range(0, hours * 3600, minutes * 60)]


if __name__ == "__main__":
    day = every(minutes=15, seconds=20)
    work = sum(length for _, length in day)
    print(f"{len(day)} queries of 20 seconds in 8 hours: {work / 60:.0f} minutes of real work\n")
    print("auto-suspend   billed minutes   X-Small credits   Medium credits")
    for minutes in (1, 5, 10, 30):
        seconds = billed_seconds(day, minutes * 60)
        small, medium = (CREDITS_PER_HOUR[s] * seconds / 3600 for s in ("X-Small", "Medium"))
        print(f"{minutes:>8} min   {seconds / 60:>14.0f}   {small:>15.2f}   {medium:>14.2f}")
