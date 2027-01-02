# COE analysis

Data and code behind the pieces on [The New Void Deck](https://jacobbuildmodel.github.io)
that started from Singapore's Certificate of Entitlement (COE) auction. Later pieces on road
pricing, low-paid wages and the exchange rate share the repository. One line per piece: its
article, then where its code is.

- [COE quota and premiums, 22 August 2026](https://jacobbuildmodel.github.io/economics/2026-08-22/)
  Code: the numbered scripts `01_` to `12_` in this folder.
- [COE bidding-round timing, 29 August 2026](https://jacobbuildmodel.github.io/economics/2026-08-29/)
  Code: the same numbered scripts.
- [COE win rates, 5 September 2026](https://jacobbuildmodel.github.io/economics/2026-09-05/)
  Folder: [`win-rate/`](win-rate/).
- [Motorcycle and car COE premiums, 12 September 2026](https://jacobbuildmodel.github.io/economics/2026-09-12/)
  Folder: [`motorcycles/`](motorcycles/).
- [COE, ERP and road crowding, 17 October 2026](https://jacobbuildmodel.github.io/economics/2026-10-17/)
  Folder: [`erp/`](erp/).
- [Low-paid wages and the Progressive Wage Model, 31 October 2026](https://jacobbuildmodel.github.io/economics/2026-10-31/)
  Folder: [`pwm/`](pwm/).
- [The Singapore dollar and the yen, 14 November 2026](https://jacobbuildmodel.github.io/economics/2026-11-14/)
  Folder: [`sgd/`](sgd/).
- [LTA's COE category consultation, 27 October 2026](https://jacobbuildmodel.github.io/decisions/lta-coe-categories/)
  An evidence note, not an article. Folder: [`lta-ab/`](lta-ab/).

Running the scripts in the order below reproduces every figure in the first three articles,
including all five SVGs (four in `figs/`, one in `win-rate/figs/`), from the raw file as downloaded. Nothing is hand-entered downstream
of `raw.csv`, with one exception added on 22 December 2026: `quota_periods.csv`, LTA's
bidding periods and announced quotas typed from its announcements, which only
`10_deregistration.py` reads. The later pieces sit in their own folders.

---

## The data

**Source:** COE Bidding Results / Prices, Land Transport Authority, published through data.gov.sg
**Dataset:** `d_69b3380ad7e51aff3a7dcc84eba52b8a`
**Page:** https://data.gov.sg/datasets/d_69b3380ad7e51aff3a7dcc84eba52b8a/view
**Retrieved:** 18 August 2026
**Coverage:** January 2010 to August 2026. 1,965 records, 393 bidding exercises per category.

`raw.csv` is that download, unmodified. Its MD5 is `7b68a001709821c71ece5b8ed209d4d3`.

**This is a fixed snapshot, not a live mirror.** The dataset was updated on 19 August 2026, the
day after this file was retrieved. Downloading it fresh today will not necessarily reproduce
the MD5 above, and that is the point: every figure in every article was computed from this
exact file, so it is committed here rather than fetched at run time. To check the analysis
against newer data, download the current file separately and compare, rather than replacing
`raw.csv`.

Columns: `month`, `bidding_no` (1 or 2), `vehicle_class` (Category A to E), `quota`,
`bids_success`, `bids_received`, `premium`.

Categories: A is smaller cars, B is larger and more powerful cars, C is goods vehicles and
buses, D is motorcycles, E is "Open" and usable for any vehicle, which in practice means it
gets bid up for large cars and arbitrages against B.

Licence and attribution are in `DATA_LICENCE.md`. Reuse of the raw file is subject to those
terms.

### Two corrections applied to the source file

Both were found by internal consistency checks and then verified against an independently
published result for the same bidding day before being changed. Both are values copied from
the row above.

| Where | LTA's file had | Corrected to | Why |
|---|---|---|---|
| 2010-01 exercise 2, Category D premium | 20,090 | **852** | Identical to Category C's premium in the same exercise. Motorcycle premiums either side were 889 and 852. |
| 2010-02 exercise 1, Category B quota | 1,154 | **693** | Identical to Category A's quota in the same exercise, and about 1.7 times Category B's neighbours. Produces the file's only exercise with fewer bids than certificates, which cannot happen above a reserve price. |

**Corrected at the source on 28 December 2026.** Both were reported to data.gov.sg on
27 December 2026, with a third from November 2026, which is after this study's data ends.
All three are now right in its file. `raw.csv` here is still the copy of 18 August 2026, so
`02_clean.py` still makes both corrections. It accepts the wrong value or the right one in
each cell, and stops at anything else. No result changes.

Five records were spot-checked against published figures and match exactly: four untouched
ones (2023-10 exercise 2 Category E at 158,004; 2025-09 exercise 2 Category A at 119,003;
2025-11 exercise 1 Category A at 110,002; 2010-02 exercise 1 Category A at 19,989) and the
corrected 2010-01 Category D at 852.

### One loading trap

`bids_success` and `bids_received` contain thousands separators in later rows, which silently
loads those columns as strings. `02_clean.py` strips the commas before coercing. Anyone
rebuilding this from scratch will hit it.

---

## Running it

```
pip install -r requirements.txt
bash run_all.sh
```

Or one at a time, in this order. Every script reads and writes in the working directory.

| Script | What it does | Reads | Writes |
|---|---|---|---|
| `01_explore.py` | Data quality pass. This is what found the two errors. Diagnostic only; `clean.csv` is a dead end that nothing downstream uses. | `raw.csv` | `clean.csv` |
| `02_clean.py` | Applies both corrections with assertions, strips thousands separators, builds logs and first differences | `raw.csv` | `analysis.csv` |
| `03_regress.py` | Four specifications from naive to defensible, the Category A against B test, era stability | `analysis.csv` | stdout |
| `04_decompose.py` | Splits the 2010 to 2026 price rise into the part quota explains and the residual. Policy arithmetic. | `analysis.csv` | stdout |
| `05_chartdata.py` | Chart data prep for an earlier exploratory viewer. Not used by the published figures. | `analysis.csv` | `chartdata.json` |
| `06_ev.py` | Event study on the May 2022 EV reclassification, plus placebo tests at fake break dates | `analysis.csv` | stdout |
| `07_av_benchmark.py` | Converts the estimated slope into the demand shift an autonomous-vehicle scenario would need | `analysis.csv` | stdout |
| `08_bidding_round.py` | First against second bidding exercise within a month. Fifteen sections including a drift test, a simulation placebo and an out-of-sample rule test. | `analysis.csv` | stdout |
| `09_figures.py` | Builds all four published SVGs | `analysis.csv` | `figs/*.svg` |
| `10_deregistration.py` | Whether the quota is exogenous. Variance decomposition by LTA announcement, lagged-price tests, announcement fixed effects, and a bound on how large the bias would have to be. Corrected 22 December 2026. | `analysis.csv`, `quota_periods.csv` | stdout |
| `11_later_checks.py` | Checks added after publication: other start and stopping years, a trend inside each year, each category's own year effects, the direction of yearly changes. Added 27 December 2026. | `analysis.csv` | stdout |
| `12_era_pvalues.py` | Prints the p-values in the COE quota page's table of estimates by era, and its "p-value of 0.25", beside the estimates. Added 2 January 2027. | `analysis.csv` | stdout |
| `13_page_figures.py` | Prints 29 smaller figures that the COE quota, COE timing, COE or ERP and CDC vouchers pages print and no other script did, each beside the page's words. Stops if one no longer matches. Added 2 January 2027; the seven counted from 2016 or 2019 on the COE quota page later that month. | `analysis.csv`, `quota_periods.csv`, `erp/out/annual.csv`, `cdc/THESIS.md` | stdout |
| `15_page_figures.py` | The same for the COE win rates and motorcycle COEs pages: 21 figures that the scripts in `win-rate/` and `motorcycles/` do not print as the page gives them, each beside the page's words. Stops if one no longer matches. Numbered after `motorcycles/14_figures.py`. Added 2 January 2027. | `analysis.csv` | stdout |

`02` must run before anything numbered higher. `03` through `13` are independent of each
other and can run in any order.

### Later pieces

Later pieces live in their own folders, listed at the top. `win-rate/` and `motorcycles/`
read the `analysis.csv` that `02_clean.py` builds in this directory, so run `02` first.
`erp/`, `pwm/`, `sgd/` and `lta-ab/` read their own `raw/` folders and have their own
`run_all.sh`; `erp/` and `lta-ab/` also cross-check against this directory's `raw.csv`.
`pwm/16_later_checks.py`, added 28 December 2026, is run by this directory's `run_all.sh`
and not by `pwm/run_all.sh`. It gives the range of 15 to 38 per cent, the seven other ways of
measuring the third bet, and five smaller statements that the wages article prints.
`pwm/17_by_kind_of_job.py`, added in January 2027 after the results, is run the same way. It gives landscape's
gain against the shop and food jobs alone and against the clerks and drivers alone.

One raw file and one cleaning step feed every analysis. A second repository would mean a
second copy of `raw.csv` to keep identical, and the two would drift the first time the
source file changed upstream.

### Checking your reproduction

| File | MD5 |
|---|---|
| `raw.csv` | `7b68a001709821c71ece5b8ed209d4d3` |
| `analysis.csv` | `4480189cd99b4514885185843ac5f2cc` |
| `quota_periods.csv` | `45ca0d487f12d7e7bd443df74f6c24a0` |

If `analysis.csv` matches, everything downstream will. The four SVGs in `figs/` are also
committed, so a rebuild can be diffed against them directly.

### Environment

Verified on Python 3.11.15 with pandas 3.0.2, numpy 2.4.4, statsmodels 0.14.6 and scipy
1.17.1. Nothing here uses a recent API, so older versions of pandas and statsmodels should
work. Only `08_bidding_round.py` needs scipy, for one binomial test.

---

## The headline results

Preferred specification is `ln(premium) ~ ln(quota) + C(year)` with Newey-West standard
errors at 8 lags, which is about four months at two exercises a month. Beta is the percentage
change in premium per 1% change in quota.

| Category | beta | 95% CI |
|---|---|---|
| A smaller cars | **-0.304** | [-0.440, -0.169] |
| B larger cars | **-0.432** | [-0.676, -0.189] |
| C goods vehicles | -0.132 | [-0.179, -0.084] |
| D motorcycles | -0.703 | [-0.935, -0.472] |
| E open | -0.384 | [-0.573, -0.195] |

Report beta rather than the implied elasticity. The reciprocal is unstable when beta is
small: one first-difference run, for Category B, produced a confidence interval from -162 to
-2.7, which is not a measurement of anything.

The decomposition, Category A, 2010 to 2026: quota up 62%, premium up 287%, and the quota
change alone predicts a fall of 13.6%. Cutting premiums 10% would take about 41% more
certificates.

**Corrected 22 December 2026.** Script `10` used to group exercises by calendar quarter, but
LTA's quota periods start in February, May, August and November (February and August while
they ran for six months, August 2010 to January 2014). Two results are withdrawn: that 83% of Category A quota movement falls inside
one announcement (it is 10%), and that beta is -0.153 comparing only quotas published
together. The 99% figure rested on that beta and is withdrawn with it. No other script used
the grouping. `notes/FINDINGS_EXOGENEITY.md` has the corrected account.

**Added 27 December 2026.** A blind rebuild reproduced the numbers above and found that the page
said more than they show. `11_later_checks.py` prints what the page now adds. The quota is up 62%
from 2010, but it is smaller than in every year from 2005 to 2009 and from 2015 to 2019; from any
of those years, at a beta of -0.304, it accounts for at most about a sixth of the premium's rise in
logs. With a trend allowed inside each year, beta falls to -0.11 and cannot be told from zero. The
gap between Categories B and A is -0.13, with an interval from -0.28 to +0.03, once each has its
own year effects. Two notes on the first chart are corrected: 2020 had 18 exercises, and 2013 was
an earlier peak in the premium, not one near the latest.

Fuller write-ups of what was tested, including the tests that found nothing, are in `notes/`.

---

## What is deliberately not here

**Working drafts and outlines.** Superseded by the published articles. A draft with known
errors sitting beside the corrected version only creates ambiguity about which is
authoritative.

**`figures.html`.** An early interactive viewer that consumes `chartdata.json`. It is not
produced by any script here, so including it would break the claim that running these in
order reproduces everything. `05_chartdata.py` is kept because it is part of the numbered
sequence, but nothing published depends on it.

**Generated intermediates.** `clean.csv` and `chartdata.json` are gitignored. They are
outputs, not inputs.

**Project planning notes.** Not part of the analysis.

---

## What this analysis does not do

It does not measure demand. It measures what supply explains and calls the remainder demand.
A residual has a size and it has contents, and measuring the first is not measuring the
second. Incomes, population, credit conditions, foreign buyers, changing preferences and
omissions all sit inside it together, and this data cannot separate them.

The relationship is not stable across time. Estimated within each era, beta is -0.59 in
2010 to 2013, -0.23 in 2014 to 2019, -0.43 in 2020 to 2022, and +0.14 in 2023 to 2026. The
last of those cannot be distinguished from zero, at p = 0.25.

Category E can be used for any vehicle except a motorcycle, which links it to A and B through arbitrage.
Treating the five categories as five independent markets overstates the precision of these
estimates.

`notes/FINDINGS_EXOGENEITY.md` covers the strongest objection, which is that the quota is
built from deregistrations and deregistration responds to price.

---

## How to cite

Each published piece has its own folder. Cite the article for what it found, and the
repository for the data and code.

| Folder | Piece | URL | Predictions sealed |
|---|---|---|---|
| root (`01_` to `12_`) | COE quota and premiums, 22 August 2026 | https://jacobbuildmodel.github.io/economics/2026-08-22/ | Not sealed (written before the sealed-prediction method) |
| root (`01_` to `10_`) | COE bidding-round timing, 29 August 2026 | https://jacobbuildmodel.github.io/economics/2026-08-29/ | Not sealed (written before the sealed-prediction method) |
| `win-rate/` | COE win rates, 5 September 2026 | https://jacobbuildmodel.github.io/economics/2026-09-05/ | Not sealed (written before the sealed-prediction method) |
| `motorcycles/` | Motorcycle and car COE premiums, 12 September 2026 | https://jacobbuildmodel.github.io/economics/2026-09-12/ | Not sealed (written before the sealed-prediction method) |
| `erp/` | COE, ERP and road crowding, 17 October 2026 | https://jacobbuildmodel.github.io/economics/2026-10-17/ | 26 September 2026 (`erp/THESIS.md`) |
| `pwm/` | Low-paid wages and the Progressive Wage Model, 31 October 2026 | https://jacobbuildmodel.github.io/economics/2026-10-31/ | 28 September 2026 (`pwm/THESIS.md`) |
| `sgd/` | The Singapore dollar and the yen, 14 November 2026 | https://jacobbuildmodel.github.io/economics/2026-11-14/ | 3 October 2026 (`sgd/THESIS.md`) |
| `lta-ab/` | LTA's COE category consultation, 27 October 2026 | https://jacobbuildmodel.github.io/decisions/lta-coe-categories/ | No predictions (an evidence note for LTA's consultation) |

A piece, with its title copied from the page you are citing:

> Ong, J. (2026, October 17). [Title as shown on the page]. *The New Void Deck*.
> https://jacobbuildmodel.github.io/economics/2026-10-17/

The repository:

> Ong, J. (2026). *COE analysis* [Computer software].
> https://github.com/jacobbuildmodel/coe-analysis

`CITATION.cff` holds the same metadata, and GitHub's "Cite this repository" button turns it
into APA and BibTeX. `.zenodo.json` carries it for a Zenodo archive of a future release.

---

## Licence

- **Code** (the `.py` and `.sh` scripts) is under the MIT licence: see `LICENSE`.
- **Text and figures** (the articles, write-ups and charts) are under
  [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0).
  Credit "Jacob Ong, The New Void Deck". Figures built from `raw.csv` also carry the
  attribution notice in `DATA_LICENCE.md`.
- **Data and third-party files** are covered by neither licence. `raw.csv` comes from
  data.gov.sg under the Singapore Open Data Licence version 1.0; `DATA_LICENCE.md` has the
  attribution wording, which also applies to `analysis.csv`. Other raw files, saved copies
  of government documents and web pages, and vendored fonts keep their sources' own terms.
  Where a folder has its own `raw/` folder, `raw/RETRIEVED.txt` records where each file came from.
