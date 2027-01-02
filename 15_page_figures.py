"""Run: python3 15_page_figures.py   (after 02_clean.py, which builds analysis.csv; from any folder)

Prints 21 figures that two published pages give and no other script printed as they give them: COE win
rates (code in win-rate/) and motorcycle COEs (code in motorcycles/). Each is computed from analysis.csv
and shown beside the page's words. 13_page_figures.py does the same for four other pages.
Written on 2 January 2027, after the results were known. It tests nothing new and scores nothing.
Stops with an error if a figure no longer matches its page.

Methods are those of the scripts that made each page's results: win-rate/11_winrate.py (the win rate of
each exercise, averaged over the year), motorcycles/13_motorcycles.py (2022 against the 39 exercises
since January 2025) and 03_regress.py (the slope, year fixed effects). Where a page's words can be read
two ways, the page's own reading is checked and the other is printed under it, unchecked.
"""
import os
import sys

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

HERE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(HERE, "analysis.csv"))
df["rate"] = df.bids_success / df.bids_received
CATS = ["A", "B", "C", "D", "E"]
bad = rows = 0


def check(words, got, page, unrounded=""):
    global bad, rows
    rows += 1
    bad += got != page
    print(f"  {words:<76}{got:>8}   page: {page:>8}{'   from ' + unrounded if unrounded else ''}"
          f"{'' if got == page else '   DOES NOT MATCH'}")


def other(text):
    print(f"      not checked: {text}")


def each(values, form):
    return ", ".join(f"{c} {values[c]:{form}}" for c in CATS)


yearly = df.groupby(["cat", "year"])[["rate", "premium", "quota", "bids_received"]].mean()

# --------------------------------------------------------------- win rates
print("COE win rates (/economics/2026-09-05/), Category A unless another is named")
a = yearly.loc["A"]
full = a.loc[:2025]                                                 # 2026 stops in August
x = full.premium.max() / full.premium.min()
check('"the premium 3.4-fold", between the best and worst full years', f"{x:.1f}", "3.4",
      f"{x:.3f}: ${full.premium.max():,.0f} in {full.premium.idxmax()} over ${full.premium.min():,.0f} in {full.premium.idxmin()}")
other(f"with the part year 2026, which 11_winrate.py prints: {a.premium.max() / a.premium.min():.2f}")

bids = df[df.cat == "A"].groupby("year")[["bids_success", "bids_received"]].sum()
pooled = 100 * bids.bids_success / bids.bids_received
check('"just under half of all the bids entered that year won (49.9%)", 2013', f"{pooled[2013]:.1f}", "49.9",
      f"{bids.bids_success[2013]:,} of {bids.bids_received[2013]:,}")
other(f"the average of that year's exercises, which 11_winrate.py prints: {100 * a.rate[2013]:.1f}")

e = df[df.cat == "E"]
x = 100 * e.rate.mean()
check('"Open certificates are the hardest at 59%"', f"{x:.0f}", "59", f"{x:.3f}, which 11_winrate.py prints as 59.5")
other(f"of all Category E bids added together: {100 * e.bids_success.sum() / e.bids_received.sum():.1f}")


def spread(d):
    """Standard deviation over the mean: the premium's as a multiple of the win rate's."""
    return (d.premium.std() / d.premium.mean()) / (d.rate.std() / d.rate.mean())


x = spread(a)
check('"the yearly premium moves about five times as much as the yearly win rate"', f"{x:.0f}", "5", f"{x:.3f}")
other(f"without the part year 2026: {spread(full):.2f}")
x = spread(df[df.cat == "A"])
check('"Across single exercises it is about two and a half times"', f"{x:.1f}", "2.5", f"{x:.3f}")
s = {c: spread(yearly.loc[c]) for c in CATS}
check('"in every category: between three and seven times as much", yearly averages',
      f"{min(s.values()):.0f} to {max(s.values()):.0f}", "3 to 7", each(s, ".2f"))

change = a.diff().dropna()
rose = change[change.premium > 0]
quota_fell, rate_fell = rose[rose.quota < 0].index, rose[rose.rate < 0].index
check('"the nine years in which the average premium rose"', str(len(rose)), "9", ", ".join(map(str, rose.index)))
check('"in six of the nine years ... the quota per exercise fell"', str(len(quota_fell)), "6", ", ".join(map(str, quota_fell)))
x = 100 * (a.quota[2012] / a.quota[2011] - 1)
check('"though in 2012 by only 1%"', f"{-x:.0f}", "1", f"{x:+.3f}: {a.quota[2011]:,.1f} to {a.quota[2012]:,.1f}")
check('the win rate fell while the premium rose "in five of the nine years"', str(len(rate_fell)), "5", ", ".join(map(str, rate_fell)))
falls = -100 * rose.rate[rate_fell]
large, small = falls.reindex([2011, 2013, 2020]), falls.reindex([2022, 2026])     # the years the page names
check('"by 7 to 15 points in 2011, 2013 and 2020"', f"{large.min():.0f} to {large.max():.0f}", "7 to 15",
      ", ".join(f"{y} {v:.2f}" for y, v in large.items()))
check('"by about 1 point in 2022 and 2026 to August"', " and ".join(f"{v:.0f}" for v in small), "1 and 1",
      ", ".join(f"{y} {v:.2f}" for y, v in small.items()))
both = [y for y in rose.index if pooled.diff()[y] < 0]
other(f"with each year's bids added together instead of averaged by exercise: {len(both)} ({', '.join(map(str, both))})")

# -------------------------------------------------------------- motorcycles
print("\nMotorcycle COEs (/economics/2026-09-12/), to the 39 exercises since January 2025 unless a year is named")
now = df[df.year >= 2025].groupby("cat")[["quota", "bids_received", "premium"]].mean()
assert (df[df.year >= 2025].groupby("cat").size() == 39).all()


def since(year, column):
    """Per cent change from that year's average to the 39 exercises, by category."""
    return 100 * (now[column] / yearly[column].unstack()[year] - 1)


d = yearly.loc["D"]
below = {y: 100 * (1 - d.premium[y] / d.premium[2022]) for y in range(2023, 2027)}
late = [below[y] for y in (2024, 2025, 2026)]
check('"14% to 18% below its 2022 peak in 2024, 2025 and 2026 to August"', f"{min(late):.0f} to {max(late):.0f}", "14 to 18",
      ", ".join(f"{y} {below[y]:.1f}" for y in (2024, 2025, 2026)))
other(f"2023, which the sentence leaves out: {below[2023]:.1f}")

p21, b21 = since(2021, "premium"), since(2021, "bids_received")
check('"Measured from 2021 instead, the motorcycle premium is 6% higher"', f"{p21.D:.0f}", "6", f"{p21.D:+.3f}")
other(f"to full-year 2025 alone {100 * (d.premium[2025] / d.premium[2021] - 1):+.1f}, "
      f"to 2026 alone {100 * (d.premium[2026] / d.premium[2021] - 1):+.1f}")
check('from 2021, "motorcycle bids are still the only ones that did not grow"', ", ".join(b21[b21 <= 0].index), "D", each(b21, "+.1f"))
b19 = since(2019, "bids_received")
check('from 2019, "bids also fell in Categories B, C and E"', " ".join(b19[b19 < 0].index), "B C D E",
      each(b19, "+.1f") + "; \"also\" counts D, the motorcycles")

cars = yearly.bids_received.unstack()[[2021, 2022]].loc[["A", "B"]].sum()
x = now.bids_received[["A", "B"]].sum() / cars[2022]
check('"Car bids, Categories A and B together, roughly doubled", times', f"{x:.0f}", "2",
      f"{x:.3f}: {cars[2022]:,.0f} to {now.bids_received[['A', 'B']].sum():,.0f} an exercise")
other(f"from 2021 instead of 2022: {now.bids_received[['A', 'B']].sum() / cars[2021]:.2f} times")

beta = {c: smf.ols("ln_p ~ ln_q + C(year)", data=df[df.cat == c]).fit().params["ln_q"] for c in CATS}
quota = now.quota.D / d.quota[2022]
fall = -since(2022, "premium").D
alone = 100 * (1 - quota ** beta["D"])
check('the motorcycle quota "alone predicts a fall of about 6.5%"', f"{alone:.1f}", "6.5",
      f"{alone:.3f}: slope {beta['D']:.4f}, quota {100 * (quota - 1):+.2f}%")
check('"more than a third of the 17%"', "yes" if alone / fall > 1 / 3 else "no", "yes", f"{alone:.2f} of {fall:.2f}, {100 * alone / fall:.0f}%")
other(f"the same share in logs: {100 * beta['D'] * np.log(quota) / np.log(1 - fall / 100):.0f}%")

x = beta["D"] / beta["A"]
check('"more than twice the car one", "more than twice ... Category A"', "yes" if x > 2 else "no", "yes",
      f"{x:.2f} times: {beta['D']:.3f} over {beta['A']:.3f}")
other(f"against Category B, the larger cars: {beta['D'] / beta['B']:.2f} times")

up = since(2010, "premium")
check('since 2010 "a rise of nearly 600%, the largest of any category"', up.idxmax(), "D", each(up, "+.0f"))

if bad:
    sys.exit(f"STOPPED: {bad} of {rows} figures do not match the page")
print(f"\nAll {rows} figures match the pages.")
