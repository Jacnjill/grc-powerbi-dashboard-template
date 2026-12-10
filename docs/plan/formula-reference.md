---
comments: true
purpose: Explain every formula in the Control List workbook, tab by tab, so you can rebuild or adapt it.
roles: [auditor, grc]
inputs: The Control List workbook.
outputs: A workbook you understand and can change safely.
tools: Excel for Microsoft 365 or Excel 2021+.
downloads: [Internal_Audit_Plan_Control_List_SAMPLE.xlsx]
next: {title: Worked schedule, url: worked-schedule.md}
---

# Formula reference (Control List workbook)

The Control List workbook is the **simpler variant** of the default control-based workbook. It uses the same priority, rotation and home-audit rules, but schedules each audit per site in an Audit Calendar instead of one month per audit. The default workbook's extra tabs (Audit Schedule, Mail Merge Source) are explained on the [worked schedule](worked-schedule.md) and [schedule formulas](schedule-formulas.md) pages.

This page walks through the [Control List workbook](../downloads/Internal_Audit_Plan_Control_List_SAMPLE.xlsx) one tab at a time, so you can rebuild it by hand, adapt it to your own organisation, or simply understand why a cell shows what it shows. Every formula in the workbook is listed here with a plain-English explanation.

!!! note "What you need"
    Excel for Microsoft 365 or Excel 2021+. The workbook uses `FILTER`, `UNIQUE`, `SORTBY`, `LET`, `TEXTJOIN` and `XLOOKUP`. Older versions of Excel show `#NAME?` instead. Google Sheets differences are covered [near the end](#google-sheets-differences).

The sample data is fictional. **Example Org** has a headquarters entity, **HQ** (with a second site, **HQ Site 2**), and three overseas entities: **Entity A** (one office), **Entity B** (Site 1 and Site 2) and **Entity C** (one office). Entity codes are `HQ`, `EA`, `EB` and `EC`. The 218 previous-audit results (IDs `EX-24-001` onwards) were generated at random by `scripts/generate_control_list_workbook.py`.

!!! tip "Default workbook"
    The [worked schedule](worked-schedule.md) page shows the finished result of this design — one month per audit and all 116 controls across 2027–2029 — with its own [workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx). That workbook replaces the Audit Calendar with an **Audit Schedule** tab (one month per home audit) and adds an *Audit month* column to the Control List: `=XLOOKUP(O3,'Audit Schedule'!$A$2:$A$26,'Audit Schedule'!$B$2:$B$26,"")&""`.

## The big picture

```text
Previous Findings ──► Control List ──► Audit Calendar
 (what happened)       (priority,       (who audits what,
                        rotation,         and when)
                        home audit)            │
                              │                ▼
                              └────────► Control Coverage Plan ──► Checks
```

1. **Previous Findings** holds one row per control tested per audit, with the result.
2. **Control List** has one row per ISO 27001 clause and Annex A control (23 + 93 = 116 rows). It counts each control's findings, sets a priority, spreads Medium and Low controls across three years, and picks a **home audit**.
3. **Audit Calendar** lists the audits for 2027–2029 by month and site. Each row pulls in the controls whose home audit matches and that are due that year.
4. **Control Coverage Plan** confirms that each control is scheduled the right number of times.
5. **Checks** turns all of that into a short list of OK / FAIL lines.

Yellow cells are inputs. Everything else is a formula; please don't type over formulas.

## Tab 1: Lists

The Lists tab holds the drop-down values used everywhere else.

| Column | Contents |
| --- | --- |
| A | Standard audit titles (14 in the sample, from *ISMS Management* to *Local IT*) |
| D | Priority: High, Medium, Low |
| E | Result codes: MEETS, OFI, MINNC, TRAIL, MAJNC |
| F | Entities: HQ, EA, EB, EC |
| G | Sites |
| H | Fieldwork months: Jan–Sep |
| I | Operation: Central, Local. This variant has no separate Physical value: physical controls are Local and are tested in the *Physical Security* audit at each site. The default workbook uses Central / Local / Physical |

**Why standard titles matter.** The Audit Calendar finds controls by matching the audit title text exactly. If one sheet says *Physical Security* and another says *Physical security audit*, nothing matches and the row looks empty. One list, used by every drop-down, prevents that.

Result codes and colours (conditional formatting on Previous Findings):

| Code | Meaning | Colour |
| --- | --- | --- |
| MEETS | Meets the requirement | Green |
| OFI | Opportunity for improvement | Yellow |
| MINNC | Minor nonconformity | Amber |
| TRAIL | Audit trail still open | Purple |
| MAJNC | Major nonconformity | Red |

## Tab 2: Previous Findings

| Column | Field | Type |
| --- | --- | --- |
| A | Audit ID | Input |
| B | Year | Input |
| C | Entity | Input (drop-down) |
| D | Site | Input (blank for entity-wide audits) |
| E | Audit Title | Input (drop-down of standard titles) |
| F | Control ID | Input |
| G | Result | Input (drop-down) |
| H | In Control List? | Formula |
| I | Data flag | Note |

**Site has its own column.** Keep the site out of the audit title (write *Physical Security* plus *Entity B Site 1*, not *Physical Security – Entity B Site 1*). That way the same title counts as one audit type, however many sites it visits.

**H — In Control List?**

```excel
=IF(F2="","",IF(COUNTIF(ControlIDs,F2)>0,"Y","N"))
```

Looks the control ID up in the Control List. **N** (shaded red) means a typo or an ID that isn't on the list, so its finding would never be counted. Fix every N before you trust the priorities.

### Named ranges

Named ranges make the formulas shorter and stop them breaking when you add rows. Find them under **Formulas → Name Manager**.

| Name | Refers to |
| --- | --- |
| `ids` | Previous Findings F2:F400 (control IDs) |
| `titles` | Previous Findings E2:E400 (audit titles) |
| `results` | Previous Findings G2:G400 (result codes) |
| `auditids` | Previous Findings A2:A400 (audit IDs) |
| `ControlIDs` | Control List B3:B118 |
| `HomeAudit` | Control List O3:O118 |
| `Y2027`, `Y2028`, `Y2029` | Control List Q3:Q118, R3:R118, S3:S118 |

If you paste in more than 399 findings, extend the first four names.

## Tab 3: Control List

Row 1 is a title, row 2 holds the headers, and the 116 controls sit in rows 3–118. The formulas below are written for row 3; they are copied down.

| Col | Header | Type |
| --- | --- | --- |
| A–D | #, Control ID, name, theme | Fixed text |
| E | Operation (Central / Local) | Input |
| F | NC/Trail count | Formula |
| G | OFI count | Formula |
| H | Suggested priority | Formula |
| I | Priority override | Input |
| J | Priority (final) | Formula |
| K | Priority reason | Formula |
| L | Previous audits | Formula (array) |
| M | Audit IDs | Formula (array) |
| N | Suggested home audit | Formula (array) |
| O | Home audit (final) | Input (drop-down) |
| P | Rotation | Formula |
| Q–S | 2027, 2028, 2029 | Formula |

### F — NC/Trail count

```excel
=COUNTIFS(ids,B3,results,"MINNC")+COUNTIFS(ids,B3,results,"MAJNC")+COUNTIFS(ids,B3,results,"TRAIL")
```

Counts the rows in Previous Findings where the control matches **and** the result is a minor NC, a major NC or an open trail.

### G — OFI count

```excel
=COUNTIFS(ids,B3,results,"OFI")
```

### H — Suggested priority

```excel
=IF(F3>0,"High",IF(OR(G3>0,D3="Clause"),"Medium","Low"))
```

Plain English: *any NC or trail → High; otherwise any OFI, or it's a clause → Medium; otherwise Low.* Clauses never drop to Low because the management system has to be looked at regularly.

### J — Priority (final) and K — reason

```excel
=IF(I3<>"",I3,H3)
```

```excel
=IF(I3<>"","Manual override - write the reason here",IF(F3>0,"NC or trail in previous findings",IF(G3>0,"OFI in previous findings",IF(D3="Clause","Clause - minimum Medium","No NC, trail or OFI"))))
```

If you choose a value in the override column, it wins. Use overrides sparingly and always record why, for example "certification body raised this in the surveillance audit".

### L — Previous audits (array formula)

```excel
=IFERROR(TEXTJOIN(", ",TRUE,UNIQUE(FILTER(titles,(ids=B3)*(titles<>""),""))),"")
```

Work from the inside out:

1. `FILTER(titles, (ids=B3)*(titles<>""), "")` keeps the audit titles from every Previous Findings row for this control. Multiplying the two TRUE/FALSE tests means "both must be true".
2. `UNIQUE(...)` removes repeats, so *Supplier Management* appears once even if it tested the control four times.
3. `TEXTJOIN(", ", TRUE, ...)` glues the list into one cell, skipping blanks.
4. `IFERROR(..., "")` shows a blank for a control that has never been tested, rather than an error.

### M — Audit IDs

Same pattern, using `auditids` instead of `titles`:

```excel
=IFERROR(TEXTJOIN(", ",TRUE,UNIQUE(FILTER(auditids,(ids=B3)*(auditids<>""),""))),"")
```

### N — Suggested home audit: the vote

```excel
=LET(u,UNIQUE(FILTER(titles,(ids=B3)*(titles<>""),"")),IFERROR(INDEX(SORTBY(u,COUNTIFS(ids,B3,titles,u),-1),1),""))
```

Think of it as a **vote**. Every past audit that tested the control casts one vote for its own title. The title with the most votes is suggested as the home audit.

1. `LET(u, ...)` gives the list of distinct titles a short name, `u`, so it is only worked out once.
2. `COUNTIFS(ids,B3,titles,u)` counts the votes for each title in `u`.
3. `SORTBY(u, votes, -1)` sorts the titles by votes, most first.
4. `INDEX(..., 1)` takes the winner. In a tie, the title that appears first in Previous Findings wins.
5. `IFERROR(..., "")` returns a blank when there are no votes.

The result is only a **suggestion**. You make the final choice in column O, where cells that differ from the suggestion are shaded light blue so you can review them quickly.

**Rules for the final home audit (column O):**

- Clauses go to an ISMS audit: *ISMS Management* for clauses 4–7, *ISMS Performance and Improvement* for clauses 8–10. (In the sample, core governance controls such as policies and roles also sit in *ISMS Management*.) Don't send a clause to whichever topic audit happened to sample it.
- Local controls (physical security, local IT, people at each site) go to an audit **type** with no site in its name, such as *Physical Security* or *Local IT*. The calendar then runs that audit at every site.
- Controls with no findings get a sensible default based on their subject.

### P — Rotation

```excel
=IF(J3="Medium",MOD(COUNTIF(J$3:J3,"Medium"),3),IF(J3="Low",MOD(COUNTIF(J$3:J3,"Low"),3),""))
```

`COUNTIF(J$3:J3,"Medium")` is a **running count**: the first `$` locks the top of the range, so as the formula is copied down the range grows (J3:J3, J3:J4, J3:J5…). The first Medium row gets 1, the second 2, the third 3, and so on. `MOD(...,3)` keeps the remainder after dividing by 3, so the rotation goes 1, 2, 0, 1, 2, 0… Low controls have their own count. High controls are blank because they don't rotate.

### Q, R, S — the years

2027:

```excel
=IF(J3="High","Y",IF(J3="Medium",IF(OR(P3=1,P3=0),"Y",""),IF(P3=1,"Y","")))
```

2028:

```excel
=IF(J3="High","Y",IF(J3="Medium",IF(OR(P3=1,P3=2),"Y",""),IF(P3=2,"Y","")))
```

2029:

```excel
=IF(J3="High","Y",IF(J3="Medium",IF(OR(P3=2,P3=0),"Y",""),IF(P3=0,"Y","")))
```

| Rotation | Medium | Low |
| --- | --- | --- |
| 1 | 2027 + 2028 | 2027 |
| 2 | 2028 + 2029 | 2028 |
| 0 | 2027 + 2029 | 2029 |

High = every year. Medium = two years out of three. Low = once in the cycle. Because the running count spreads each tier evenly, every year gets about the same number of control-audits.

## Tab 4: Audit Calendar

One row per audit, per place, per year: 36 rows a year, 108 in total in the sample.

| Col | Header | Type |
| --- | --- | --- |
| A | Year | Input |
| B | Month | Input (Jan–Sep drop-down) |
| C | Audit Title | Input (standard titles) |
| D | Site | Input (a site, or *All EA sites (remote)* for entity-wide audits) |
| E | Controls | Formula (array) |
| F | No. of controls | Formula |
| G | International? | Input (Yes for Entity A, B and C) |
| H | Rule check | Formula |

### E — Controls

```excel
=TEXTJOIN(", ",TRUE,FILTER(ControlIDs,(HomeAudit=C2)*(CHOOSE(A2-2026,Y2027,Y2028,Y2029)="Y"),""))
```

- `HomeAudit=C2` keeps controls whose home audit is this row's title.
- `CHOOSE(A2-2026, Y2027, Y2028, Y2029)` picks the right year column: 2027 − 2026 = 1, so the first option, and so on.
- `="Y"` keeps only controls due that year.
- `TEXTJOIN` lists them in one cell. The `""` in `FILTER` returns a blank instead of `#CALC!` when nothing is due.

Because the title has no site in it, a *Local IT* row at Entity B Site 1 and another at Entity B Site 2 both show the same local controls. That is what makes local controls appear at every site automatically.

### F — No. of controls

```excel
=IF(E2="",0,LEN(E2)-LEN(SUBSTITUTE(E2,",",""))+1)
```

Counts the commas and adds one.

### H — Rule check

```excel
=IF(AND(G2="Yes",OR(B2="Jul",B2="Aug")),"BREACH: international in Jul/Aug",IF(ISNA(MATCH(B2,Lists!$H$2:$H$10,0)),"BREACH: outside Jan-Sep",IF(F2=0,"INFO: no controls due","OK")))
```

- Overseas entities have no fieldwork in July or August (summer holidays). HQ work can fill those months.
- Every audit must fall between January and September, which leaves the last quarter for reporting, the management review and the certification audit.
- *INFO: no controls due* is not an error. It tells you that an audit has nothing to test that year, so you could move or drop it.

## Tab 5: Control Coverage Plan

One row per control. It proves that the calendar delivers what the Control List asks for.

| Col | Formula (row 2) | Meaning |
| --- | --- | --- |
| A | `='Control List'!B3` | Control ID |
| B | `='Control List'!C3` | Name |
| C | `=XLOOKUP(A2,ControlIDs,'Control List'!$J$3:$J$118,"")` | Final priority |
| D | `=XLOOKUP(A2,ControlIDs,HomeAudit,"")` | Home audit |
| E–G | `=XLOOKUP(A2,ControlIDs,Y2027,"")&""` (Y2028, Y2029) | Due each year? The `&""` turns an empty result into blank text rather than 0 |
| H | `=IF(COUNTIF(E2:G2,"Y")=0,"NOT SCHEDULED","OK")` | Scheduled at least once? |
| I | `=COUNTIF(E2:G2,"Y")` | Years covered |
| J | `=IF(C2="High",3,IF(C2="Medium",2,1))` | Years required |
| K | `=IF(I2<J2,"GAP","OK")` | GAP if covered < required |

## Tab 6: Checks

| # | Check | Formula (Value) | Expect |
| --- | --- | --- | --- |
| 1 | NC/trail reconciliation | `=SUM('Control List'!F3:F118)` vs `=COUNTIF(results,"MINNC")+COUNTIF(results,"MAJNC")+COUNTIF(results,"TRAIL")` | Equal |
| 2 | OFI reconciliation | `=SUM('Control List'!G3:G118)` vs `=COUNTIF(results,"OFI")` | Equal |
| 3 | Findings not on the Control List | `=COUNTIF('Previous Findings'!H2:H400,"N")` | 0 |
| 4 | Control List lines | `=COUNTA(ControlIDs)` vs 116 | Equal |
| 5 | Home audits not in the title list | `=SUMPRODUCT((HomeAudit<>"")*ISNA(MATCH(HomeAudit,Lists!$A$2:$A$15,0)))` | 0 |
| 6 | Controls due with no calendar row | `=SUMPRODUCT((Y2027="Y")*(COUNTIFS('Audit Calendar'!$A$2:$A$109,2027,'Audit Calendar'!$C$2:$C$109,HomeAudit)=0))` + the same for 2028 and 2029 | 0 |
| 7 | International fieldwork in Jul/Aug | `=COUNTIF('Audit Calendar'!H2:H109,"BREACH: international*")` | 0 |
| 8 | Audits outside Jan–Sep | `=COUNTIF('Audit Calendar'!H2:H109,"BREACH: outside*")` | 0 |
| 9 | NOT SCHEDULED | `=COUNTIF('Control Coverage Plan'!H2:H117,"NOT SCHEDULED")` | 0 |
| 10 | GAP | `=COUNTIF('Control Coverage Plan'!K2:K117,"GAP")` | 0 |
| 11–13 | Info: empty calendar rows, priority mix, control-audits per year | text | — |

The Status column is `=IF(C2=D2,"OK","MISMATCH")` for comparisons and `=IF(C2=0,"OK","FAIL")` for counts that should be zero.

Results for the sample data: every check is **OK**; the priority mix is **37 High / 38 Medium / 41 Low**; control-audits per year are **76 / 77 / 75**.

## Common errors and how to fix them

| What you see | Likely cause | Fix |
| --- | --- | --- |
| `#NAME?` | Excel older than 2021, or a misspelt named range | Use Microsoft 365 / Excel 2021+. Check the names in Name Manager |
| `#CALC!` | `FILTER` found nothing and has no "if empty" value | Add `""` as the third argument of `FILTER`, or wrap the formula in `IFERROR(...,"")` |
| `#SPILL!` | A dynamic formula wants to spill into cells that aren't empty | Every formula here returns one cell via `TEXTJOIN` or `INDEX`. If you rewrite one without them, clear the cells below or to the right |
| `#VALUE!` on Previous audits | `UNIQUE` was given an empty result in some spreadsheet apps | Keep the `IFERROR(...,"")` wrapper |
| Calendar row shows no controls | Title spelt differently from the home audit, or nothing due that year | Pick both from the drop-down. Check the Rule check column for *INFO* |
| NC/OFI reconciliation shows MISMATCH | A finding uses a control ID that isn't on the list (e.g. `A.5.1 ` with a trailing space, or an old 2013 number) | Filter Previous Findings column H for **N** and correct the IDs |
| Rotation numbers jump about after you edit | The running count depends on row order | Expected. Re-check the Checks tab; coverage still holds |
| `GAP` in Coverage | An override or edit left a control with fewer years than its priority needs | Check columns Q–S for that control and its override |
| Formula shows as text | The cell was formatted as Text before you typed | Format as General, then re-enter the formula |

## Validation tests

Run these after any change to the formulas or the data.

1. **Checks tab** — every line OK.
2. **Hand count one control.** In the sample, filter Previous Findings for `A.5.19`. You should see four rows (EX-24-008 MEETS, EX-25-026 OFI, EX-25-027 MEETS, EX-26-046 TRAIL). So: NC/Trail = 1, OFI = 1, priority High, audited 2027, 2028 and 2029, and *Supplier Management* wins the vote with 4 out of 4.
3. **Clause rule.** `9.2 Internal audit` has no findings in the sample, yet shows **Medium** with the reason *Clause - minimum Medium*.
4. **Override test.** Set the override for a Low control to High. Columns Q–S should all show Y, and the Coverage row should still read OK. Clear the override afterwards.
5. **Calendar rule test.** Change an *Entity A office* row's month to *Jul*. The Rule check should show *BREACH: international in Jul/Aug* and Check 7 should FAIL. Change it back.
6. **Typo test.** Change one Control ID in Previous Findings to `A.5.99`. Column H shows **N** and Check 3 fails. If that row was an OFI, NC or trail, Check 1 or 2 shows MISMATCH too. Change it back.
7. **No error values.** Use **Home → Find & Select → Go To Special → Formulas → Errors**. Nothing should be selected.

The published sample was recalculated in LibreOffice Calc (25.2) before release: no `#N/A`, `#CALC!`, `#SPILL!`, `#VALUE!` or `#NAME?` in any cell, every check OK, and all 116 Control List rows matched an independent Python calculation, including the vote.

## Google Sheets differences

The design works in Google Sheets with small changes:

- `FILTER` has no "if empty" argument. Wrap it instead: `IFERROR(FILTER(...),"")`.
- There is no `SORTBY`. Use `SORT(u, COUNTIFS(ids,B3,titles,u), FALSE)` inside the `LET`, entered as an `ARRAYFORMULA`.
- When you import an `.xlsx`, check for leftover prefixes such as `_xlws.` or `_xlpm.` in formulas and remove them with **Edit → Find and replace** (tick *Also search within formulas*).
- Drop-downs need re-creating with **Data → Data validation** if the import drops them.

## Rebuilding the sample

```bash
python3 scripts/generate_control_list_workbook.py
```

The script uses a fixed random seed, so it produces the same fictional findings each time. Change the seed in `synthetic_findings()` to generate a different data set.
