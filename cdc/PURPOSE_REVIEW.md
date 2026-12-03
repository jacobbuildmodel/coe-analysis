---
principles: v1
piece: q-cdc
repo: jacobbuildmodel/coe-analysis (branch cdc-seal, draft PR #21)
ref: e01a7ed
reviewed: cdc/THESIS.md
reviewed_md5: 4e554fc572169dcf5a70518e5a53ddfd
stage: seal
date: 2026-12-04
reviewer: purpose-reviewer (Opus 5.5 subagent, 4 Dec 2026)
G0: PASS
G1: PASS
G2: PASS
G3: FAIL
G4: PASS
G5: PASS
headline_yes: Hawker prices stepped up on restaurants at CDC launches
headline_no: Hawker prices showed no 0.5-point step at CDC launches
verdict: PAPER TRACK
p_zero_cell: 0.53
smallest_effect: 0.5 percentage points of pooled excess S in the hawker gap (1.11.3 over the geometric mean of 1.11.1 and 1.11.2), month before to month after, five launches outside January, against the same months of 2005-2021 (THESIS at e01a7ed l.58-66, l.114-131)
positive_control: C1 electricity tariff months (rank-sum, 2015 Feb-2026 Oct) and C2 GST Januaries 2023-24 on the restaurant rows less their own earlier pace (l.146-171); Gate D, a planted 0.5 step seen at least 80 per cent of the time (l.132-136); a failed control or Gate D gives the "could not give an answer" title, never "no link" (l.173-175)
kill_criteria: Fri 4 Dec 2026 seal commit "cdc: SEAL" not made on top of e01a7ed -> re-review; Tue 15 Dec 2026 not sealed -> note before Budget day only, no MOF box; Mon 21 Dec 2026 T1 not scored -> Theme 3 box says nothing on q-cdc (R7_MOF_CHANNEL); Wed 6 Jan 2027 form closes; 31 Jan 2027 no scored T1 -> scorecard "cannot tell" only; no January 2027 tranche -> T4 void; T4 scored 23 Mar 2027
decision_date: Budget 2027 statement, February 2027; Budget feedback form closes Wed 6 Jan 2027; T4 on the 2027 Feb index, 23 Mar 2027 (THESIS at e01a7ed l.42-44, l.105-110, l.224-227)
---
# Purpose review, q-cdc, seal day (4 Dec 2026)
One pass, scope fixed by the brief: does the header change alone alter my 30 Nov verdict
(reviews/purpose/Q-CDC_seal-rereview_2026-11-30.md, PAPER TRACK at 9124ba8)? Gates were not
reopened on new arguments. No data file, no CPI value, no confidence read or discussed.

## What I checked (fresh clone, core.autocrlf=false, committed blobs via git show)
1. Head of cdc-seal is e01a7edc102c7ca684bb4d06f498639e82aed562, one commit on 9124ba8
   ("cdc: SEALED headers for the seal day ... header lines only").
2. `git diff --name-status 9124ba8 e01a7ed`: three files, all M: cdc/THESIS.md, cdc/ALTERNATIVES.md,
   cdc/office/MANIFEST_DRAFT.md. No script, events.csv, COVERAGE.txt or title code touched.
3. THESIS.md: only the header paragraph changes (old l.3-8, 6 lines; new l.3-10, 8 lines), from
   "UNSEALED DRAFT, 24 November 2026" to "SEALED, 4 December 2026 (Singapore time), in the commit
   'cdc: SEAL' ...". Everything below it is byte-identical: md5 of old from l.9 = md5 of new from
   l.11 = 476f73539b0c5f3b8540685dce171254. So the questions, tests, lines, confidences, Jacob's why
   lines and titles are unchanged. No CR bytes in the committed blob.
4. ALTERNATIVES.md: only the header paragraph changes (old l.3-4, new l.3-5); body identical (md5 of
   old from l.5 = new from l.6 = c24980808370c979b146ffe8f38fb63b). Committed md5
   4e616ef37c3219127781c5f0a7f237cb.
5. MANIFEST_DRAFT.md: only the THESIS and ALTERNATIVES md5 lines change, to the two values above.
6. `git show e01a7ed:cdc/THESIS.md | md5sum` = 4e554fc572169dcf5a70518e5a53ddfd (was 566fa026...).
   Line numbers cited from THESIS move by +2; the header above cites the e01a7ed numbers.

## Does the diff change the purpose verdict? No.
The gates judge the question, the decision, the readers' grid and the slot. The header records a
status (sealed, date, what the seal commit adds) and repeats the never-edit rule. It changes no
question, test, threshold, control, title, date or channel, so no gate's evidence moves:
G0 PASS, G1 PASS, G2 PASS, G3 FAIL (cold readers' zero cell 0.53 > 0.5, line set 25 Nov),
G4 PASS, G5 PASS carry from 30 Nov with the same evidence at the shifted lines. Both headlines,
the cell probabilities, pre-mortem, alternative and devil's advocate of 30 Nov stand as written.

## Devil's advocate (on this pass only)
Could the header itself matter for purpose? It says the THESIS is "SEALED ... in the commit 'cdc:
SEAL'" before that commit exists. That is a process fact, not a purpose one; it becomes true only if
the seal commit is made today on e01a7ed and adds only SEAL_MANIFEST.md and PURPOSE_REVIEW.md, as
the header states. If the seal slips past today, the header misdates the seal, and the 4 Dec kill
criterion sends this back for re-review. The verdict survives.

## Verdict: PAPER TRACK (nothing in the purpose gate blocks the seal at e01a7ed today)
Track fixed before the result, as on 30 Nov: a short results note plus the scorecard entry; the
Theme 3 box with the redemption-data ask by 21 Dec if T1 is scored. A "yes" does not upgrade it.
Overrule only by Jacob in writing before the seal, naming the decision a result would change.
For the CI gate: cdc/PURPOSE_REVIEW.md in the seal commit must carry this header (verdict PAPER
TRACK, reviewed_md5 4e554fc5...), and THESIS.md must not change again before that commit.
