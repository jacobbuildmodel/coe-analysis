"""Run: python3 timing_update/three_results.py   (from any folder; reads the raw.csv beside it)

Prints three results that the COE timing page gained on 1 January 2027 and no other script prints.
Written on 2 January 2027, after the results were known. The rules are those of 08_bidding_round.py:
the fixed rule is its section 15, the forecast its sections 9 and 12. Stops with an error if a
figure no longer matches the page.

Dollar averages are rounded as Python rounds them, an exact half going to the even number: the
averages for A and E are exactly 1,719.5 and 994.5, which the page prints as $1,720 and $994.
"""
import os
import sys

import numpy as np
import pandas as pd

raw = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw.csv"), thousands=",")
raw["cat"] = raw["vehicle_class"].str[-1]
both = raw.pivot(index=["cat", "month"], columns="bidding_no",
                 values=["premium", "quota", "bids_received"]).dropna()   # months with both exercises
bad = 0


def check(words, got, page):
    global bad
    bad += got != page
    print(f"  {words:<58}{got:>7}   page: {page:>6}{'' if got == page else '   DOES NOT MATCH'}")


def prices(cat, first, last):
    p = both.loc[cat]["premium"].loc[first:last]
    return p[1], p[2]


print('1. "In the five new months alone it did worse than a random pick in all three"')
print("   The fixed rule, August to December 2026: average paid above a random pick, $")
for cat, page in (("A", "1,720"), ("B", "4,483"), ("E", "994")):
    one, two = prices(cat, "2010-01", "2018-12")
    assert np.log(two / one).mean() > 0, "to 2018 the rule would not choose the first exercise"
    one, two = prices(cat, "2026-08", "2026-12")
    assert len(one) == 5
    check(f"Category {cat}", f"{(one - (one + two) / 2).mean():,.0f}", page)

print('\n2. "averaging each month\'s own percentage gives ... for the rule in A, B and E"')
print("   The fixed rule, January 2019 to July 2026: each month's price against a random pick, averaged, %")
for cat, page in (("A", "-0.48"), ("B", "-0.89"), ("E", "-0.75")):
    one, two = prices(cat, "2019-01", "2026-07")
    assert len(one) == 88
    check(f"Category {cat}", f"{100 * (one / ((one + two) / 2) - 1).mean():+.2f}", page)

print('\n3. "without them the scores are 45 and 32 of 88"')
print("   The forecast fitted on 2010 to 2018, January 2019 to July 2026: correct picks of 88")
for cat, page_all, page_without in (("A", "52.3", "45"), ("D", "37.5", "32")):
    c = both.loc[cat]
    one, two = np.log(c["premium"][1]), np.log(c["premium"][2])
    gap = two - one
    x = pd.DataFrame({"const": 1.0, "last_gap": gap.shift(1), "jump": one - two.shift(1),
                      "bids_per_certificate": c["bids_received"][1] / c["quota"][1]}).dropna()
    fit = np.linalg.lstsq(x.loc[:"2018-12"], gap[x.index].loc[:"2018-12"], rcond=None)[0]
    test = x.loc["2019-01":"2026-07"]
    assert len(test) == 88
    first_cheaper = gap[test.index] > 0
    right = (test @ fit > 0) == first_cheaper
    tied = gap[test.index] == 0
    check(f"Category {cat}, tied months that count as correct", str((right & tied).sum()), "1")
    check(f"Category {cat}, share correct with the tied month, %", f"{100 * right.mean():.1f}", page_all)
    check(f"Category {cat}, correct without it", str((right & ~tied).sum()), page_without)

if bad:
    sys.exit(f"STOPPED: {bad} figure(s) do not match the page")
print("\nAll figures match the page.")
