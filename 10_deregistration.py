"""
Is the COE quota exogenous?

The objection, and it is the strongest one against the whole piece: the quota is
built from deregistrations, deregistration is a choice that responds to price,
so supply is not independent of the thing it is supposed to identify.

CORRECTED 22 December 2026. The first version grouped exercises by calendar
quarter (January, April, July, October). LTA's bidding periods do not start in
those months. They start in February, May, August and November (February and
August while periods ran six months, August 2010 to January 2014). A new
announcement therefore lands in the middle of a calendar quarter, and the first
version counted its jump as movement inside one. Its two results are withdrawn:

    withdrawn: 83% of Category A quota movement is inside one announcement
    withdrawn: beta is -0.153 comparing only quotas published together

quota_periods.csv now holds each period, when LTA announced it, the monthly
quota announced and the source. The script groups by that file.

What LTA does (August 2026 to October 2026 quota announcement):

    "25% of the replacement COEs from vehicles deregistered in the twelve-month
     period from July 2025 to June 2026", plus a growth provision, plus
     adjustments for taxis, expired temporary COEs and so on.

  1. The twelve-month window dates only from February 2023. LTA's annexes show
     shorter windows before: the previous six months (April 2010 to January
     2014), the previous quarter (February 2014 to July 2022) and half of the
     previous six months (August 2022 to January 2023).
  2. The quota is announced before each period. Twice LTA then raised it
     part-way through (from the second exercise of May 2023, and in October
     2023). Each raise came before the exercise it applied to.
  3. Certificates left unused at one exercise return to the quota two exercises
     later. That is nearly all the movement there is inside an announcement.

Sections
  1. How much of the quota's movement is inside one announcement?
  2. Does lagged premium predict quota at all, and at what horizon?
  3. Can beta be estimated inside one announcement?
  4. How large would the bias have to be to overturn the conclusion?
"""
import pandas as pd
import numpy as np
import statsmodels.formula.api as smf
import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv("analysis.csv")
df["date"] = pd.to_datetime(df["date"])
# One row of quota_periods.csv per announcement, in force from its first exercise.
qp = pd.read_csv("quota_periods.csv", dtype={"first_month": str, "period": str})
first = list(zip(qp.first_month, qp.first_exercise))
assert first == sorted(first), "quota_periods.csv must be in date order"
def row_for(month, exercise):
    return max(i for i, f in enumerate(first) if f <= (month, exercise))
df["row"] = [row_for(m, e) for m, e in zip(df.month, df.bidding_no)]
df["announcement"] = [f"{first[i][0]}-{first[i][1]}" for i in df.row]
df["period"] = [qp.period[i] for i in df.row]
# the first version's grouping, kept so the withdrawn numbers can be reproduced
df["calendar"] = df.date.dt.year.astype(str) + "Q" + df.date.dt.quarter.astype(str)
CATS = ["A", "B", "C", "D", "E"]
LAGS = 8

print("#" * 78)
print("# IS THE QUOTA EXOGENOUS?")
print("#" * 78)

# ---- 1. how the quota actually moves ----------------------------------------
print("\n" + "=" * 78)
print("1.  HOW MUCH DOES THE QUOTA MOVE, AND WHERE")
print("    Variation in the exercise-to-exercise change in log quota splits into:")
print("      inside   : both exercises fall under one LTA announcement")
print("      between  : a new announcement came in, where feedback could enter")
print("=" * 78)
def share_inside(s, group):
    same = s[group] == s[group].shift(1)
    inside, tot = s.loc[same, "dq"].dropna(), s.dq.dropna()
    return inside, s.loc[~same, "dq"].dropna(), inside.var() * len(inside) / (tot.var() * len(tot))
print(f"{'':<4}{'sd of':>9}{'sd inside':>11}{'sd between':>12}   share of variance inside one")
print(f"{'cat':<4}{'dln(q)':>9}{'':>11}{'':>12}{'announcement':>15}{'period':>9}{'calendar quarter':>19}")
for c in CATS:
    s = df[df.cat == c].sort_values("date").copy()
    s["dq"] = s.ln_q.diff()
    inside, between, share = share_inside(s, "announcement")
    print(f"{c:<4}{s.dq.std():>9.4f}{inside.std():>11.4f}{between.std():>12.4f}{share:>15.0%}"
          f"{share_inside(s, 'period')[2]:>9.0%}{share_inside(s, 'calendar')[2]:>19.0%}")
print("\n    announcement     : LTA's periods, with a new group at each part-way raise")
print("    period           : LTA's periods, ignoring the two part-way raises")
print("    calendar quarter : the first version's grouping, withdrawn")
print(f"    groups: {df.announcement.nunique()} announcements, {df.period.nunique()} periods, "
      f"{df.calendar.nunique()} calendar quarters")

print("\n    What moves inside an announcement. Quota less the certificates left")
print("    unused two exercises (one month) earlier should be half the monthly")
print("    quota LTA announced, which also checks the dates in quota_periods.csv:")
print(f"    {'cat':<4}{'within 2 of LTA':>17}{'N':>6}{'share of its movement inside':>31}")
for c in CATS:
    s = df[df.cat == c].sort_values("date").copy()
    s["announced_part"] = s.quota - (s.quota - s.bids_success).shift(2)
    s["lta_half"] = [qp["monthly_" + c][i] / 2 for i in s.row]
    # August to October 2020 is left out of the count: LTA lowered October by a
    # schedule published in advance, and the file holds the three-month average.
    d = s[s.period != "2020-08"].dropna(subset=["announced_part", "lta_half"])
    s["dq"] = np.log(s.announced_part).diff()
    s = s.dropna(subset=["dq"])
    same = s.announcement == s.announcement.shift(1)
    print(f"    {c:<4}{((d.announced_part - d.lta_half).abs() <= 2).mean():>17.1%}{len(d):>6}"
          f"{(s[same].dq ** 2).sum() / (s.dq ** 2).sum():>31.1%}")
print("    So inside an announcement almost nothing moves except carried-over")
print("    certificates, and those depend on how the bids fell a month before.")

# ---- 2. does price predict future quota? ------------------------------------
print("\n" + "=" * 78)
print("2.  DOES A PRICE SHOCK MOVE THE FUTURE QUOTA?")
print("    Regress the change in log quota on the change in log premium k")
print("    exercises earlier. Two exercises a month, so k = 6 is three months.")
print("    The deregistration window closes about a month before a period begins,")
print("    so an effect could appear from about k = 3. The first version tested")
print("    k = 6 to 30 (three to fifteen months) and left out the shortest delays,")
print("    where the shorter windows used before February 2023 put more weight.")
print("=" * 78)
for c in ["A", "B"]:
    s = df[df.cat == c].sort_values("date").reset_index(drop=True).copy()
    s["dq"] = s.ln_q.diff()
    s["dp"] = s.ln_p.diff()
    print(f"\n  Category {c}")
    print(f"    {'lag (exercises)':<18}{'months':>8}{'coef':>10}{'se':>9}{'p':>9}")
    for k in (2, 6, 12, 18, 24, 30):
        s[f"dp{k}"] = s.dp.shift(k)
        d = s.dropna(subset=["dq", f"dp{k}"])
        m = smf.ols(f"dq ~ dp{k}", data=d).fit(cov_type="HAC", cov_kwds={"maxlags": LAGS})
        star = " *" if m.pvalues[f"dp{k}"] < 0.05 else ""
        print(f"    {k:<18}{k/2:>8.0f}{m.params[f'dp{k}']:>10.4f}"
              f"{m.bse[f'dp{k}']:>9.4f}{m.pvalues[f'dp{k}']:>9.4f}{star}")

    # joint tests: the first version's, then two that add the shortest delays
    for k in range(1, 31):
        s[f"L{k}"] = s.dp.shift(k)
    for label, lags in (("lags 6 to 30, every second (first version)", range(6, 31, 2)),
                        ("lags 2 to 30, every second", range(2, 31, 2)),
                        ("lags 1 to 30, every one", range(1, 31))):
        d = s.dropna(subset=["dq"] + [f"L{k}" for k in lags])
        f = "dq ~ " + " + ".join(f"L{k}" for k in lags)
        fit = smf.ols(f, data=d)
        m = fit.fit(cov_type="HAC", cov_kwds={"maxlags": LAGS})
        ft = m.f_test(", ".join(f"L{k} = 0" for k in lags))
        total = sum(m.params[f"L{k}"] for k in lags)
        print(f"    {label:<44} F = {float(ft.fvalue):.2f}, p = {float(ft.pvalue):.4f}, "
              f"R2 = {m.rsquared:.3f}, sum = {total:+.3f}")
        print(f"    {'':<44} p with ordinary standard errors = {fit.fit().f_pvalue:.2f}")
print("\n    The answer depends on the delays included, and Newey-West joint tests of")
print("    many lags reject too often. This does not show that feedback is absent.")

print("\n    ADDED 22 DECEMBER 2026. Exploratory: written after the result above was")
print("    known. One row per LTA period: the change in the log announced quota on")
print("    the change in mean log premium one period earlier. 'shift p' compares the")
print("    coefficient with those from sliding the price series round against the")
print("    quota series. 'one after' uses the price change one period LATER, which")
print("    cannot have moved the quota: a similar figure there is a warning that")
print("    the two series rise and fall in long swings.")
print(f"    {'cat':<4}{'coef':>8}{'se':>7}{'p':>8}{'shift p':>9}{'N':>5}{'one after':>11}{'p':>8}")
for c in CATS:
    s = df[df.cat == c].sort_values("date")
    # the lowest exercise quota in a period stands for the announced quota
    g = s.groupby("period").agg(q=("quota", "min"), p=("ln_p", "mean"))
    g["dq"], g["dp"] = np.log(g.q).diff(), g.p.diff()
    out = []
    for lag in (1, -1):
        h = g.assign(x=g.dp.shift(lag)).dropna()
        m = smf.ols("dq ~ x", data=h).fit(cov_type="HAC", cov_kwds={"maxlags": 2})
        slope = lambda x: np.cov(x, h.dq)[0, 1] / np.var(x, ddof=1)
        null = [slope(np.roll(h.x.values, k)) for k in range(1, len(h))]
        out.append((m.params["x"], m.bse["x"], m.pvalues["x"],
                    np.mean(np.abs(null) >= abs(m.params["x"])), len(h)))
    a, b = out
    print(f"    {c:<4}{a[0]:>8.2f}{a[1]:>7.2f}{a[2]:>8.3f}{a[3]:>9.2f}{a[4]:>5}{b[0]:>11.2f}{b[2]:>8.3f}")
print("    Read it as a hint and no more: the sign is the one feedback would give")
print("    in every category, and the shift p clears 5% in two of the five.")

# ---- 3. beta inside one announcement -----------------------------------------
print("\n" + "=" * 78)
print("3.  CAN BETA BE ESTIMATED INSIDE ONE ANNOUNCEMENT?")
print("    A fixed effect for each announcement throws away every comparison that")
print("    crosses one. Section 1 shows what is left: almost only certificates")
print("    carried over from two exercises earlier.")
print("=" * 78)
GROUPS = [("year", "year (reported)"), ("announcement", "announcement"),
          ("period", "period"), ("calendar", "calendar (withdrawn)")]
print(f"{'cat':<4}{'N':>5}" + "".join(f"{label:>24}" for _, label in GROUPS))
for c in CATS:
    s = df[df.cat == c]
    line = f"{c:<4}{len(s):>5}"
    for g, _ in GROUPS:
        m = smf.ols(f"ln_p ~ ln_q + C({g})", data=s).fit(cov_type="HAC", cov_kwds={"maxlags": LAGS})
        cell = f"{m.params['ln_q']:+.3f} ({m.bse['ln_q']:.3f}) p={m.pvalues['ln_q']:.3f}"
        line += f"{cell:>24}"
    print(line)

print("\n    This does not back up the year fixed-effects estimates, and it does not")
print("    replace them. For A the estimate stays negative, with a standard error")
print("    more than two and a half times as large, and runs from -0.23 to -0.40 on")
print("    whether the two part-way raises start a new group. C stays negative. For")
print("    B, D and E it cannot be told from zero, and for D and E the 95% interval")
print("    leaves out the year estimate. What varies is not clean either:")
print("    carried-over certificates depend on earlier bids. No figure here is a")
print("    stricter version of -0.304, and none should be quoted as one.")

# ---- 4. how much bias would it take? ----------------------------------------
print("\n" + "=" * 78)
print("4.  HOW WRONG WOULD BETA HAVE TO BE?")
print("    The conclusion is that the quota does not explain the price rise.")
print("    Ask the inverse: what value of beta WOULD explain it?")
print("=" * 78)
a = df[df.cat == "A"].groupby("year").agg(q=("quota", "mean"), p=("premium", "mean"))
dlq = np.log(a.q.loc[2026] / a.q.loc[2010])
dlp = np.log(a.p.loc[2026] / a.p.loc[2010])
print(f"    Category A, 2010 to 2026:")
print(f"      change in log quota    {dlq:+.3f}   ({100*np.expm1(dlq):+.0f}%)")
print(f"      change in log premium  {dlp:+.3f}   ({100*np.expm1(dlp):+.0f}%)")
print(f"      estimated beta         -0.304")
for share, label in [(1.00, "all of the rise"), (0.50, "half the rise"),
                     (0.25, "a quarter of the rise"), (0.0, "none of it")]:
    need = share * dlp / dlq
    print(f"      for the quota to explain {label:<22} beta must be {need:+.2f}")
print("\n    A positive beta means issuing MORE certificates raises the price.")
print("    No demand curve does that. So the bias would have to do two things:")
print("    flip the sign, and then carry it several times past zero. Feedback")
print("    from deregistration cannot do either, whatever its direction.")

print("\n" + "=" * 78)
print("5.  WHAT THIS DOES AND DOES NOT SETTLE")
print("=" * 78)
print("""
    Settled: the headline conclusion is not sensitive to this. Section 4 shows
    the quota would need a large POSITIVE beta to explain the rise, and no
    amount of supply-side feedback produces that. Section 4 does not use the
    announcement dates.

    Not settled: how far feedback bends beta itself. The first version said the
    announcement schedule protected most of the estimate. It does not. About
    nine tenths of the movement in the Category A quota falls between
    announcements, where past prices can enter through deregistrations, and
    section 3 cannot stand in for it. So -0.304 is a comparison within each
    year, and neither the size nor the direction of any bias in it is known
    from this script.

    The chain to reason along:
      price shock  ->  owners hold cars longer  ->  fewer deregistrations
                   ->  smaller quota in a later period
    Then ask what that does to cov(ln_q, ln_p) in a regression of p on q, and
    whether it pushes the estimate away from zero or toward it.
""")
