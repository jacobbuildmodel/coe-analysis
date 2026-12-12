"""
13_results.py -- RESULTS.md, T4's line and the one chart, from out/ only.

  bash cdc/run_all.sh                    (the sealed steps 10 to 12 write out/)
  python3 cdc/15_exploratory_range.py    (12 December 2026: out/exploratory_range.csv)
  python3 cdc/13_results.py              (this file)

Written after the seal and after the data was opened (9 December 2026). It is
not in SEAL_MANIFEST.md and changes no sealed file. It computes no test: every
verdict, title and sentence is read from what the sealed scripts wrote
(out/tests.csv, out/alternatives.csv, out/launches.csv, out/headline.txt).
Two things are computed here, both with the sealed estimator (cdclib.py) and
both reported, never scored:

  out/t4_line.csv          T4's line (THESIS section 6): the 16 placebo January
                           excesses of 2006 to 2021 (section 4, step 5), the
                           largest of which is the line January 2027 is set
                           against. 11_tests.py computes the same number
                           (null_max) but prints it only once the 2027 window
                           is in the data; the thesis promises it "when the
                           data is opened, before January 2027".
  out/placebo_windows.csv  each T1 launch month's placebo years, one line per
                           year: the dots behind the launches in the chart.

Also writes figs/cdc_chart1_launches.svg, RESULTS.md and CHECKSUMS.md5.
Standard library and cdclib only. Pure ASCII output, LF line endings.
"""
import csv
import hashlib
import importlib.util
import pathlib
import sys
import textwrap

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cdclib as L  # noqa: E402

_spec = importlib.util.spec_from_file_location("alts12", HERE / "12_alternatives.py")
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)

OUT, FIGS = HERE / "out", HERE / "figs"
SEAL = "8e9d09f"
MONTH = ["", "January", "February", "March", "April", "May", "June", "July",
         "August", "September", "October", "November", "December"]
# Jacob's confidences, copied from THESIS.md section 6 (set by him on 28
# November 2026). Nothing here sets or changes one.
CONFIDENCE = {"T1": 70, "T2": 55, "T3": 60, "T4": 90}
WHAT = {
    "C1": "Control: electricity tariff months show larger steps than other months",
    "C2": "Control: the GST rises of January 2023 and 2024 show in restaurant prices",
    "T1": "The average step at the five launches outside January is below 0.5 percentage points",
    "T2": "That average is not in the top 5 per cent of the earlier years' draws (p at or above 0.05)",
    "T3": "The average step at the two January launches without a GST rise is below 0.5 percentage points",
    "T4": "January 2027 is not above the largest January excess of 2006 to 2021",
}
# C2's mean excess in the independent rebuild (pp), printed beside this run's in RESULTS.md's last paragraph.
REBUILD_C2_MEAN = "1.376"
WORD = {"HOLDS": "held", "FAILS": "failed", "NOT SCORED": "not scored",
        "PENDING": "pending", "PASS": "passed", "FAIL": "failed"}


def record_status(result):
    """The status on the site's record, apart from the sealed verdict (Jacob's ruling, 11 December 2026).

    A test the sealed gate does not score is recorded as void, as the record's earlier voids were
    (16 November 2026): it stays in the public record, out of the count of resolved predictions and
    out of the Brier score. The verdict itself (out/tests.csv, written by the sealed scripts) is
    unchanged and is printed as it stands everywhere else in RESULTS.md.
    """
    if result == "NOT SCORED":
        return ("VOID on the site's record (Jacob's ruling, 11 December 2026): not scored by the sealed "
                "gate, so it stays in the record, out of the count and the Brier score")
    return result


def read(name):
    with open(OUT / name, newline="", encoding="ascii") as f:
        return list(csv.DictReader(f))


def write_csv(name, fields, rows):
    with open(OUT / name, "w", newline="", encoding="ascii") as f:
        w = csv.DictWriter(f, fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"wrote out/{name}")


def note_value(note, key):
    """A figure from a tests.csv note, e.g. 'gate D detection 0.929'."""
    part = note.split(key, 1)[1].strip().split(";")[0].split()[0]
    return float(part)


def ym(y, m):
    return f"{y}-{m:02d}"


# ---------------------------------------------------------------- computed
def t4_lines(series):
    """The placebo January excesses (leave-one-out, THESIS section 4 step 5)
    for the main specification and for T4's six alternatives. January 2021 is
    used only as a handle on the calendar month: event_parts returns the
    placebo years' own excesses whatever the launch year."""
    rows, lines = [], []
    specs = [("main", {})] + [(c, A.ALTS[c][1]) for c in A.PER_TEST["T4"]]
    for code, kw in specs:
        rel = L.relative(series, L.HAWKER, kw.get("comps", L.COMPARISON))
        post = kw.get("post", 1)
        _, _, loo, years = L.event_parts(rel, (2021, 1), 1, post,
                                         kw.get("drop_years", ()), kw.get("detrend", False))
        top = max(loo)
        for y, x in zip(years, loo):
            b, e = L.add((y, 1), -1), L.add((y, 1), post)
            rows.append(dict(spec=code, placebo_january=y, window=f"{ym(*b)} to {ym(*e)}",
                             excess_pp=f"{x:.4f}", largest="yes" if x == top else ""))
        lines.append(dict(spec=code, placebo_years=len(years), line_pp=f"{top:.4f}",
                          year_of_largest=years[loo.index(top)]))
    return rows, lines


def placebo_windows(series, events):
    rel = L.relative(series, L.HAWKER, L.COMPARISON)
    rows = []
    for e in events:
        if e["role"] != "T1_T2":
            continue
        launch = (int(e["year"]), int(e["month"]))
        w, x, loo, years = L.event_parts(rel, launch, 1, 1)
        rows.append(dict(id=e["id"], launch=ym(*launch), year=launch[0], kind="launch",
                         change_pct=f"{w:.4f}", excess_pp=f"{x:.4f}"))
        for y, v in zip(years, loo):
            wy = L.change(rel, (y, launch[1]), 1, 1)
            rows.append(dict(id=e["id"], launch=ym(*launch), year=y, kind="placebo",
                             change_pct=f"{wy:.4f}", excess_pp=f"{v:.4f}"))
    return rows


# ------------------------------------------------------------------- chart
INK = "var(--fig-ink,#0b0b0b)"
INK3 = "var(--fig-ink-3,#717171)"
RULE = "var(--fig-rule,#e2e1dd)"
SURF = "var(--fig-surface,#fcfcfa)"
SUBJ = "var(--fig-subject,#2873ce)"
CTX = "var(--fig-context,#707379)"
STYLE = ("<style>"
         ":root{--fig-ink:#0b0b0b;--fig-ink-3:#717171;--fig-rule:#e2e1dd;--fig-surface:#fcfcfa;"
         "--fig-subject:#2873ce;--fig-context:#707379;}"
         "@media (prefers-color-scheme: dark){:root{--fig-ink:#ffffff;--fig-ink-3:#9a9a9a;"
         "--fig-rule:#38393a;--fig-surface:#1a1a19;--fig-subject:#3987e5;--fig-context:#93969c;}}"
         ":root[data-theme=\"dark\"]{--fig-ink:#ffffff;--fig-ink-3:#9a9a9a;--fig-rule:#38393a;"
         "--fig-surface:#1a1a19;--fig-subject:#3987e5;--fig-context:#93969c;}"
         "text{font-family:ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;}"
         "</style>")
W, LX, RX = 480, 92, 456


def chart(windows, s_mean, q95):
    """One row per launch: the launch (filled) among the same months of the
    earlier years (open), then the average of the five against the 0.5 line."""
    launches = [r for r in windows if r["kind"] == "launch"]
    vals = [float(r["excess_pp"]) for r in windows]
    lo = min(-1.0, -0.5 * (int(-min(vals) / 0.5) + 1))
    hi = max(1.0, 0.5 * (int(max(vals) / 0.5) + 1))
    X = lambda v: LX + (RX - LX) * (v - lo) / (hi - lo)
    title = (f"Five launches averaged {abs(s_mean):.2f} points "
             f"{'above' if s_mean >= 0 else 'below'} usual, under the 0.5 line")
    cap = ("Filled dots: each launch, the change in hawker prices against restaurant prices "
           "from the month before to the month after, less the usual change for those months. "
           "Open dots: the same months in each earlier year: 2005 to 2020 for December, "
           "2005 to 2021 for May and June.")
    s = []
    y = 28
    tl = textwrap.wrap(title, 46)
    cl = textwrap.wrap(cap, 56)
    row_h, top = 34, 28 + 21 * len(tl) + 40
    avg_y = top + row_h * len(launches) + 22
    bottom = avg_y + 26
    H = bottom + 44 + 19 * len(cl) + 8
    alt = (f"Dot plot. The five launches outside January, in percentage points above usual: "
           + ", ".join(f"{MONTH[int(r['launch'][5:])]} {r['launch'][:4]} {float(r['excess_pp']):+.2f}"
                       for r in launches)
           + f". Average {s_mean:+.2f}; the line fixed in advance is 0.5.")
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">')
    s.append(STYLE)
    s.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{SURF}"/>')

    def text(x, yy, body, size=14, fill=INK3, anchor="start", weight=None):
        w = f' font-weight="{weight}"' if weight else ""
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        s.append(f'<text x="{x:.1f}" y="{yy:.1f}"{a} font-size="{size}" fill="{fill}"{w}>{body}</text>')

    for line in tl:
        text(16, y, line, 16, INK, weight="600")
        y += 21
    # the two reference lines: usual (0) and the line fixed in advance (0.5)
    text(X(0) - 6, top - 16, "usual", anchor="end")
    text(X(L.LINE) + 6, top - 16, "0.5: the line", fill=INK)
    s.append(f'<line x1="{X(0):.1f}" x2="{X(0):.1f}" y1="{top - 10}" y2="{bottom}" stroke="{INK3}" stroke-width="1"/>')
    s.append(f'<line x1="{X(L.LINE):.1f}" x2="{X(L.LINE):.1f}" y1="{top - 10}" y2="{bottom}" '
             f'stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    for i, r in enumerate(launches):
        cy = top + row_h * i + row_h / 2
        s.append(f'<line x1="{LX}" x2="{RX}" y1="{cy:.1f}" y2="{cy:.1f}" stroke="{RULE}" stroke-width="1"/>')
        mon = MONTH[int(r["launch"][5:])][:3]
        text(16, cy + 5, f"{mon} {r['launch'][:4]}", fill=INK)
        for p in windows:
            if p["id"] == r["id"] and p["kind"] == "placebo":
                s.append(f'<circle cx="{X(float(p["excess_pp"])):.1f}" cy="{cy:.1f}" r="4" fill="none" '
                         f'stroke="{CTX}" stroke-width="1.2" stroke-opacity="0.75"/>')
        s.append(f'<circle cx="{X(float(r["excess_pp"])):.1f}" cy="{cy:.1f}" r="6.5" fill="{SUBJ}" '
                 f'stroke="{SURF}" stroke-width="1.5"/>')
    s.append(f'<line x1="16" x2="{RX}" y1="{avg_y - 20:.1f}" y2="{avg_y - 20:.1f}" stroke="{INK3}" stroke-width="1"/>')
    text(16, avg_y + 5, "Average", fill=INK, weight="600")
    s.append(f'<rect x="{X(s_mean) - 7:.1f}" y="{avg_y - 7:.1f}" width="14" height="14" fill="{SUBJ}" '
             f'stroke="{SURF}" stroke-width="1.5" transform="rotate(45 {X(s_mean):.1f} {avg_y:.1f})"/>')
    # the label sits over the "usual" line: a halo in the surface colour keeps it legible
    s.append(f'<text x="{X(s_mean) - 14:.1f}" y="{avg_y + 5:.1f}" text-anchor="end" font-size="14" '
             f'fill="{INK}" font-weight="600" stroke="{SURF}" stroke-width="5" paint-order="stroke" '
             f'stroke-linejoin="round">{s_mean:+.2f}</text>')
    v = lo
    while v <= hi + 1e-9:
        s.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{bottom}" y2="{bottom + 5}" stroke="{INK3}" stroke-width="1"/>')
        text(X(v), bottom + 21, f"{v:+g}" if v else "0", anchor="middle")
        v += 0.5
    text(LX, bottom + 40, "percentage points above or below usual")
    y = bottom + 44 + 19
    for line in cl:
        text(16, y, line)
        y += 19
    FIGS.mkdir(exist_ok=True)
    name = "cdc_chart1_launches.svg"
    with open(FIGS / name, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(s + ["</svg>"]) + "\n")
    print(f"wrote figs/{name}")
    return title


# ----------------------------------------------------------------- RESULTS
def results(tests, alts, launches, head, t4rows, t4lines, events):
    t = {r["id"]: r for r in tests}
    main_line = next(r for r in t4lines if r["spec"] == "main")
    scored = [k for k in ("T1", "T2", "T3", "T4") if t[k]["result"] in ("HOLDS", "FAILS")]
    held = [k for k in scored if t[k]["result"] == "HOLDS"]
    exp = sum(CONFIDENCE[k] for k in scored) / 100.0
    brier = sum((CONFIDENCE[k] / 100.0 - (1.0 if k in held else 0.0)) ** 2 for k in scored) / len(scored)
    ev = {e["id"]: e for e in events}
    o = []
    o.append("# RESULTS: CDC vouchers and hawker food prices")
    o.append("")
    o.append(f"Written by `13_results.py` from `out/`, which the sealed scripts wrote (`bash cdc/run_all.sh`). "
             f"Tests, lines, title and sentences as sealed in `THESIS.md` (seal commit {SEAL}, 4 December 2026); "
             f"data retrieved 5 December 2026 (`raw/RETRIEVED.txt`), SingStat table M213751 to October 2026. "
             f"Every number below is in a file under `out/`, named beside it.")
    o.append("")
    o.append("## The sealed title and sentences (`out/headline.txt`, picked and filled by `11_tests.py`)")
    o.append("")
    o.append(f"**{head['TITLE']}**")
    o.append("")
    for k in ("RESULT", "T2", "T3"):
        if k in head:
            o.append(f"> {head[k]}")
            o.append(">")
    o.pop()
    o.append("")
    o.append("## Controls and tests (`out/tests.csv`)")
    o.append("")
    o.append("| | What was sealed | Statistic | Sealed line | Result | Confidence at seal |")
    o.append("|---|---|---|---|---|---|")
    for k in ("C1", "C2", "T1", "T2", "T3", "T4"):
        r = t[k]
        val = r["value"] if r["value"] else "not yet in the data"
        conf = f"{CONFIDENCE[k]}%" if k in CONFIDENCE else "not a prediction"
        line = r["line"] or f"at or below {main_line['line_pp']} (see T4's line, below)"
        o.append(f"| {k} | {WHAT[k]} | {val} | {line} | **{r['result']}** | {conf} |")
    o.append("")
    for k in ("C2", "T1", "T3"):
        o.append(f"- {k}: {t[k]['note']}.")
    o.append(f"- T2 reads the same average as T1. Beside it, as THESIS section 7 requires, A5 "
             f"{t['T2']['note'].split('; A5 beside T2 ')[1]}.")
    o.append(f"- T3 is not scored: Gate D (THESIS section 4, step 6) needs a detection rate of at least 0.80 and "
             f"T3's is {note_value(t['T3']['note'], 'gate D detection'):.3f}. Its measured average "
             f"({float(t['T3']['value']):+.4f}) is therefore not a result, and THESIS section 5 bars reporting it as \"no link\".")
    o.append("")
    o.append("## Scorecard")
    o.append("")
    o.append(f"- Scored: {' '.join(scored)} ({len(scored)}); held: {len(held)}.")
    for k in ("T1", "T2", "T3", "T4"):
        o.append(f"- {k}: {record_status(t[k]['result'])}; confidence at seal {CONFIDENCE[k]}%.")
    o.append(f"- Held {len(held)} of {len(scored)} scored, against an expected {exp:.2f} (the sum of the confidences "
             f"of the scored tests). The seal's 2.75 of 4 counted all four.")
    o.append(f"- Brier score: {brier:.3f} (mean over the scored tests; a test that is not scored or is pending "
             f"drops out, THESIS section 6).")
    o.append("")
    o.append("## T4's line, published before January 2027 (`out/t4_line.csv`)")
    o.append("")
    o.append(f"T4 fails only if the excess of the January 2027 window (2026 Dec to 2027 Feb) is above "
             f"**{main_line['line_pp']} percentage points**, the excess of January {main_line['year_of_largest']}: "
             f"the largest of the {main_line['placebo_years']} placebo January excesses of 2006 to 2021, each "
             f"measured against the mean of the other {int(main_line['placebo_years']) - 1} (THESIS section 4, step 5). "
             f"It holds at or below that number. Scored when the February 2027 index is published "
             f"(23 March 2027 on SingStat's calendar); void if no tranche for all households is issued in January 2027.")
    o.append("")
    o.append("| Placebo January | Window | Excess, percentage points |")
    o.append("|---|---|---|")
    for r in t4rows:
        if r["spec"] == "main":
            star = " (the line)" if r["largest"] else ""
            o.append(f"| {r['placebo_january']} | {r['window']} | {float(r['excess_pp']):+.4f}{star} |")
    o.append("")
    o.append("The same line under each of T4's six sealed alternatives, fixed by the same years of data:")
    o.append("")
    o.append("| Specification | Placebo Januaries | Line, percentage points | Set by January |")
    o.append("|---|---|---|---|")
    for r in t4lines:
        o.append(f"| {r['spec']} | {r['placebo_years']} | {float(r['line_pp']):+.4f} | {r['year_of_largest']} |")
    o.append("")
    o.append("## Alternative specifications (`out/alternatives.csv`; reported beside the tests, never a second verdict)")
    o.append("")
    for k in ("T1", "T2", "T3", "T4"):
        mine = [r for r in alts if r["test"] == k and r["spec"] != "main"]
        same = sum(r["same_as_main"] == "yes" for r in mine)
        o.append(f"- {k}: main {t[k]['result']}; {same} of {len(mine)} alternatives give the same result.")
    o.append("")
    o.append("How to read the counts:")
    o.append("")
    o.append("- T1 and T2, 6 of 8. The two that differ (A1, the longer window; A2, All Items as the comparison) are "
             "NOT SCORED, not FAILS: on those specifications the test would see a 0.5-point step less than four times "
             "in five, so they neither confirm nor contradict the result. No alternative gives FAILS.")
    o.append("- T3, 6 of 6: all six are also NOT SCORED. The count says the alternatives cannot see the step either. "
             "It is not support for anything.")
    o.append("- T4, 6 of 6: all six are PENDING, like the main specification. The count says nothing yet.")
    o.append("")
    o.append("| Test | Spec | Objection answered | Result | Average excess, pp | p | Detection rate | Same as main |")
    o.append("|---|---|---|---|---|---|---|---|")
    for r in alts:
        if r["test"] in ("T1", "T3"):
            n = r["note"]
            o.append(f"| {r['test']}{' and T2' if r['test'] == 'T1' else ''} | {r['spec']} | {r['objection'] or 'main specification'} | "
                     f"{r['result']} | {note_value(n, '; S '):+.3f} | {note_value(n, '; p '):.4f} | "
                     f"{note_value(n, 'gate D detection'):.3f} | {r['same_as_main']} |")
    o.append("")
    o.append("T2's result under each specification is in `out/alternatives.csv`; it is NOT SCORED where T1 is, and HOLDS "
             "elsewhere. The closest is A3b (fast food alone as the comparison): p 0.0508 against the line of 0.05.")
    o.append("")
    o.append("## Each launch and payout (`out/launches.csv`; described, not scored: THESIS section 9)")
    o.append("")
    o.append("| | Launch | Kind | Role | Window | Change of the hawker gap, per cent | Excess over the placebo years, pp |")
    o.append("|---|---|---|---|---|---|---|")
    for r in launches:
        e = ev[r["id"]]
        ch = r["change_pct"] or "not yet in the data"
        ex = r["excess_pp"] or ""
        o.append(f"| {r['id']} | {MONTH[int(e['month'])]} {e['year']} | {r['kind']} | {r['role']} | {r['window']} | {ch} | {ex} |")
    o.append("")
    o.append("`excluded_gst`: the January 2023 and 2024 launches fell in the months GST rose; restaurants and fast-food "
             "chains charge GST and most hawkers do not, so the gap fell for a reason that is not the voucher. They are "
             "in no scored test and are used once, in control C2. `out/placebo_windows.csv` lists, for each T1 launch "
             "month, the same window in every placebo year (the open dots in `figs/cdc_chart1_launches.svg`).")
    o.append("")
    # Added 12 December 2026, after the data was opened (THESIS_ADDENDUM.md, item 1).
    rng = {r["range"]: r for r in read("exploratory_range.csv")}
    avg, step = rng["placebo_average"], rng["launch_step"]
    o.append("## Added after the data was opened: an exploratory range, which scores nothing (`out/exploratory_range.csv`)")
    o.append("")
    o.append("Written by `15_exploratory_range.py` on 12 December 2026 (`THESIS_ADDENDUM.md`, item 1). It is not sealed, "
             "it changes no test, line or verdict, and it covers only the five launches outside January. It reads the "
             f"same {avg['draws']} placebo averages that T1 and T2 are set against, every one counted.")
    o.append("")
    o.append("| | From, pp | To, pp | On a S$5 plate, cents |")
    o.append("|---|---|---|---|")
    for label, x in (("Earlier years: the middle 90 per cent of averages of five (5th to 95th percentile)", avg),
                     ("The average launch step: 90 per cent interval", step)):
        o.append(f"| {label} | {float(x['low_pp']):+.4f} | {float(x['high_pp']):+.4f} | "
                 f"{float(x['low_cents_s5']):+.2f} to {float(x['high_cents_s5']):+.2f} |")
    o.append("")
    o.append(f"- The interval inverts the placebo distribution: the estimate ({float(step['estimate_pp']):+.4f}) less the "
             f"95th percentile, to the estimate less the 5th.")
    o.append("- It needs one assumption: without a launch step, the launch months would have behaved like the same "
             "months of the earlier years.")
    o.append(f"- It agrees with the sealed p of {t['T2']['value']} (one-sided, line 0.05): the estimate is below the 95th "
             "percentile, and the interval includes zero.")
    o.append("")
    o.append("## What the result can bear (THESIS section 7, verbatim)")
    o.append("")
    thesis = (HERE / "THESIS.md").read_text(encoding="utf-8")
    sec7 = thesis.split("## 7. Weak-evidence sentence")[1].split("## 8.")[0].strip()
    o.append("> " + " ".join(sec7.split()))
    o.append("")
    o.append("## Reproduce")
    o.append("")
    o.append("```")
    o.append("python3 -m pip install -r cdc/requirements.txt")
    o.append("bash cdc/run_all.sh                    # synthetic suite, sealed steps 10 to 12, manifest check")
    o.append("python3 cdc/15_exploratory_range.py    # out/exploratory_range.csv (exploratory, scores nothing)")
    o.append("python3 cdc/13_results.py              # this file, out/t4_line.csv, out/placebo_windows.csv, the chart, CHECKSUMS.md5")
    o.append("```")
    o.append("")
    # The rebuild's own C2 figure (its report, 8 December 2026); this run's is read from out/tests.csv.
    # Wording from the checker's ruling of 9 December 2026 (fix 1).
    o.append("An independent rebuild from THESIS.md, ALTERNATIVES.md, events.csv and the raw files alone, written "
             "without sight of these scripts and hashed before this pipeline was run on 8 December 2026, gave the same "
             "controls, verdicts, alternative counts, title and sentences. A few secondary figures differ slightly, "
             "because the sealed text allows two ways to scale an earlier pace and to read a percentile: C2's mean "
             f"excess ({note_value(t['C2']['note'], 'mean excess'):.3f} here, {REBUILD_C2_MEAN} there), A5's figures, "
             "and A5's line for T4. No result changes.")
    o.append("")
    (HERE / "RESULTS.md").write_text("\n".join(o), encoding="ascii", newline="\n")
    print("wrote RESULTS.md")


def checksums():
    files = sorted(p for p in list(OUT.glob("*")) + list(FIGS.glob("*.svg")) + [HERE / "RESULTS.md"])
    lines = [f"{hashlib.md5(p.read_bytes()).hexdigest()}  {p.relative_to(HERE).as_posix()}" for p in files]
    (HERE / "CHECKSUMS.md5").write_text("\n".join(lines) + "\n", encoding="ascii", newline="\n")
    print(f"wrote CHECKSUMS.md5 ({len(lines)} files)")


def main():
    series = L.load_series(OUT / "series.csv")
    events = L.load_events(HERE / "events.csv")
    tests, alts, launches = read("tests.csv"), read("alternatives.csv"), read("launches.csv")
    head = {}
    for line in (OUT / "headline.txt").read_text(encoding="ascii").splitlines():
        k, v = line.split(": ", 1)
        head[k] = v
    t4rows, t4lines = t4_lines(series)
    write_csv("t4_line.csv", ["spec", "placebo_january", "window", "excess_pp", "largest"], t4rows)
    windows = placebo_windows(series, events)
    write_csv("placebo_windows.csv", ["id", "launch", "year", "kind", "change_pct", "excess_pp"], windows)
    t1 = next(r for r in tests if r["id"] == "T1")
    # the chart's average must be the sealed script's own
    mean = sum(float(r["excess_pp"]) for r in windows if r["kind"] == "launch") / 5
    if abs(mean - float(t1["value"])) > 5e-4:
        sys.exit(f"13_results.py: the launches' mean excess {mean:.4f} is not tests.csv's {t1['value']}")
    title = chart(windows, float(t1["value"]), note_value(t1["note"], "q95"))
    print(f"chart title: {title}")
    results(tests, alts, launches, head, t4rows, t4lines, events)
    checksums()
    return 0


if __name__ == "__main__":
    sys.exit(main())
