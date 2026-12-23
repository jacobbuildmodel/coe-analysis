# Is the quota exogenous? The evidence

Script: `10_deregistration.py`. First written 22 August 2026. **Corrected 22 December 2026.**

The objection is the strongest one against the piece. The quota is built from
deregistrations, deregistration responds to price, so supply is not independent of the
thing it is meant to identify.

## What was wrong

The first version grouped bidding exercises by calendar quarter. LTA's bidding periods do not
follow it. They start in February, May, August and November, and from August 2010 to January
2014 they lasted six months. So a new announcement lands in the middle of a calendar quarter,
and its jump was counted as movement inside one announcement. `quota_periods.csv` lists every period, its announcement date
and its source.

Withdrawn, for Category A:

| | first version | corrected |
|---|---|---|
| Share of quota movement inside one announcement | 83% | **10%** |
| Beta comparing only quotas published together | -0.153 (0.050) | no usable estimate, see section 3 |
| Quota rise needed for a 10% price cut on that beta | 99% | withdrawn |
| "The true beta is somewhere around -0.15 to -0.30" | | withdrawn |

The first version said the conclusion "gets stronger when you take the objection seriously".
That is withdrawn too. What stands is section 4, which never used the grouping.

## What LTA's rules say

From LTA's quota announcement for August to October 2026, the quota is:

> "25% of the replacement COEs from vehicles deregistered in the twelve-month period from
> July 2025 to June 2026", plus a growth provision, plus adjustments for taxis, expired
> temporary COEs and the Early Turnover Scheme.

**The twelve-month window is recent.** LTA's annexes show what the quota was built from:

| Bidding periods | Deregistrations used |
|---|---|
| April 2010 to January 2014 | the previous six months |
| February 2014 to July 2022 | the previous quarter |
| August 2022 to January 2023 | half of the previous six months |
| February 2023 onwards | a quarter of the previous twelve months |

So before February 2023 a price shock would have reached the quota over a shorter span, and
been less diluted, than the twelve-month window suggests.

**The quota is announced before each period, and was raised twice part-way through.** From the
second exercise of May 2023 LTA raised Categories A and B, and for October 2023 it added 300
Category A certificates, in its words "to meet anticipated demand from car buyers". Each raise
came before the exercise it applied to, so the number is still fixed when the bids come in.

---

## 1. Most of the movement is between announcements

| Cat | sd of dln(q) | inside an announcement | between | share of variance inside | calendar quarter (withdrawn) |
|---|---|---|---|---|---|
| A | 0.0742 | 0.0261 | 0.1793 | **10%** | 83% |
| B | 0.0575 | 0.0225 | 0.1370 | 13% | 87% |
| C | 0.1656 | 0.0652 | 0.3941 | 13% | 96% |
| D | 0.0802 | 0.0476 | 0.1714 | 30% | 87% |
| E | 0.0922 | 0.0544 | 0.1977 | 29% | 82% |

Ignoring the two part-way raises gives 14%, 15%, 13%, 30% and 30%.

What does move inside an announcement is certificates left unused at one exercise, which
return to the quota two exercises later. Take those out and the remainder equals LTA's
announced half-month quota to within two certificates in 99% to 100% of the 385 exercises
checked. August to October 2020 is left out, because LTA set October lower than the two months
before it; with it in, Category D is 97%. Those
certificates depend on how earlier bids fell, so they are not a clean experiment either.

---

## 2. The channel is not ruled out

Change in log quota on change in log premium k exercises earlier. The deregistration window
closes about a month before a period begins, so an effect could show from about k = 3. The
first version tested k = 6 to 30 only.

| Joint test | A: F, p | B: F, p |
|---|---|---|
| lags 6 to 30, every second (first version) | 0.85, 0.61 | 1.03, 0.42 |
| lags 2 to 30, every second | 1.00, 0.45 | 1.37, 0.16 |
| lags 1 to 30, every one | 1.48, 0.06 | 1.85, 0.005 |

With ordinary standard errors the last row is 0.66 and 0.27; Newey-West joint tests of many
lags reject too often. The answer depends on the delays included.

An exploratory look, one row per LTA period (added after the results above were known): a
rise in the mean premium in one period goes with a smaller announced quota in the next, in all
five categories. For A the coefficient is -0.44 (0.14). Compared with sliding one series round
against the other, the p-value is 0.14 for A, 0.02 for B, 0.23 for C, 0.39 for D and 0.02 for
E. The price change one period *later*, which cannot have moved the quota, gives similar
figures for A and B. So this is a hint of feedback and no more.

The first version argued that a channel too small to detect is too small to bias beta much.
That does not follow from tests this weak, and it is withdrawn.

---

## 3. Beta cannot be tested inside one announcement

| Cat | year FE (reported) | announcement FE | p | period FE, ignoring the raises | calendar quarter (withdrawn) |
|---|---|---|---|---|---|
| A | -0.304 (0.069) | -0.396 (0.184) | 0.031 | -0.230 (0.147) | -0.153 (0.050) |
| B | -0.432 (0.124) | -0.044 (0.324) | 0.89 | -0.063 (0.283) | -0.155 (0.070) |
| C | -0.132 (0.024) | -0.266 (0.078) | 0.0007 | -0.262 (0.078) | -0.089 (0.030) |
| D | -0.703 (0.118) | -0.023 (0.140) | 0.87 | -0.003 (0.141) | -0.397 (0.098) |
| E | -0.384 (0.096) | +0.064 (0.117) | 0.59 | +0.065 (0.117) | -0.118 (0.054) |

This does not back up the year fixed-effects estimates and does not replace them. A stays
negative but moves between -0.23 and -0.40 on how two raises are handled. B, D and E cannot be
told from zero, and for D and E the 95% interval leaves out the year estimate. What varies
here is carried-over certificates (section 1). **No figure in this table is a stricter version
of -0.304.**

---

## 4. The bound that makes the direction argument almost unnecessary

Ask the inverse question. What value of beta would let the quota explain the price rise?

Category A, 2010 to 2026: log quota +0.482, log premium +1.352.

| For the quota to explain | beta would have to be |
|---|---|
| all of the rise | **+2.81** |
| half the rise | +1.40 |
| a quarter of the rise | +0.70 |
| none of it | 0.00 |

Every one of those is positive. A positive beta means issuing more certificates raises the
price, which no demand curve does. So for the conclusion to fail, the bias would have to
flip the sign and then carry it several times past zero. Feedback from deregistration cannot
do that in either direction.

This version of the argument does not depend on knowing the sign of the bias at all.

---

## 5. What is still yours

How far feedback bends beta, and in which direction. The chain to reason along:

> price shock, so owners hold cars longer, so fewer deregistrations, so a smaller quota in a
> later period

Then ask what that does to the covariance between log quota and log premium in a regression
of premium on quota, and whether it pushes the estimate away from zero or toward it. The first
version called its section 3 a strong hint about the answer. It is not one.

---

Sources: LTA, "Certificate of Entitlement (COEs) Quota for August 2026 to October 2026",
retrieved 22 August 2026; LTA, COE quota allocation annexes, April 2010 to 2025 and 2025
onwards, and the announcements listed in `quota_periods.csv`, read 22 December 2026.
