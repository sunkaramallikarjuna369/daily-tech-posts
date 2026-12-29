"""Did the extra agents earn their cost? Compare two designs on the same tasks.

Usage: python one_or_many.py results.csv
Columns: task, design (single or multi), passed (0 or 1), cost_usd, seconds.
Run both designs on the SAME tasks, with the same model and the same tuning effort.
sample_results.csv is made-up data that only shows the format.
"""
import csv
import random
import statistics
import sys


def load(path):
    runs = {"single": {}, "multi": {}}
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["task"] in runs[r["design"]]:
                raise ValueError(f"{r['task']} appears twice for {r['design']}")
            runs[r["design"]][r["task"]] = (int(r["passed"]), float(r["cost_usd"]), float(r["seconds"]))
    if not runs["single"] or runs["single"].keys() != runs["multi"].keys():
        raise ValueError("both designs need results for the same tasks")
    return runs


def gain_interval(gains, rounds=10_000, seed=1):
    """95% bootstrap interval for the average gain, resampling whole tasks."""
    rng = random.Random(seed)
    means = sorted(statistics.mean(rng.choices(gains, k=len(gains))) for _ in range(rounds))
    return means[int(0.025 * rounds)], means[int(0.975 * rounds)]


def main(path):
    runs = load(path)
    for design, tasks in runs.items():
        passed, cost, seconds = zip(*tasks.values())
        print(f"{design:<7} passed {sum(passed)}/{len(passed)}   cost ${sum(cost):.2f}   median {statistics.median(seconds):.0f}s")
    gains = [runs["multi"][t][0] - runs["single"][t][0] for t in runs["single"]]
    low, high = gain_interval(gains)
    print(f"multi minus single: {statistics.mean(gains):+.1%} (95% interval {low:+.1%} to {high:+.1%})")
    if low > 0:
        print("The extra agents helped. Now check that the gain is worth the cost and time.")
    elif high < 0:
        print("The extra agents hurt. Keep one.")
    else:
        print("No clear difference on these tasks. Keep the simpler design, or test more tasks.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python one_or_many.py results.csv")
    main(sys.argv[1])
