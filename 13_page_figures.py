"""Run: python3 13_page_figures.py   (after 02_clean.py, which builds analysis.csv; from any folder)

Prints 29 figures that four published pages print and no other script did: COE quota, COE timing,
COE or ERP, and CDC vouchers. Each is computed from committed data and shown beside the page's words.
Written on 2 January 2027, after the results were known. It tests nothing new and scores nothing. The seven
figures counted from 2016 or 2019 on the COE quota page were added later in January 2027, also after the results.
Stops with an error if a figure no longer matches its page.

Methods are those of the scripts that made each page's results: 03 and 04 (the slope, year fixed
effects, and its interval), 06 (the fake break dates), 08 (the month's two exercises). Where a page's words can be read
two ways, the page's own reading is checked and the other is printed under it, unchecked.

Reads: analysis.csv, quota_periods.csv, erp/out/annual.csv (built by erp/10_load.py), and the
confidences in cdc/THESIS.md, which is sealed and only read.
"""
import os
import re
import sys

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

HERE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(HERE, "analysis.csv"))
bad = rows = 0


def check(words, got, page, unrounded=""):
    global bad, rows
    rows += 1
    bad += got != page
    print(f"  {words:<74}{got:>7}   page: {page:>6}{'   from ' + unrounded if unrounded else ''}"
          f"{'' if got == page else '   DOES NOT MATCH'}")


def other(text):
    print(f"      not checked: {text}")


# ---------------------------------------------------------------- COE quota
print("COE quota (/economics/2026-08-22/), Category A")
a = df[df.cat == "A"]
model = smf.ols("ln_p ~ ln_q + C(year)", data=a).fit(cov_type="HAC", cov_kwds={"maxlags": 8})      # as in 03
beta, (nearest, steepest) = model.params["ln_q"], sorted(model.conf_int().loc["ln_q"], reverse=True)
quota, premium = (a.groupby("year")[c].mean() for c in ("quota", "premium"))


def implied(start, end):
    """Per cent change in the premium that the change in the average quota implies on its own."""
    return 100 * ((quota[end] / quota[start]) ** beta - 1)


print(f"  slope {beta:.4f}; average quota 2010 {quota[2010]:,.1f}, 2016 {quota[2016]:,.1f}, "
      f"2024 {quota[2024]:,.1f}, 2025 {quota[2025]:,.1f}, 2026 {quota[2026]:,.1f}")
x = implied(2010, 2026)
check('"What the quota change alone predicts", 2010 to 2026, %', f"{x:+.1f}", "-13.6", f"{x:+.3f}")
check('"a premium about 14% lower than in 2010"', f"{-x:.0f}", "14", f"{-x:.3f}")
x = implied(2010, 2025)
check('"-12.7% predicted", stopping in 2025', f"{x:+.1f}", "-12.7", f"{x:+.3f}")
x = 100 * (quota[2025] / quota[2024] - 1)
check('"Between 2024 and 2025 the Category A quota rose 24.5%"', f"{x:.1f}", "24.5", f"{x:.3f}")
x = implied(2024, 2025)
check('"on this estimate alone implies a premium 6.5% lower"', f"{-x:.1f}", "6.5", f"{-x:.3f}")
other(f"with the slope rounded to {beta:.3f} and whole-number quotas it is "
      f"{100 * (1 - (round(quota[2025]) / round(quota[2024])) ** round(beta, 3)):.2f}")
x = 100 * (premium[2025] / premium[2024] - 1)
check('"Premiums rose 13.7%"', f"{x:.1f}", "13.7", f"{x:.3f}")
x = implied(2016, 2026)
check('"from the 2016 peak it implies a premium only about 16% higher"', f"{x:.0f}", "16", f"{x:.3f}")
top = a.loc[a.quota.idxmax()]
other(f"from the single highest exercise ({top.quota:,} in {top.month}) instead of the 2016 average: "
      f"{100 * ((quota[2026] / top.quota) ** beta - 1):.1f}")

low = a.loc[a.quota.idxmin()]
q = pd.read_csv(os.path.join(HERE, "quota_periods.csv"))
starts = q.groupby("period").first_month.min().sort_values()        # a part-way raise stays in its period
swing = starts[(starts > starts[starts <= low.month].max()) & (starts <= top.month)]
inside = 1 + len(swing)                                             # and the period the low falls in
check(f'"The swing spans twelve bidding periods", {low.month} to {top.month}', str(inside), "12")
other(f"counting only the changes of period between the two ends: {len(swing)}")


def share(slope, start, end):
    """Per cent of the premium's rise, in logs, that the change in the average quota accounts for."""
    return 100 * slope * np.log(quota[end] / quota[start]) / np.log(premium[end] / premium[start])


print("\n  From 2016, the year with the largest average quota since 2010, to 2023 (added later in January 2027)")
assert quota.idxmax() == 2016
x = 100 * (1 - quota[2023] / quota[2016])
check('"From 2016 ... to 2023, the quota fell 69%"', f"{x:.0f}", "69", f"{x:.3f}, {quota[2016]:,.1f} to {quota[2023]:,.1f}")
x = share(beta, 2016, 2023)
check('"about half of the premium\'s rise, measured in logs (55%"', f"{x:.0f}", "55", f"{x:.3f}")
for words, slope, page in (('"... 31% ..."', nearest, "31"), ('"... to 79% across the 95% interval"', steepest, "79")):
    x = share(slope, 2016, 2023)
    check(words, f"{x:.0f}", page, f"{x:.3f}, at a slope of {slope:.4f}")
for words, end, page in (('"The share depends on the years chosen: from 2016 it is 94% to 2022 ..."', 2022, "94"),
                         ('"... and 37% to 2024"', 2024, "37")):
    x = share(beta, 2016, end)
    check(words, f"{x:.0f}", page, f"{x:.3f}")
x = share(beta, 2019, 2023)
check('"and from 2019 to 2023 it is 20%"', f"{x:.0f}", "20", f"{x:.3f}")
other("the same share to 2023 from the two start years between: "
      + ", ".join(f"{start} {share(beta, start, 2023):.0f}" for start in (2017, 2018)))
other("the same share from 2016 to the last two years: "
      + ", ".join(f"{end} {share(beta, 2016, end):.0f}" for end in (2025, 2026)))

print('\n  The fake break dates: the table under "Fake break", effect in %')
w = df[df.cat.isin(["A", "B"])].pivot(index=["month", "bidding_no"], columns="cat", values="premium").reset_index()
w["ln_ratio"], w["t"], w["year"] = np.log(w.A / w.B), np.arange(len(w)), w.month.str[:4].astype(int)
for fake, page in (("2016-05", "+0.7"), ("2018-05", "-5.5"), ("2019-05", "+9.6"),
                   ("2021-05", "-21.1"), ("2023-05", "+2.6"), ("2024-05", "+3.4")):
    d = w[(w.year - int(fake[:4])).abs() <= 2].assign(post=lambda d: (d.month >= fake).astype(int))
    log = smf.ols("ln_ratio ~ post + t", data=d).fit().params["post"]
    check(f"break at {fake}", f"{100 * np.expm1(log):+.1f}", page, f"log shift {log:+.4f}")

# --------------------------------------------------------------- COE timing
print("\nCOE timing (/economics/2026-08-29/), results to July 2026")
both = df.pivot(index=["cat", "month"], columns="bidding_no", values="premium").dropna()   # months with both exercises
assert both.index.get_level_values("month").max() == "2026-07"
for cat, words, page in (("A", '"the first exercise was the cheaper one in 52 of 88 months"', "52"),
                         ("B", '"(55 in B"', "55"), ("E", '"57 in E)"', "57")):
    p = both.loc[cat].loc["2019-01":]
    assert len(p) == 88
    check(f"{words}, {cat}", str((p[1] < p[2]).sum()), page, f"2019-01 to 2026-07, ties {(p[1] == p[2]).sum()}")


def foresight(first):
    """What always picking the cheaper exercise saves against a random pick, %: two ways to average."""
    p = both.loc["A"].loc[first:]
    pick, best = p.mean(axis=1), p.min(axis=1)
    return 100 * (1 - best.mean() / pick.mean()), 100 * (1 - best / pick).mean(), (pick - best).mean()


ratio, monthly, dollars = foresight("2023-01")
check('perfect foresight, "1.85% over 2023-26"', f"{ratio:.2f}", "1.85", f"${dollars:,.0f} saved on average")
other(f"averaging each month's own percentage over 2023-26: {monthly:.2f}")
ratio, monthly, dollars = foresight("2010-01")
check('"averaging each month\'s own percentage gives 2.5% for perfect foresight"', f"{monthly:.1f}", "2.5", f"{monthly:.3f}")
other(f"average saving over average premium, 2010-26, which 08_bidding_round.py prints: {ratio:.2f}")

# --------------------------------------------------------------- COE or ERP
print("\nCOE or ERP (/economics/2026-10-17/), 2005 to 2017")
y = pd.read_csv(os.path.join(HERE, "erp", "out", "annual.csv")).set_index("year").loc[2005:2017]
moves = []
for road in ("expressway", "arterial"):
    s = y[f"speed_{road}"]
    moves.append(s[2017] - s[2005])
    print(f"  peak-hour speed, {road:<11} start {s[2005]:.1f}   end {s[2017]:.1f}   difference {moves[-1]:+.1f} km/h")
within = max(abs(m) for m in moves) < 3
check('"peak speeds changed by less than 3 km/h" (title), "within 3 km/h"', "yes" if within else "no", "yes",
      f"largest {max(abs(m) for m in moves):.1f}")
for road in ("expressway", "arterial"):
    gap = y[f"speed_{road}"] - y[f"speed_{road}"][2005]
    far = gap.abs().idxmax()
    other(f"furthest from the 2005 speed in any year to 2017, {road}: {gap[far]:+.1f} km/h in {far}")
km = y.km_per_car
fall = 1 - km[2017] / km[2005]
check('"Each car was driven about a fifth less"', f"1/{1 / fall:.0f}", "1/5",
      f"{km[2005]:,.0f} to {km[2017]:,.0f} km, {-100 * fall:+.1f}%")

# ------------------------------------------------------------- CDC vouchers
print("\nCDC vouchers (/economics/2026-12-12/)")
with open(os.path.join(HERE, "cdc", "THESIS.md"), encoding="utf-8") as fh:
    sealed = [int(c) for c in re.findall(r"^\*\*Confidence at seal: (\d+)%\*\*", fh.read(), flags=re.M)]
assert len(sealed) == 4, f"expected four sealed confidences in cdc/THESIS.md, read {sealed}"
check('"2.75 of 4 predictions expected to hold"', f"{sum(sealed) / 100:.2f}", "2.75",
      " + ".join(f"{c}%" for c in sealed) + ", read from cdc/THESIS.md")

if bad:
    sys.exit(f"STOPPED: {bad} of {rows} figures do not match the page")
print(f"\nAll {rows} figures match the pages.")
