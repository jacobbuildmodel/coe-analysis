# RESULTS: CDC vouchers and hawker food prices

Written by `13_results.py` from `out/`, which the sealed scripts wrote (`bash cdc/run_all.sh`). Tests, lines, title and sentences as sealed in `THESIS.md` (seal commit 8e9d09f, 4 December 2026); data retrieved 5 December 2026 (`raw/RETRIEVED.txt`), SingStat table M213751 to October 2026. Every number below is in a file under `out/`, named beside it.

## The sealed title and sentences (`out/headline.txt`, picked and filled by `11_tests.py`)

**Hawker prices did not average 0.5 points above usual against restaurants at 5 CDC voucher launches**

> At the five CDC voucher launches outside January (December 2021, May 2022, June 2024, May 2025 and June 2026), hawker prices rose by an average of 0.26 per cent against restaurant prices (SingStat's restaurants, cafes and pubs and its fast-food restaurants, averaged) from the month before each launch to the month after, compared with an average rise of 0.02 per cent in the same months of the years before the scheme (2005 to 2020 for December, 2005 to 2021 for May and June): 0.24 percentage points more than usual, below the 0.5-point step fixed in advance as the smallest that matters, so the thesis held.
>
> A difference this large or larger turns up in 8.4 per cent of comparisons drawn from the same months of the years before the scheme (p = 0.084), so no step showed beyond the usual swings; the test sees a step of 0.42 percentage points four times in five.
>
> At the two January launches without a GST rise (January 2025 and January 2026), the test was not scored: it would catch an average step of 0.5 percentage points only 45 per cent of the time, short of the 80 per cent required. The title covers only the five launches outside January.

## Controls and tests (`out/tests.csv`)

| | What was sealed | Statistic | Sealed line | Result | Confidence at seal |
|---|---|---|---|---|---|
| C1 | Control: electricity tariff months show larger steps than other months | 0.0000 | p < 0.05 | **PASS** | not a prediction |
| C2 | Control: the GST rises of January 2023 and 2024 show in restaurant prices | 0.0044 | p < 0.05 | **PASS** | not a prediction |
| T1 | The average step at the five launches outside January is below 0.5 percentage points | 0.2378 | below 0.5 | **HOLDS** | 70% |
| T2 | That average is not in the top 5 per cent of the earlier years' draws (p at or above 0.05) | 0.0835 | p >= 0.05 | **HOLDS** | 55% |
| T3 | The average step at the two January launches without a GST rise is below 0.5 percentage points | 0.0853 | below 0.5 | **NOT SCORED** | 60% |
| T4 | January 2027 is not above the largest January excess of 2006 to 2021 | not yet in the data | at or below 0.8438 (see T4's line, below) | **PENDING** | 90% |

- C2: mean excess +1.398 pp; placebo draws 225 (exact).
- T1: scored; S +0.238 pp; p 0.0835; q95 +0.287; gate D detection 0.929; smallest step seen 4 times in 5 0.415 pp; placebo draws 1336336 (exact); launches 5.
- T3: gate D: cannot see a 0.5 pp step; S +0.085 pp; p 0.3580; q95 +0.498; gate D detection 0.453; smallest step seen 4 times in 5 0.706 pp; placebo draws 256 (exact); launches 2.
- T2 reads the same average as T1. Beside it, as THESIS section 7 requires, A5 (each window less its own earlier pace; reported, not scored): S +0.221 pp; p 0.0709.
- T3 is not scored: Gate D (THESIS section 4, step 6) needs a detection rate of at least 0.80 and T3's is 0.453. Its measured average (+0.0853) is therefore not a result, and THESIS section 5 bars reporting it as "no link".

## Scorecard

- Scored: T1 T2 (2); held: 2.
- T1: HOLDS; confidence at seal 70%.
- T2: HOLDS; confidence at seal 55%.
- T3: VOID on the site's record (Jacob's ruling, 11 December 2026): not scored by the sealed gate, so it stays in the record, out of the count and the Brier score; confidence at seal 60%.
- T4: PENDING; confidence at seal 90%.
- Held 2 of 2 scored, against an expected 1.25 (the sum of the confidences of the scored tests). The seal's 2.75 of 4 counted all four.
- Brier score: 0.146 (mean over the scored tests; a test that is not scored or is pending drops out, THESIS section 6).

## T4's line, published before January 2027 (`out/t4_line.csv`)

T4 fails only if the excess of the January 2027 window (2026 Dec to 2027 Feb) is above **0.8438 percentage points**, the excess of January 2008: the largest of the 16 placebo January excesses of 2006 to 2021, each measured against the mean of the other 15 (THESIS section 4, step 5). It holds at or below that number. Scored when the February 2027 index is published (23 March 2027 on SingStat's calendar); void if no tranche for all households is issued in January 2027.

| Placebo January | Window | Excess, percentage points |
|---|---|---|
| 2006 | 2005-12 to 2006-02 | +0.3333 |
| 2007 | 2006-12 to 2007-02 | -0.1076 |
| 2008 | 2007-12 to 2008-02 | +0.8438 (the line) |
| 2009 | 2008-12 to 2009-02 | -0.8512 |
| 2010 | 2009-12 to 2010-02 | -0.0957 |
| 2011 | 2010-12 to 2011-02 | -0.1520 |
| 2012 | 2011-12 to 2012-02 | +0.6654 |
| 2013 | 2012-12 to 2013-02 | -0.2224 |
| 2014 | 2013-12 to 2014-02 | +0.3311 |
| 2015 | 2014-12 to 2015-02 | -0.1172 |
| 2016 | 2015-12 to 2016-02 | -0.2977 |
| 2017 | 2016-12 to 2017-02 | +0.0582 |
| 2018 | 2017-12 to 2018-02 | +0.2053 |
| 2019 | 2018-12 to 2019-02 | -0.1883 |
| 2020 | 2019-12 to 2020-02 | -0.0618 |
| 2021 | 2020-12 to 2021-02 | -0.3431 |

The same line under each of T4's six sealed alternatives, fixed by the same years of data:

| Specification | Placebo Januaries | Line, percentage points | Set by January |
|---|---|---|---|
| main | 16 | +0.8438 | 2008 |
| A1 | 16 | +1.8122 | 2008 |
| A2 | 16 | +0.9923 | 2007 |
| A3a | 16 | +1.0982 | 2006 |
| A3b | 16 | +1.7421 | 2012 |
| A4 | 12 | +0.7088 | 2012 |
| A5 | 15 | +1.0099 | 2008 |

## Alternative specifications (`out/alternatives.csv`; reported beside the tests, never a second verdict)

- T1: main HOLDS; 6 of 8 alternatives give the same result.
- T2: main HOLDS; 6 of 8 alternatives give the same result.
- T3: main NOT SCORED; 6 of 6 alternatives give the same result.
- T4: main PENDING; 6 of 6 alternatives give the same result.

How to read the counts:

- T1 and T2, 6 of 8. The two that differ (A1, the longer window; A2, All Items as the comparison) are NOT SCORED, not FAILS: on those specifications the test would see a 0.5-point step less than four times in five, so they neither confirm nor contradict the result. No alternative gives FAILS.
- T3, 6 of 6: all six are also NOT SCORED. The count says the alternatives cannot see the step either. It is not support for anything.
- T4, 6 of 6: all six are PENDING, like the main specification. The count says nothing yet.

| Test | Spec | Objection answered | Result | Average excess, pp | p | Detection rate | Same as main |
|---|---|---|---|---|---|---|---|
| T1 and T2 | main | main specification | HOLDS | +0.238 | 0.0835 | 0.929 | yes |
| T1 and T2 | A1 | the window is too short | NOT SCORED | +0.251 | 0.1303 | 0.655 | no |
| T1 and T2 | A2 | the comparison rows are substitutes and some take vouchers | NOT SCORED | -0.053 | 0.5897 | 0.672 | no |
| T1 and T2 | A3a | the geometric mean of two rows hides one of them (restaurants only) | HOLDS | +0.159 | 0.1909 | 0.854 | yes |
| T1 and T2 | A3b | the geometric mean of two rows hides one of them (fast food only) | HOLDS | +0.317 | 0.0508 | 0.849 | yes |
| T1 and T2 | A4 | the placebo years hold a GST rise and the pandemic | HOLDS | +0.221 | 0.1052 | 0.915 | yes |
| T1 and T2 | A5 | a fixed pre-2022 baseline ignores the trend | HOLDS | +0.221 | 0.0709 | 0.962 | yes |
| T1 and T2 | A6 | the June 2026 launch followed an energy shock | HOLDS | +0.202 | 0.1283 | 0.851 | yes |
| T1 and T2 | A7 | the June 2024 launch came on the 25th | HOLDS | +0.232 | 0.0759 | 0.949 | yes |
| T3 | main | main specification | NOT SCORED | +0.085 | 0.3580 | 0.453 | yes |
| T3 | A1 | the window is too short | NOT SCORED | -0.114 | 0.5409 | 0.164 | yes |
| T3 | A2 | the comparison rows are substitutes and some take vouchers | NOT SCORED | +0.169 | 0.4008 | 0.367 | yes |
| T3 | A3a | the geometric mean of two rows hides one of them (restaurants only) | NOT SCORED | -0.030 | 0.4553 | 0.438 | yes |
| T3 | A3b | the geometric mean of two rows hides one of them (fast food only) | NOT SCORED | +0.199 | 0.3152 | 0.211 | yes |
| T3 | A4 | the placebo years hold a GST rise and the pandemic | NOT SCORED | +0.111 | 0.3379 | 0.646 | yes |
| T3 | A5 | a fixed pre-2022 baseline ignores the trend | NOT SCORED | +0.227 | 0.2699 | 0.422 | yes |

T2's result under each specification is in `out/alternatives.csv`; it is NOT SCORED where T1 is, and HOLDS elsewhere. The closest is A3b (fast food alone as the comparison): p 0.0508 against the line of 0.05.

## Each launch and payout (`out/launches.csv`; described, not scored: THESIS section 9)

| | Launch | Kind | Role | Window | Change of the hawker gap, per cent | Excess over the placebo years, pp |
|---|---|---|---|---|---|---|
| V1 | December 2021 | cdc_voucher | T1_T2 | 2021-11 to 2022-01 | 0.2720 | 0.6172 |
| V2 | May 2022 | cdc_voucher | T1_T2 | 2022-04 to 2022-06 | 0.4615 | 0.2619 |
| V3 | January 2023 | cdc_voucher | excluded_gst | 2022-12 to 2023-02 | -1.1301 | -1.0834 |
| V4 | January 2024 | cdc_voucher | excluded_gst | 2023-12 to 2024-02 | -1.0232 | -0.9766 |
| V5 | June 2024 | cdc_voucher | T1_T2 | 2024-05 to 2024-07 | -0.0364 | -0.0649 |
| V6 | January 2025 | cdc_voucher | T3 | 2024-12 to 2025-02 | 0.1825 | 0.2292 |
| V7 | May 2025 | cdc_voucher | T1_T2 | 2025-04 to 2025-06 | 0.1942 | -0.0055 |
| V8 | January 2026 | cdc_voucher | T3 | 2025-12 to 2026-02 | -0.1052 | -0.0586 |
| V9 | June 2026 | cdc_voucher | T1_T2 | 2026-05 to 2026-07 | 0.4089 | 0.3804 |
| V10 | January 2027 | cdc_voucher | T4 | 2026-12 to 2027-02 | not yet in the data |  |
| S1 | July 2025 | sg60_voucher | descriptive | 2025-06 to 2025-08 | -0.0452 | -0.0039 |
| K1 | September 2024 | cash_payout | descriptive | 2024-08 to 2024-10 | -0.6528 | -0.5773 |
| K2 | September 2026 | cash_payout | descriptive | 2026-08 to 2026-10 | -0.2766 | -0.2011 |

`excluded_gst`: the January 2023 and 2024 launches fell in the months GST rose; restaurants and fast-food chains charge GST and most hawkers do not, so the gap fell for a reason that is not the voucher. They are in no scored test and are used once, in control C2. `out/placebo_windows.csv` lists, for each T1 launch month, the same window in every placebo year (the open dots in `figs/cdc_chart1_launches.svg`).

## Added after the data was opened: an exploratory range, which scores nothing (`out/exploratory_range.csv`)

Written by `15_exploratory_range.py` on 12 December 2026 (`THESIS_ADDENDUM.md`, item 1). It is not sealed, it changes no test, line or verdict, and it covers only the five launches outside January. It reads the same 1336336 placebo averages that T1 and T2 are set against, every one counted.

| | From, pp | To, pp | On a S$5 plate, cents |
|---|---|---|---|
| Earlier years: the middle 90 per cent of averages of five (5th to 95th percentile) | -0.2376 | +0.2868 | -1.19 to +1.43 |
| The average launch step: 90 per cent interval | -0.0490 | +0.4754 | -0.25 to +2.38 |

- The interval inverts the placebo distribution: the estimate (+0.2378) less the 95th percentile, to the estimate less the 5th.
- It needs one assumption: without a launch step, the launch months would have behaved like the same months of the earlier years.
- It agrees with the sealed p of 0.0835 (one-sided, line 0.05): the estimate is below the 95th percentile, and the interval includes zero.

## What the result can bear (THESIS section 7, verbatim)

> The design leans toward finding nothing. It sees only a step in the launch month and the next, while vouchers are spent over as long as 18 months; row 1.11.3 includes food courts and coffee shops, and not every stall in it takes the vouchers; and a rise that also lifted restaurant and fast-food prices is differenced away. So "held" is weak evidence that vouchers leave hawker prices alone: it says no average launch step of 0.5 percentage points at the five launches, not no effect. "Failed" is the stronger result, and even then the index shows a step in the same months, not its cause. T4 is weaker still: one January can only show a step large enough to beat every January from 2006 to 2021. And no test here can see a slow rise spread over the months in which vouchers are spent, or a lasting shift since 2021 that every tranche shares. One case leans the other way: a steady rise of the gap after 2021 that has nothing to do with launches shows in every window, so T2 can fail with no launch step. A5 measures this; it is printed beside T2.

## Reproduce

```
python3 -m pip install -r cdc/requirements.txt
bash cdc/run_all.sh                    # synthetic suite, sealed steps 10 to 12, manifest check
python3 cdc/15_exploratory_range.py    # out/exploratory_range.csv (exploratory, scores nothing)
python3 cdc/13_results.py              # this file, out/t4_line.csv, out/placebo_windows.csv, the chart, CHECKSUMS.md5
```

An independent rebuild from THESIS.md, ALTERNATIVES.md, events.csv and the raw files alone, written without sight of these scripts and hashed before this pipeline was run on 8 December 2026, gave the same controls, verdicts, alternative counts, title and sentences. A few secondary figures differ slightly, because the sealed text allows two ways to scale an earlier pace and to read a percentile: C2's mean excess (1.398 here, 1.376 there), A5's figures, and A5's line for T4. No result changes.
