"""Run: python3 12_era_pvalues.py   (after 02_clean.py, which builds analysis.csv)

Prints the p-values in "Estimates era by era" on the COE quota page, each beside its estimate.
Written on 2 January 2027, after the results were known: 05_chartdata.py fits the same models
but prints only the estimates. Same model here: year fixed effects inside each era, Newey-West
errors with 8 lags. Stops with an error if a figure no longer matches the page.
"""
import sys

import pandas as pd
import statsmodels.formula.api as smf

# era, then (estimate, p) for Category A and for Category B, as the page prints them
PAGE = [("2010-2013 quota crunch", 2010, 2013, ("-0.59", "0.000"), ("-0.94", "0.007")),
        ("2014-2019 normalisation", 2014, 2019, ("-0.23", "0.000"), ("-0.19", "0.020")),
        ("2020-2022 covid", 2020, 2022, ("-0.43", "0.000"), ("-0.77", "0.000")),
        ("2023-2026 record highs", 2023, 2026, ("+0.14", "0.251"), ("+0.25", "0.113"))]

df = pd.read_csv("analysis.csv")
bad = 0


def check(words, got, page):
    global bad
    bad += got != page
    print(f"  {words:<52}{got:>7}   page: {page:>6}{'' if got == page else '   DOES NOT MATCH'}")


for era, first, last, *page in PAGE:
    for cat, (beta, p) in zip("AB", page):
        d = df[(df.cat == cat) & df.year.between(first, last)]
        m = smf.ols("ln_p ~ ln_q + C(year)", data=d).fit(cov_type="HAC", cov_kwds={"maxlags": 8})
        check(f"{era}, Category {cat}, estimate", f"{m.params['ln_q']:+.2f}", beta)
        check(f"{era}, Category {cat}, p", f"{m.pvalues['ln_q']:.3f}", p)
        if (cat, first) == ("A", 2023):
            check('"with a p-value of 0.25" (Category A, 2023 to 2026)', f"{m.pvalues['ln_q']:.2f}", "0.25")

if bad:
    sys.exit(f"STOPPED: {bad} figure(s) do not match the page")
print("All figures match the page.")
