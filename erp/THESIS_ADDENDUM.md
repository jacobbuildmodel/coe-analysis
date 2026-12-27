# THESIS ADDENDUM -- ERP piece

THESIS.md is sealed at commit `6d2a345` (md5 `2f99e6513de2f5ebe7f578e6a5650f50`)
and is not edited. This file holds what was learned or decided after the seal.
**Nothing here changes a score in RESULTS.md.** Each item says whether it was
written before or after results were seen.

## 26 September 2026 -- written AFTER results were seen

### 1. T3: the bias named at the seal ran the other way

THESIS T3 named private-hire cars as a bias that would push toward FAIL if they
grew in the low-premium years, and Jacob's reason for his 20% confidence rested
on that ("they grew in the cheaper-COE years"). E3 shows the opposite: hire and
rental cars grew by 54,736 over the seven high-premium years and by 5,591 over
the seven low-premium years (RESULTS.md, T3). The bias pushed toward PASS, and
T3 failed anyway. The call was right; the stated mechanism was not.

What does line up with the split is time. All seven high-premium years fall in
2011-2017, and km per car fell in every year from 2007 to 2016. The
researcher's proposal named a slow secular fall as the main risk; the split
cannot separate the premium from that drift. Reported, not re-scored.

A second observation, not checkable from here: E2's cars row is recorded to the
kilometre for 2005-2009 (for example 20,603) and in round hundreds from 2010
(for example 19,100). That looks like a change in how the survey figure was
published, and it falls one year before the high-premium half begins. The E2
page notes could not be read (data.gov.sg refuses this sandbox). If a method
break is confirmed, T3's comparison crosses it. Reported, not re-scored.

### 2. T1: rounding in E1 after 2019, and the edge convention

E1 is recorded to one decimal for 2004-2019 and in whole km/h for 2020-2025.
The sealed text says "within 20-30 km/h" without saying whether 30 itself is
inside. `11_tests.py` reads the band as closed (30.0 is inside), a convention
fixed after the seal and stated in RESULTS.md. Under it, arterial 2017 (30.0),
2022 (30) and 2024 (30) are inside. Read as open, or if the rounded 2022 and
2024 values were above 30 before rounding, up to three more arterial years
would count as above the band. T1 is FAIL under every reading: 2016 (30.4) and
2023 (31) are above 30 whatever the convention or rounding.

### 3. The PENDING items of THESIS section 10, item 9

- **The band's history.** The MOT page (E6) and the ITF paper of 2020 (E5) state
  45-65 km/h on expressways and 20-30 km/h on arterial roads; no LTA release in
  `raw/` (June 2018 onward) states a different band. T1 was scored against those
  bands in every year, as sealed. No change found; none applied.
- **The speed measure LTA compares with the band.** Still not documented in any
  file in `raw/`. The ITF paper says LTA "has generally not published technical
  information on how ERP charges are determined". Open.
- **E1 method notes.** Not read; the data.gov.sg page is unreachable from this
  sandbox. The change to whole numbers in 2020 (item 2) is the only visible
  sign of a change. Open.

### 4. E8 and E8b disagree in one cell

For 2008 arterial lane-km, E8 (the data.gov.sg CSV) has 2932 and E8b (LTA's PDF)
has 2923. The other 19 cells of the ten overlapping years agree. E8 was used, as
sealed. The T2 sensitivity with E8b's value moves the arterial elasticity from
0.254 to 0.252 (RESULTS.md, T2 sensitivities).

### 5. Conventions fixed in code after the seal

- The 90 per cent intervals use statsmodels' default with HC1 errors, which is
  the normal critical value. With t critical values the T4 arterial interval
  still excludes zero, so T4 is MIXED either way.
- The annual premium is the mean over months of the mean over that month's
  exercises (section 4's "months with no bidding left out"). E4b and E4
  (`../raw.csv`) agree to the dollar for every year 2010-2025, so this choice
  does not move the T3 split or T4.
- "Cars" is E3's category "Cars and Station-wagons" in full: private, company,
  tuition, off-peak, private-hire and rental cars. Taxis and tax-exempted
  vehicles are separate categories in E3 and are not included.

### 6. Reasons against outcomes, for the scorecard

- T1 (35%, FAIL): Jacob's reason ("one fast year on the main roads breaks it,
  even if the control is working") describes what happened: the failure is on
  the fast side, on arterial roads.
- T2 (65%, PASS): held on both road classes, though the arterial slope is
  positive and gives way to the time trend when one is added.
- T3 (20%, FAIL): outcome as expected, mechanism not (item 1).
- T4 (70%, MIXED): the reason ("little left to explain") held for expressways
  and not for arterial roads, where the premium's interval excludes zero.

### 7. E1's averaging period, and one figure LTA printed differently

From the method-note lookup recorded in `raw/RETRIEVED.txt` (commit `e6d1a25`),
still written AFTER results were seen:

- LTA's *Statistics in Brief 2008* says traffic speed is "averaged over the
  period of financial year (April-March)"; the 2015 edition says "averaged over
  the period of January-December". The E1 series therefore switched from
  financial-year to calendar-year averages at some point between those editions,
  and LTA does not publish when. Neither the data.gov.sg page nor any LTA
  document found mentions it, or any rounding change in E1 or E2. The switch
  moves the window each annual figure covers by three months; it does not
  change what any test compares, and no score changes.
- *Statistics in Brief 2015* prints the 2013 expressway peak speed as 61.6 km/h;
  the data.gov.sg file (E1) has 61.4. Both are inside the 45-65 km/h band, and
  2013 is a scored expressway year for T1, so T1's expressway result is the same
  under either figure. E1 was used, as sealed. No score changes.

## 27 December 2026 -- written AFTER results were seen

Items 8 to 12 come from a check of the published article against its sources.
**No prediction, confidence, outcome, score or verdict changes.** The items
above are left as they were written; where one of them is wrong, the item below
says so.

### 8. T5 leg (b): records of ERP before 2018 do exist

THESIS T5 says that annual ERP revenue and the gantry count by year do not
exist "for most years from a primary source", and RESULTS.md repeats that leg
(b) was "untestable, as sealed". For the gantry count that is untrue, and dated
rates from before 2018 survive as well:

- LTA DataMall, "Road Facilities", gives the number of ERP gantries for every
  year from 1998: 33 in 1998, 48 in 2005, 69 in 2010 and 78 in every year from
  2016 to 2025 (LTA's older file on data.gov.sg gives 77 for 2016). The file
  inside the download is dated 28 April 2026, before the seal.
- LTA's own rate tables survive in the Internet Archive. One, captured on 4 July
  2012, is headed "With Effect From 1 November 2010 to 6 February 2011" and
  gives a dollar rate for each gantry and time. LTA news releases of September
  2005 and 30 January 2008 also open.
- `raw/e5_nlb_erp_developments.pdf`, held here since before the seal, lists
  dated ERP changes from 1999 to 2008. `raw/RETRIEVED.txt` says that releases
  from before 2018 need another archived index, so the search was known to be
  unfinished.

Leg (b) was not tested; it was not untestable. No year-by-year series of rates
has been built from these pieces. No scored test uses an ERP rate or a gantry
count, and the verdict rule reads T1 and T2 only, so nothing scored changes.

### 9. E2: the mileage figures are exact for 2005 only

Item 1 says that E2's cars row is recorded to the kilometre for 2005-2009 and in
round hundreds from 2010. That is wrong. Only 2005 is exact (20,603 for cars),
for all six vehicle types in the file; every figure from 2006 is a round
hundred. The change therefore falls between 2005 and 2006, inside T3's
low-premium half, and not "one year before the high-premium half begins". Why
the figures change is still not documented.

### 10. T3: hire and rental cars over the low-premium years

Item 1 and RESULTS.md give a growth of 5,591 over the seven low-premium years.
`11_tests.py` adds up only the years in which the number rose, so the fall of
1,603 in 2018 is left out. The net change over the low-premium years that can be
measured is 3,988 (2005 has no earlier count). The figure for the high-premium
years, 54,736, is not affected: the number rose in all seven. The bias still
pushed toward PASS, and T3 still failed. `11_tests.py` and `out/` are unchanged;
RESULTS.md carries a dated note.

### 11. The speed measure LTA compares with the band

Item 3 says that this is not documented in any file in `raw/`. It is, in
`raw/e5_nlb_erp_developments.pdf`: "since July 2008, LTA has used the 85th
percentile speed method to measure actual traffic conditions". LTA's release of
30 January 2008 announces the change. E1, which T1 scores, is an average speed,
so from 2008 T1 sets the band beside a different measure from the one LTA uses.
LTA's measure is the speed that at least 85 per cent of motorists reach, so it
is normally lower than an average. T1 was scored on E1 as sealed. LTA's 2013
master plan says that it will continue to use the measure; whether it does
today was not confirmed.

### 12. COE premiums from 2010 were already known before the seal

THESIS section 5 lists the speeds seen before the seal, and `office/SEAL.txt`
says that no data value from E4b had been opened. Neither says that the COE
premiums for 2010 onwards were already known: they are in `../raw.csv`, in this
repository since 24 August 2026, and match E4b to the dollar for every year from
2010 to 2025. The premium is an input to T3 and T4. What those tests predict,
kilometres per car and peak speed, was not in that file.
