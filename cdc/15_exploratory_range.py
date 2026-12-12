"""
15_exploratory_range.py -- EXPLORATORY: how wide the usual swings are.

  python3 cdc/15_exploratory_range.py    (after run_all.sh, before 13_results.py)

Written on 12 December 2026, after the seal and after the data was opened. It
is exploratory: it scores nothing, changes no verdict and is not in
SEAL_MANIFEST.md. It reads only out/series.csv, events.csv and out/tests.csv,
and writes out/exploratory_range.csv.

Nothing is drawn in a new way. The placebo averages are the ones 11_tests.py
sets T1 and T2 against: cdclib.event_parts and cdclib.null_distribution, the
main specification, one earlier year per launch, each year less the mean of
the other years, every combination counted (exact, no random draws). Two
ranges are read from them, with the sealed code's own percentile rule
(inverted_cdf):

  placebo_average   the middle 90 per cent of the averages of five: the 5th
                    to the 95th percentile.
  launch_step       the 90 per cent interval for the average launch step, by
                    inverting that distribution: the estimate less the 95th
                    percentile, to the estimate less the 5th. It needs one
                    assumption: without a launch step, the launch months would
                    have behaved like the same months of the earlier years.

Only the five launches outside January (T1 and T2). No range is computed for
the January launches: T3 is void, and T4 has its own sealed line.
"""
import csv
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cdclib as L  # noqa: E402

LOW, HIGH = 0.05, 0.95
PLATE_CENTS = 500  # a S$5 plate


def main():
    series = L.load_series(HERE / "out" / "series.csv")
    launches = [(int(e["year"]), int(e["month"])) for e in L.load_events(HERE / "events.csv")
                if e["role"] == "T1_T2"]
    sealed = L.pooled(series, launches)
    rel = L.relative(series, L.HAWKER, L.COMPARISON)
    null, how, n = L.null_distribution([L.event_parts(rel, ym, 1, 1)[2] for ym in launches])
    q_low, q_high = (float(np.quantile(null, q, method="inverted_cdf")) for q in (LOW, HIGH))
    s = sealed["s"]

    # The same distribution and estimate as the sealed run, or stop.
    with open(HERE / "out" / "tests.csv", newline="", encoding="ascii") as f:
        t = {r["id"]: r for r in csv.DictReader(f)}
    if (f"{s:.4f}" != t["T1"]["value"] or f"{sealed['p']:.4f}" != t["T2"]["value"]
            or q_high != sealed["q95"] or how != "exact" or n != sealed["null_n"]
            or f"q95 {q_high:+.3f};" not in t["T1"]["note"]):
        sys.exit("15_exploratory_range.py: not the sealed run's distribution or estimate")
    # One-sided p above 0.05 means the estimate is below the 95th percentile
    # and the inverted interval includes zero.
    if not (s < q_high and s - q_high < 0 < s - q_low):
        sys.exit("15_exploratory_range.py: the ranges do not agree with the sealed p")

    rows = [("placebo_average", q_low, q_high), ("launch_step", s - q_high, s - q_low)]
    with open(HERE / "out" / "exploratory_range.csv", "w", newline="", encoding="ascii") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["range", "estimate_pp", "low_pp", "high_pp", "low_cents_s5", "high_cents_s5",
                    "draws", "how"])
        for name, lo, hi in rows:
            w.writerow([name, f"{s:.4f}", f"{lo:.4f}", f"{hi:.4f}", f"{lo * PLATE_CENTS / 100:.2f}",
                        f"{hi * PLATE_CENTS / 100:.2f}", n, how])
            print(f"{name}: {lo:+.4f} to {hi:+.4f} pp")
    print("wrote out/exploratory_range.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
