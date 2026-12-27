"""Checks added on 27 December 2026, after the piece was published. Exploratory.

They print the numbers that the page gained in its corrections of that date: other start years,
a trend inside each year, each category's own year effects, other stopping years, and the
direction of the year-to-year changes. Nothing here replaces 03 or 04.

    python3 11_later_checks.py

Category A before 2010: means of the 24 exercises a year in LTA's own result tables,
https://www.lta.gov.sg/content/dam/ltagov/who_we_are/statistics_and_publications/statistics/pdf/COE_Result_2005_2009.pdf
Taxis bid in Category A until August 2012, so those years are not quite the same category.
"""
import math

import numpy as np
import pandas as pd

BEFORE = {2005: (2436.58, 16550.79), 2006: (2476.50, 11187.17), 2007: (2299.71, 14101.13),
          2008: (2032.21, 12330.29), 2009: (1453.33, 11600.04)}   # quota, premium
ERAS = ((2010, 2013), (2014, 2019), (2020, 2022), (2023, 2026))


def ols(y, x):
    b = np.linalg.lstsq(x, y, rcond=None)[0]
    return b, y - x @ b


def errors(x, u, day, lags=8):
    """Newey-West over bidding days. With one row a day this is the usual formula; with two
    categories on the same day it also allows for the link between them."""
    s = np.zeros((day.max() + 1, x.shape[1]))
    np.add.at(s, day, x * u[:, None])
    m = s.T @ s
    for k in range(1, lags + 1):
        g = s[k:].T @ s[:-k]
        m += (1 - k / (lags + 1)) * (g + g.T)
    xx = np.linalg.pinv(x.T @ x)
    return np.sqrt(np.diag(xx @ m @ xx))


def dummies(k):
    return np.column_stack([(k == v).astype(float) for v in np.unique(k)])


def show(label, b, s):
    print(f"  {label:<44}{b:7.3f}   95% interval {b - 1.96 * s:.3f} to {b + 1.96 * s:.3f}")


def main():
    df = pd.read_csv("analysis.csv")
    a, b = (df[df["cat"] == c].reset_index(drop=True) for c in "AB")
    assert (a["month"] == b["month"]).all() and len(a) == 393
    qa, pa, ya = (a[k].to_numpy() for k in ("ln_q", "ln_p", "year"))
    day = np.arange(len(a))

    print("Category A, compared within each year")
    x = np.column_stack([qa, dummies(ya)])
    beta, u = ols(pa, x)
    se = errors(x, u, day)
    show("as published", beta[0], se[0])
    low = beta[0] - 1.96 * se[0]
    slope = np.column_stack([np.where(ya == y, day - day[ya == y].mean(), 0) / 10 for y in np.unique(ya)])
    xt = np.column_stack([qa, dummies(ya), slope])
    bt, ut = ols(pa, xt)
    show("with a trend inside each year", bt[0], errors(xt, ut, day)[0])
    within = ols(qa, dummies(ya))[1]
    left = ols(qa, np.column_stack([dummies(ya), slope]))[1]
    print(f"    that trend removes {100 * (1 - left @ left / (within @ within)):.0f}% of the quota's movement inside years")
    month = a["month"].str[5:7].astype(int).to_numpy()
    for label, g in (("half-year effects", ya * 10 + (month > 6)), ("calendar-quarter effects", ya * 10 + (month - 1) // 3)):
        xg = np.column_stack([qa, dummies(g)])
        bg, ug = ols(pa, xg)
        show(label, bg[0], errors(xg, ug, day)[0])
        print(f"    certificates for a premium 10% lower: +{100 * (math.exp(math.log(.9) / bg[0]) - 1):.0f}%")
    print(f"    with the trend: +{100 * (math.exp(math.log(.9) / bt[0]) - 1):.0f}%")
    halve = [math.exp(math.log(.5) / v) for v in (beta[0], low, beta[0] + 1.96 * se[0])]
    print("    to halve the premium: %.1f times (%.1f to %.0f)" % tuple(halve))

    print("\nCategory B against Category A, errors allowing for the same day")
    q, p = np.r_[qa, b["ln_q"]], np.r_[pa, b["ln_p"]]
    is_b, yy, dd = np.r_[np.zeros(393), np.ones(393)], np.r_[ya, ya], np.r_[day, day]
    xs = np.column_stack([q * is_b, q, is_b, dummies(yy)])
    bs, us = ols(p, xs)
    show("gap, shared year effects", bs[0], errors(xs, us, dd)[0])
    xo = np.column_stack([q * is_b, q, dummies(yy + 10000 * is_b)])
    bo, uo = ols(p, xo)
    show("gap, each category's own year effects", bo[0], errors(xo, uo, dd)[0])
    for lo, hi in ERAS:
        k = (yy >= lo) & (yy <= hi)
        gap = ols(p[k], np.column_stack([(q * is_b)[k], q[k], dummies((yy + 10000 * is_b)[k])]))[0][0]
        print(f"    {lo} to {hi}: gap {gap:+.2f}")

    year = a.groupby("year")[["quota", "premium", "bids_received"]].mean()
    q26, p26 = year.loc[2026, "quota"], year.loc[2026, "premium"]
    base = dict(BEFORE)
    base.update({y: (year.loc[y, "quota"], year.loc[y, "premium"]) for y in range(2010, 2026)})
    print("\nFrom each start year to 2026")
    print("  start   quota then   quota    premium   share of the log rise   slope that would explain it all")
    for y, (q0, p0) in sorted(base.items()):
        dq, dp = math.log(q26 / q0), math.log(p26 / p0)
        print(f"  {y}  {q0:10,.0f}  {100 * (q26 / q0 - 1):+6.0f}%  {100 * (p26 / p0 - 1):+7.0f}%"
              f"  {100 * beta[0] * dq / dp:14.1f}%  {dp / dq:22.2f}")
    print("\nFrom 2010 to each stopping year")
    for y in range(2017, 2027):
        dq, dp = (math.log(year.loc[y, k] / year.loc[2010, k]) for k in ("quota", "premium"))
        print(f"  {y}  quota {100 * (math.exp(dq) - 1):+5.0f}%  premium {100 * (math.exp(dp) - 1):+7.1f}%  share {100 * beta[0] * dq / dp:+7.1f}%")

    change = np.log(year).diff().dropna()
    same = change.index[change["quota"] * change["premium"] > 0]
    print(f"\nQuota and premium moved the same way in {len(same)} of {len(change)} year-to-year changes: {list(same)}")
    per = change.index[change["bids_received"] > change["quota"]]
    print(f"Bids per certificate rose in {len(per)} years: {list(per)}")
    print("  bids themselves rose in", [y for y in per if change.loc[y, "bids_received"] > 0])
    print("  the premium fell in", [y for y in per if change.loc[y, "premium"] < 0])


if __name__ == "__main__":
    main()
