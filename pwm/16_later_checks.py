"""
16_later_checks.py -- results the published article added on 27 December 2026,
after the data was opened. NOT SCORED (THESIS_ADDENDUM.md item 13).

  A. The wider range for landscape's pay gain, "about 15 to 38 per cent".
     The estimate is the sealed T2 estimate. The sealed interval (HC1 with a
     normal critical value) rests on ten yearly points from one treated job.
     Four intervals made for so few points or for one treated job, all 90 per
     cent:
       1. classical standard error, t distribution with 8 degrees of freedom;
       2. Newey-West standard error with one lag, same t distribution;
       3. HC3 standard error, same t distribution;
       4. placebo jobs, after Conley and Taber (2011): each of the eight
          comparison jobs in turn is treated as if it had landscape's ladder,
          against the other seven. The interval is the estimate less the 95th
          and the 5th percentiles of those eight placebo effects.
     The range runs from the lowest lower end to the highest upper end.

  B. The third bet (T3, "the rest kept pace") measured seven other ways. The
     seven were written down on 27 December 2026 before any was run. T3 keeps
     its result if the shortfall is under the sealed line of 0.05.
       b  the comparison jobs' median pay instead of their 25th percentile
       c  basic pay instead of gross pay
       d  each comparison job left out in turn; kept only if all eight pass
       e  the start window without June 2010
       f  jobs weighted by the number of workers the survey covered
       g  averages of dollars instead of averages of logs
       h  the yearly trend over 2010-2019, times seven years
     (Letter a, the median including employer CPF, is check A2 of
     11b_postresults.py and was already on the page.)

  C. Five statements the article added the same day, which follow from the
     committed tables (this part was written on 30 December 2026):
       1. landscape's pay was "about 26 per cent below" the comparison jobs
          before its ladder and "about 8 per cent below" after: the mean gap
          over the before years and over the after years;
       2. the gap closed by "nearly the whole" of the gain between June 2015
          and June 2016: that year's step as a share of the T2 estimate, both
          in logs. The article gives no number, so the share is shown and not
          compared;
       3. a drift of "about 1.6 per cent a year" would bring the gain down to
          the 10.5 per cent line: (estimate - 0.10) / 7.5 years, the distance
          between the middles of the before and the after years;
       4. at "about 3 per cent a year" none would be left: estimate / 7.5;
       5. the middle landscape worker's basic pay was "6 to 12 per cent above"
          the first rung: median basic pay over the rung, in the after years.

The series come from the sealed functions of 11_tests.py. One value is read
from raw/ here: the basic pay of cashiers in June 2010 (S$1,000), which
10_load.py does not match because MOM spells the title differently in the
basic-pay table (THESIS_ADDENDUM.md item 12). Only way c uses it.

Reads ROOT/out/ (written by 10_load.py) and that one raw table. Writes
ROOT/later/range.csv, pace.csv and statements.csv, holds each figure as the
article prints it, and stops if a rounded result differs. No sealed number,
outcome or score is read back or changed.

  python3 pwm/16_later_checks.py              write the three tables
  python3 pwm/16_later_checks.py --checksums  the same, then rewrite
                                              pwm/later/CHECKSUMS.md5
  python3 pwm/16_later_checks.py --check      rebuild in memory and compare
                                              with the committed tables and
                                              checksums; writes nothing
"""
import csv
import hashlib
import importlib.util
import io
import math
import os
import sys

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

import pwmlib as L

TREATED = "landscape"
START, END = (2010, 2011, 2012), (2017, 2018, 2019)      # THESIS T3 windows
NO_NUMBER = "nearly the whole"                           # words, so not compared


def step(name):
    """Import a numbered script, so its functions are used and not copied."""
    spec = importlib.util.spec_from_file_location("step" + name[:2], os.path.join(L.PWM, name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T = step("11_tests.py")
LOAD = step("10_load.py")


def pct(x):
    return 100 * (math.exp(x) - 1)


# --------------------------------------------------------------- A. the range
def interval(gap, **fit):
    """Step in the gap after the ladder, with a 90 per cent t interval."""
    years = L.PRE[TREATED] + L.POST[TREATED]
    y = np.array([gap[j] for j in years])
    X = sm.add_constant(np.array([0.0] * len(L.PRE[TREATED]) + [1.0] * len(L.POST[TREATED])))
    m = sm.OLS(y, X).fit(**fit)
    q = stats.t.ppf(0.95, len(years) - 2)
    return m.params[1], m.params[1] - q * m.bse[1], m.params[1] + q * m.bse[1]


def step_size(series):
    return (np.mean([series[j] for j in L.POST[TREATED]]) -
            np.mean([series[j] for j in L.PRE[TREATED]]))


def the_range(lines):
    rows, _ = T.select(lines)
    gap = T.gaps(T.values(rows))[TREATED]
    est = step_size(gap)
    res = [["classical standard error, t(8)", *interval(gap)],
           ["Newey-West, 1 lag, t(8)", *interval(gap, cov_type="HAC", cov_kwds={"maxlags": 1}, use_t=True)],
           ["HC3, t(8)", *interval(gap, cov_type="HC3")]]
    comp = rows[rows["grp"] == "C"]
    placebo = {}
    for job in sorted(comp["group"].unique()):
        own = T.values(comp[comp["group"] == job])["C"]
        rest = T.values(comp[comp["group"] != job])["C"]
        placebo[job] = step_size({j: own[j] - rest[j] for j in own if j in rest})
    p5, p95 = np.percentile(list(placebo.values()), [5, 95])
    res.append(["placebo jobs (Conley and Taber)", est, est - p95, est - p5])
    return res, placebo


# ------------------------------------------------------------ B. the pace bet
def cashier_basic_2010(lines, raw):
    """The lines with the June 2010 cashier row's basic pay filled from MOM's table."""
    path, sheet, kind = LOAD.ows_files(L.guard(raw), 2010)[1]
    assert kind == "basic"
    rows, _ = LOAD.parse_ows(LOAD.read_sheet(path, sheet), kind)
    hit = [r for r in rows if r["code"] == "5230"]
    assert len(hit) == 1, "June 2010 basic table: code 5230 not found once"
    at = (lines["june"] == 2010) & (lines["code"] == "5230") & (lines["side"] == "comparison")
    assert at.sum() == 1 and lines.loc[at, "p25_basic"].isna().all()
    out = lines.copy()
    out.loc[at, "p25_basic"] = hit[0]["p25_basic"]
    return out


def the_pace(lines, lfs, raw):
    income = {int(r.year): float(r.median_excl_emp_cpf) for r in lfs.itertuples()}

    def comparison(measure="p25_gross", src=None, drop=None, **kw):
        rows, dropped = T.select(lines if src is None else src, measure=measure, drop_c=drop)
        assert not [d for d in dropped if d[0] == "C"], dropped
        return T.values(rows, measure, **kw)["C"]

    def shortfall(series, start=START):
        middle = {j: math.log(income[j]) for j in start + END}
        grew = lambda s: np.mean([s[j] for j in END]) - np.mean([s[j] for j in start])
        return grew(middle) - grew(series)

    main = comparison()
    jobs = sorted(lines.loc[lines["side"] == "comparison", "group"].unique())
    out_in_turn = {job: shortfall(comparison(drop=job)) for job in jobs}

    dollars = comparison(log=False)
    grew = lambda s: math.log(np.mean([s[j] for j in END])) - math.log(np.mean([s[j] for j in START]))
    in_dollars = grew(income) - grew(dollars)

    span = list(range(2010, 2020))
    slope = np.polyfit(np.array(span, float) - 2010,
                       [main[j] - math.log(income[j]) for j in span], 1)[0]

    ways = [
        ["b", "median pay of the comparison jobs", shortfall(comparison("med_gross"))],
        ["c", "basic pay instead of gross pay", shortfall(comparison("p25_basic", src=cashier_basic_2010(lines, raw)))],
        ["d", "each comparison job left out in turn (largest of eight)", max(out_in_turn.values())],
        ["e", "start window June 2011-2012", shortfall(main, start=(2011, 2012))],
        ["f", "weighted by workers covered", shortfall(comparison(weights=True))],
        ["g", "averages of dollars instead of logs", in_dollars],
        ["h", "yearly trend 2010-2019, times seven", -7 * slope]]
    return shortfall(main), ways, out_in_turn


# ------------------------------------------------------- C. five statements
def the_statements(lines):
    """Rows of (statement, value, rounded, what the article prints)."""
    rows, _ = T.select(lines)
    gap = T.gaps(T.values(rows))[TREATED]
    pre, post = L.PRE[TREATED], L.POST[TREATED]
    est = step_size(gap)
    apart = np.mean(post) - np.mean(pre)
    mine = lines[(lines["group"] == TREATED) & (lines["series"] == "main")].set_index("june")
    over = [100 * (float(mine.loc[j, "med_basic"]) / L.RUNG[TREATED][j] - 1) for j in post]
    out = []

    def add(name, value, printed, places=0):
        out.append([name, float(value), f"{value:,.{places}f}", printed])

    add("before the ladder, per cent below the comparison jobs", -pct(np.mean([gap[j] for j in pre])), "26")
    add("after the ladder, per cent below the comparison jobs", -pct(np.mean([gap[j] for j in post])), "8")
    add("June 2015 to June 2016, per cent of the gain", 100 * (gap[2016] - gap[2015]) / est, NO_NUMBER)
    add("landscape gross pay at the one-in-four mark, June 2015, S$", float(mine.loc[2015, "p25_gross"]), "1,009")
    add("landscape gross pay at the one-in-four mark, June 2016, S$", float(mine.loc[2016, "p25_gross"]), "1,300")
    add("years between the middles of the before and after years", apart, "7.5", 1)
    add("drift that brings the gain down to the line, per cent a year", pct((est - L.T2_SURVIVE) / apart), "1.6", 1)
    add("drift that leaves no gain, per cent a year", pct(est / apart), "3")
    add("middle worker's basic pay above the first rung, lowest year, per cent", min(over), "6")
    add("middle worker's basic pay above the first rung, highest year, per cent", max(over), "12")
    return out


# -------------------------------------------------------------------- output
def table(header, rows):
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows([["%.4f" % x if isinstance(x, float) else x for x in r] for r in rows])
    return buf.getvalue()


def md5(data):
    return hashlib.md5(data).hexdigest()


def main():
    a = L.args("PWM step 16: later checks, not scored",
               lambda p: (p.add_argument("--check", action="store_true"),
                          p.add_argument("--checksums", action="store_true")))
    P = L.paths(a.root)
    lines, lfs, _, _ = T.load(P["out"])

    intervals, placebo = the_range(lines)
    est = float(intervals[0][1])
    low, high = min(r[2] for r in intervals), max(r[3] for r in intervals)
    f = lambda kind, name, *v: [kind, name] + [float(x) for x in v] + [float(pct(x)) for x in v]
    rows = [f("interval", n, e, lo, hi) for n, e, lo, hi in intervals]
    rows.append(f("range", "lowest lower end to highest upper end", est, low, high))
    rows += [["placebo", job, float(v), "", "", float(pct(v)), "", ""] for job, v in placebo.items()]
    range_csv = table(["row", "name", "estimate", "low", "high", "estimate_pct", "low_pct", "high_pct"], rows)

    sealed, ways, out_in_turn = the_pace(lines, lfs, P["raw"])
    keep = lambda x: "yes" if x < L.T3_LINE else "no"
    rows = [["sealed", "as sealed (T3)", float(sealed), keep(sealed)]]
    rows += [[k, n, float(v), keep(v)] for k, n, v in ways]
    rows += [["d, one job", f"without {job[2:]}", float(v), keep(v)] for job, v in out_in_turn.items()]
    pace_csv = table(["way", "measure", "shortfall", "under_0.05"], rows)

    kept = [k for k, _, v in ways if v < L.T3_LINE]
    figures = [("landscape's gain, per cent", "%.1f" % pct(est), "24.6"),
               ("range, low end, per cent", "%.0f" % pct(low), "15"),
               ("range, high end, per cent", "%.0f" % pct(high), "38"),
               ("low end still above the 10.5 per cent line", str(low > L.T2_SURVIVE), "True"),
               ("other ways of measuring the pace bet", str(len(ways)), "7"),
               ("ways that keep the result", str(len(kept)), "3")]
    said = the_statements(lines)
    said_csv = table(["statement", "value", "rounded", "article_prints"], said)
    figures += [(name, got, printed) for name, _, got, printed in said if printed != NO_NUMBER]
    print(range_csv + "\n" + pace_csv + "\n" + said_csv)
    bad = 0
    for name, got, printed in figures:
        print(f"  {name}: {got}, the article prints {printed}")
        bad += got != printed
    if bad:
        sys.exit(f"STOPPED: {bad} figure(s) do not match the article")
    print(f"  kept by: {', '.join(kept)}. All {len(figures)} figures match the published article")

    script = open(os.path.abspath(__file__), "rb").read()
    files = {"later/range.csv": range_csv.encode(), "later/pace.csv": pace_csv.encode(),
             "later/statements.csv": said_csv.encode()}
    sums = "".join(f"{md5(d)}  {n}\n" for n, d in {"16_later_checks.py": script, **files}.items())
    sums_path = os.path.join(P["root"], "later", "CHECKSUMS.md5")
    if a.check:
        for name, data in files.items():
            if open(os.path.join(P["root"], name), "rb").read() != data:
                sys.exit(f"MISMATCH pwm/{name}: rebuilt table differs")
        if open(sums_path, encoding="utf-8").read() != sums:
            sys.exit("MISMATCH pwm/later/CHECKSUMS.md5")
        print("  pwm/later/ rebuilt and verified")
        return
    for name, data in files.items():
        L.write_text(os.path.join(P["root"], name), data.decode())
    if a.checksums:
        L.write_text(sums_path, sums)


if __name__ == "__main__":
    main()
