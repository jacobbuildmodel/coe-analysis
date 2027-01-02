# COE timing with results to December 2026

`raw.csv` is LTA's file on data.gov.sg (dataset d_69b3380ad7e51aff3a7dcc84eba52b8a), retrieved 1 January 2027: 2,010 records, January 2010 to
December 2026. Against the copy of 18 August 2026, 45 records are new and two cells differ, the two errors the source corrected on
28 December 2026. All 45 new premiums match LTA's own table (M11, COE Results 2025 to 2026).

To rerun, copy `02_clean.py` and `08_bidding_round.py` from the folder above into this one and run them in that order. They are
the same scripts that produce the results to July; only the data is newer. The output is `output_to_2026-12.txt`; `second_check.py` and
`second_check_rules.py` recompute the gaps, the halves and the fixed rule with separate code.

`three_results.py`, added 2 January 2027, prints the page's other three results of 1 January: the fixed rule in the five new months alone
($1,720, $4,483, $994), its percentages averaged month by month (-0.48, -0.89, -0.75), and the forecast's score without tied months (45 and 32 of 88).

## Printed sentences that describe July, not December

The script's closing summary and a few labels are fixed text, written for the data to July 2026. The tables above them are computed from
the new data. Where the two differ, the tables are right:

- "Categories B and E ... survives a Bonferroni correction", about 1.2% dearer. To December only Category E passes: B is 1.07%
  (p = 0.025) and E is 1.04% (p = 0.006), against a threshold of 0.010 (section 7).
- "insignificant for Cat A (p = 0.12)". To December it is 0.15 (section 4).
- "roughly $1,800" for perfect timing on a recent Category A certificate. To December it is about $1,965 (2023 to 2026).
- "first 98 months vs last 98 months". The label is fixed; the halves are cut at March 2018.
