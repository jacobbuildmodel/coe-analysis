# COE timing with results to December 2026

`raw.csv` is LTA's file on data.gov.sg (dataset d_69b3380ad7e51aff3a7dcc84eba52b8a), retrieved 1 January 2027: 2,010 records, January 2010 to
December 2026. Against the copy of 18 August 2026, 45 records are new and two cells differ, the two errors the source corrected on
28 December 2026. All 45 new premiums match LTA's own table (M11, COE Results 2025 to 2026).

To rerun, copy `02_clean.py` and `08_bidding_round.py` from the folder above into this one and run them in that order. Nothing in either was
changed. The output is `output_to_2026-12.txt`; `second_check.py` and
`second_check_rules.py` recompute the gaps, the halves and the fixed rule with separate code.
