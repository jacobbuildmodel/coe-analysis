# THESIS ADDENDUM: cdc piece

THESIS.md is sealed at 8e9d09f (4 December 2026, Singapore time) and is never
edited. An analysis added after the seal is listed here, dated. It is reported,
not applied to the scoring.

## 1. An exploratory range for T1's average (12 December 2026, after the data was opened)

- **Added:** `15_exploratory_range.py`, which writes `out/exploratory_range.csv`,
  and a section of RESULTS.md that prints it.
- **What it computes:** the 5th and 95th percentiles of the placebo averages that
  T1 and T2 are already set against (sealed estimator, main specification, every
  combination counted), and the 90 per cent interval for the average launch step
  from inverting that distribution.
- **The assumption the interval needs:** without a launch step, the launch months
  would have behaved like the same months of the earlier years.
- **Why:** the seal fixed a line and a p-value, and no range.
- **What it changes:** nothing sealed. No test, line, verdict, confidence, title or
  sentence, and no score. No range is computed for the January launches.

## 2. The script that writes the results file (added 9 December 2026, listed here 28 December 2026)

- **Added:** `13_results.py`, in commit ccc4c49 on 9 December 2026, after the data
  was opened. It was not in `SEAL_MANIFEST.md`, and this file should have said so
  that day.
- **What it writes:** RESULTS.md; the chart; `CHECKSUMS.md5`; `out/t4_line.csv`,
  which works out T4's line by the rule in THESIS.md section 6; and
  `out/placebo_windows.csv`, which lists the earlier years each T1 launch month was
  compared with.
- **What it changes:** nothing sealed. The scripts that score T1 to T3 are in the
  manifest and unchanged. T4's rule was sealed; its number follows from the rule.
