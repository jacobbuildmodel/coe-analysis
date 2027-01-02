"""
17_by_kind_of_job.py -- landscape's pay gain against each kind of comparison job.
NOT SCORED. Added in January 2027, after the data was opened and the results were
published (THESIS_ADDENDUM.md item 14).

The sealed T2 estimate compares landscape's 25th percentile of gross pay with eight
jobs that had no ladder: the change in the gap, in logs, from June 2009-2014 to June
2017-2019 and 2022. Here the same estimate is run against the five shop and food jobs
alone, and against the clerks and drivers alone. The split was chosen with the results
known. The series come from the sealed functions of 11_tests.py.

Reads ROOT/out/ (written by 10_load.py). Writes nothing. Stops with an error if a
figure differs from the article.

  python3 pwm/17_by_kind_of_job.py
"""
import importlib.util
import math
import os
import sys

import numpy as np

import pwmlib as L

TREATED = "landscape"
SHOP_AND_FOOD = ["C cashier", "C food/drink stall assistant", "C kitchen assistant",
                 "C shop sales assistant", "C waiter"]
CLERKS_AND_DRIVERS = ["C general office clerk", "C lorry driver", "C van driver"]

spec = importlib.util.spec_from_file_location("step11", os.path.join(L.PWM, "11_tests.py"))
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)


def series(lines, jobs):
    """Landscape's gap to the mean of these jobs, by June, in logs; and the jobs' own means."""
    rows, dropped = T.select(lines[(lines["side"] != "comparison") | lines["group"].isin(jobs)])
    used = sorted(rows.loc[rows["grp"] == "C", "group"].unique())
    assert used == sorted(jobs) and not [x for x in dropped if x[0] in ("C", TREATED)], (used, dropped)
    values = T.values(rows)
    return T.gaps(values)[TREATED], values["C"]


def step(by_june):
    return np.mean([by_june[j] for j in L.POST[TREATED]]) - np.mean([by_june[j] for j in L.PRE[TREATED]])


def pct(x):
    return 100 * (math.exp(x) - 1)


def main():
    a = L.args("PWM step 17: the gain by kind of comparison job, not scored")
    lines = T.load(L.paths(a.root)["out"])[0]
    every = sorted(lines.loc[lines["side"] == "comparison", "group"].unique())
    assert every == sorted(SHOP_AND_FOOD + CLERKS_AND_DRIVERS), every

    bad = 0
    print("Landscape's gain in bottom pay, June 2009-2014 to 2017-2019 and 2022, per cent")
    for name, jobs, printed in (("all eight comparison jobs, as sealed", every, "24.6"),
                                ("the five shop and food jobs alone", SHOP_AND_FOOD, "19.3"),
                                ("clerks and drivers alone (three jobs)", CLERKS_AND_DRIVERS, "33.9")):
        gap, _ = series(lines, jobs)
        got = f"{pct(step(gap)):.1f}"
        bad += got != printed
        print(f"  {name:<40}{got:>6}   the article prints {printed:>5}   from {step(gap):.4f} in logs"
              f"{'' if got == printed else '   DOES NOT MATCH'}")

    print("\nNot in the article: each comparison job's bottom pay before (mean of logs, S$) and its growth, per cent")
    for job in SHOP_AND_FOOD + CLERKS_AND_DRIVERS:
        _, own = series(lines, [job])
        before = math.exp(np.mean([own[j] for j in L.PRE[TREATED]]))
        print(f"  {job[2:]:<40}{before:>8,.0f}{pct(step(own)):>8.1f}")

    if bad:
        sys.exit(f"STOPPED: {bad} figure(s) do not match the article")
    print("\nAll 3 figures match the article.")


if __name__ == "__main__":
    main()
