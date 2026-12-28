"""Rescore the survey's derived, numbered KernelBench turns. No execution of kernels."""
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
import argparse
import csv

RULES = ("ever", "last_pass", "at_call")


def score(path):
    runs = defaultdict(dict)
    with path.open(encoding="utf-8-sig", newline="") as src:
        for r in csv.DictReader(src):
            if r["arm"] == "G":  # reflection only, outside the paired E/P comparison
                continue
            task = (r["level"], r["task"])
            key = (r["model"], task, r["arm"])
            turn = int(r["turn"])
            if r["arm"] not in ("E", "P") or turn in runs[key] or turn < 1:
                raise ValueError((key, turn))
            ok = r["correct"] == "1"
            fast = ok and 0 < Decimal(r["runtime"]) < Decimal(r["eager"])
            runs[key][turn] = (ok, fast)
    pairs = {(m, t) for m, t, arm in runs
             if all(runs.get((m, t, a), {}).keys() == set(range(1, 11)) for a in "EP")}
    hits = defaultdict(set)
    for m, task in pairs:
        for a in "EP":
            turns = runs[m, task, a]
            valid = [turns[i][1] for i in range(1, 11) if turns[i][0]]
            for rule, hit in zip(RULES, (any(valid), valid and valid[-1], turns[10][1])):
                if hit:
                    hits[rule, a].add((m, task))
    return summary(len(pairs), len({t for m, t in pairs}), hits)


def summary(n, unique, hits):
    return [(rule, n, *[len(hits[rule, a]) for a in "EP"], unique,
             *[len({t for m, t in hits[rule, a]}) for a in "EP"]) for rule in RULES]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("turns", nargs="?", type=Path)
    args = ap.parse_args()
    with Path(__file__).with_name("counts.csv").open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        expected = [(r, *map(int, vals)) for r, *vals in reader]
    if args.turns:
        actual = score(args.turns)
        if actual != expected:
            raise SystemExit(f"Unexpected counts: {actual}")
        print("Matched the numbered records.")
    else:
        print("Using published survey aggregates only.")
    for rule, n, e, p, unique, eu, pu in expected:
        print(f"{rule:10} pairs({n}) {p-e:+d}  tasks({unique}) {pu-eu:+d}")


if __name__ == "__main__":
    main()
