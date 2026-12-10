---
comments: true
purpose: Turn the Control Coverage Plan into a month-by-month schedule and a one-row-per-control schedule for 2027–2029, with Excel formulas.
roles: [auditor, grc]
inputs: A Control Coverage Plan and a Control List, in one of the two layouts below.
outputs: An "Audit Schedule (Auto)" tab (36 month rows) and an "Audit Schedule 2027-2029" tab (one row per control due).
tools: Excel for Microsoft 365 (LET, XMATCH, VSTACK, HSTACK, FILTER, UNIQUE, SORT, TEXTJOIN). Variant B also uses LAMBDA and BYROW.
downloads: [Internal_Audit_Plan_Control_Based_SAMPLE.xlsx]
next: {title: Link the plan to the SoA, url: soa-link-up.md}
---

# Schedule the year (Excel formulas)

These formulas read the coverage plan and build two schedules automatically:

- **Month view** – one row per month for 2027–2029, listing the controls and audits due.
- **One row per control** – every control due, grouped under its audit and sorted by year, month, audit and control.

There are two variants. Pick the one that matches your workbook.

| | Variant A: published sample layout (default) | Variant B: Y/N + 12-month grid layout |
| --- | --- | --- |
| Use it with | The published [control-based workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx) | A workbook whose Coverage Plan has a Y/N column plus 12 month columns per year |
| Month of a control | One month name per year: **Coverage Plan F / G / H** (2027 / 2028 / 2029) | A `1` in one of 12 month columns: **J:U / W:AH / AJ:AU** |
| Year due | **Control List Q / R / S** = `Y` | **Coverage Plan I / V / AI** = `Y` |
| Audit name | **Coverage Plan E** (home audit) | **Control List N** |
| Location | **Control List E** | **Coverage Plan E** |
| Checked in | Recalculated against the published workbook in LibreOffice 26.8, which supports the same functions; results matched the worked schedule | The original Excel 365 workbook it was written for. Not testable against the published sample, which has a different layout |

Both variants give the same result for the same plan: 78 + 78 + 77 = **233** control-audits in the worked example.

!!! warning "Before you start (both variants)"
    Put each schedule on a **new, blank tab**. Do not format it as an Excel Table: spill formulas return `#SPILL!` inside a table. Keep the cells that a spill formula fills empty.

---

## Variant A: published sample layout (default)

### Layout this variant reads

**Control Coverage Plan** (rows 2–117, one row per control):

| Column | Contents |
| --- | --- |
| A | Control ID |
| B | Control name |
| E | Tested in (home audit) |
| F, G, H | Month audited in 2027, 2028, 2029 (`Jan`…`Sep`; blank when not due) |

**Control List** (header in row 2, data in rows 3–118): **B** control ID, **E** location, **Q / R / S** `Y` when due in 2027 / 2028 / 2029.

### A1. Month view – "Audit Schedule (Auto)"

Row 1 headers: **Year**, **Month no.**, **Month**, **Controls due**, **No. of controls**, **Audits**. Enter the formulas in row 2, then copy **A2:F2** down to row 37 (36 months).

**A2 – Year**

```excel
=2026+ROUNDUP((ROW()-1)/12,0)
```

**B2 – Month no.**

```excel
=MOD(ROW()-2,12)+1
```

**C2 – Month**

```excel
=INDEX({"Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"},B2)
```

??? tip "Troubleshooting"
    The month name must match the text in Coverage Plan F:H exactly. A fixed list is used rather than `TEXT(…,"mmm")`, because `TEXT` returns local month names in non-English versions of Excel.

**D2 – Controls due**

```excel
=TEXTJOIN(", ",TRUE,FILTER('Control Coverage Plan'!$A$2:$A$117,INDEX('Control Coverage Plan'!$F$2:$H$117,0,A2-2026)=C2,""))
```

??? tip "Troubleshooting"
    `INDEX(F:H,0,A2-2026)` picks the year's column: 2027 is F, 2028 is G, 2029 is H. If you add a fourth year, widen the range to `$F$2:$I$117`. A control showing **NOT SCHEDULED** in the Coverage Plan has a home audit with no month on the Audit Schedule tab, so it will not appear here.

**E2 – No. of controls**

```excel
=COUNTIF(INDEX('Control Coverage Plan'!$F$2:$H$117,0,A2-2026),C2)
```

??? tip "Troubleshooting"
    October to December should show 0, because audits run from January to September.

**F2 – Audits**

```excel
=IF(E2=0,"",TEXTJOIN(", ",TRUE,UNIQUE(FILTER('Control Coverage Plan'!$E$2:$E$117,INDEX('Control Coverage Plan'!$F$2:$H$117,0,A2-2026)=C2))))
```

??? tip "Troubleshooting"
    The audit name comes from Coverage Plan column E, the home audit. The `IF(E2=0,"",…)` keeps empty months blank instead of showing `#CALC!`.

#### Check (G1:J4)

Headers: G1 **Year**, H1 **Scheduled**, I1 **Should be**, J1 **Check**. Type `2027`, `2028` and `2029` in G2:G4. Enter H2, I2 and J2, then copy them down to row 4.

**H2 – Scheduled**

```excel
=SUMIFS(E:E,A:A,G2)
```

**I2 – Should be**

```excel
=COUNTIF(INDEX('Control List'!$Q$3:$S$118,0,G2-2026),"Y")
```

**J2 – Check**

```excel
=IF(H2=I2,"OK","CHECK")
```

??? tip "Troubleshooting"
    **CHECK** means a control is due (`Y`) but has no month. Look for **NOT SCHEDULED** in the Coverage Plan and give that home audit a month on the Audit Schedule tab.

### A2. One row per control – "Audit Schedule 2027-2029"

Row 1, A1:K1:

| A | B | C | D | E | F | G | H | I | J | K |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Year | Audit Title | Clause/Control | Control name | Month Due | Location | Auditor | Auditee | Date Scheduled | Previous audit | Audit Report |

Helper headers in M1:P1: **Yr**, **Mo**, **Audit**, **Ctrl**. Columns G:K are typed by hand.

**M2 – helper list** (one spill formula; it fills M:P)

```excel
=LET(ids,'Control Coverage Plan'!$A$2:$A$117,aud,'Control Coverage Plan'!$E$2:$E$117,mths,{"Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"},mo,VSTACK(IFERROR(XMATCH('Control Coverage Plan'!$F$2:$F$117,mths),0),IFERROR(XMATCH('Control Coverage Plan'!$G$2:$G$117,mths),0),IFERROR(XMATCH('Control Coverage Plan'!$H$2:$H$117,mths),0)),y,VSTACK(SEQUENCE(ROWS(ids),1,2027,0),SEQUENCE(ROWS(ids),1,2028,0),SEQUENCE(ROWS(ids),1,2029,0)),c,VSTACK(ids,ids,ids),a,VSTACK(aud,aud,aud),SORT(FILTER(HSTACK(y,mo,a,c),mo>0),{1,2,3,4}))
```

??? tip "Troubleshooting"
    `#SPILL!` means a cell in M:P below row 2 is not empty, or the tab is an Excel Table. `#NAME?` means your Excel version lacks VSTACK or HSTACK (Microsoft 365 is needed). A month cell that is blank or reads NOT SCHEDULED gives 0 and is filtered out.

Enter the visible columns in row 2 and copy A2:F2 down to row 240.

**A2 – Year**

```excel
=IF(M2="","",IF(M2=M1,"",M2))
```

**B2 – Audit Title**

```excel
=IF(M2="","",IF(AND(M2=M1,N2=N1,O2=O1),"",O2))
```

**C2 – Clause/Control**

```excel
=IF(M2="","",P2)
```

**D2 – Control name**

```excel
=IF(M2="","",XLOOKUP(P2,'Control Coverage Plan'!$A$2:$A$117,'Control Coverage Plan'!$B$2:$B$117,""))
```

**E2 – Month Due** (format the column as `mmm-yy`)

```excel
=IF(OR(M2="",B2=""),"",DATE(M2,N2,1))
```

**F2 – Location**

```excel
=IF(M2="","",XLOOKUP(P2,'Control List'!$B$3:$B$118,'Control List'!$E$3:$E$118,""))
```

??? tip "Troubleshooting"
    In the published sample, location (Central or Local) is on the Control List, column E. Coverage Plan column E holds the home audit, not the location.

**R1 – row count check**

```excel
=ROWS(M2#)
```

The result should be 233 in the worked example. Then follow [Finish both variants](#finish-both-variants).

---

## Variant B: Y/N + 12-month grid layout

Use this variant when your own Coverage Plan marks the audit month with a `1` in a 12-column grid for each year.

### Layout this variant reads

**Control Coverage Plan.** Column A is the control ID, rows 2–117. A `1` marks the month the control is audited.

| Columns | Contents |
| --- | --- |
| I | 2027 Y/N |
| J:U | Jan–Dec 2027 |
| V | 2028 Y/N |
| W:AH | Jan–Dec 2028 |
| AI | 2029 Y/N |
| AJ:AU | Jan–Dec 2029 |

Each year takes 13 columns: the Y/N flag, then 12 month columns. Inside `J:AU`, the month column is `(Year - 2027) * 13 + Month number`. January 2027 is column 1 (J), January 2028 is column 14 (W) and January 2029 is column 27 (AJ).

**Control List.** The control ID is in column B, with the header in row 2, so the IDs used by the lookup run from row 3. The audit name is in column N.

### B1. Month view – "Audit Schedule (Auto)"

Row 1 headers are **Year**, **Month no.**, **Month**, **Controls due**, **No. of controls** and **Audits**. Enter the formulas in row 2, then copy **A2:F2** down to row 37.

**A2 – Year**

```excel
=2026+ROUNDUP((ROW()-1)/12,0)
```

??? tip "Troubleshooting"
    A single spilling formula for the whole block (for example `=LET(i,SEQUENCE(36),…HSTACK(…))`) returns `#SPILL!` when any target cell is not empty or the area is inside an Excel Table. Use one plain formula per row, copied down, as shown.

**B2 – Month no.**

```excel
=MOD(ROW()-2,12)+1
```

??? tip "Troubleshooting"
    One plain formula per row, copied down, avoids the `#SPILL!` problem described under A2.

**C2 – Month**

```excel
=TEXT(DATE(A2,B2,1),"mmm")
```

??? tip "Troubleshooting"
    One plain formula per row, copied down, avoids the `#SPILL!` problem described under A2. In a non-English version of Excel, `TEXT` returns local month names; that does not affect D2:F2, which use the month number.

**D2 – Controls due**

Lists the control IDs that have a `1` in this row's year and month.

```excel
=TEXTJOIN(", ",TRUE,FILTER('Control Coverage Plan'!$A$2:$A$117,(INDEX('Control Coverage Plan'!$J$2:$AU$117,0,(A2-2027)*13+B2)&"")="1",""))
```

??? tip "Troubleshooting"
    This formula expects a Y/N column plus 12 month columns per year with a `1` marker. If your Coverage Plan has one month column per year and an audit-name column, use [Variant A](#variant-a-published-sample-layout-default) instead. `(Year-2027)*13+Month` picks the right month column. The `&""` makes it work whether the `1` is stored as a number or as text.

**E2 – No. of controls**

```excel
=SUMPRODUCT(--((INDEX('Control Coverage Plan'!$J$2:$AU$117,0,(A2-2027)*13+B2)&"")="1"))
```

??? tip "Troubleshooting"
    Uses the same column arithmetic as D2. October to December should show 0, because audits run from January to September.

**F2 – Audits**

Looks those control IDs up on the Control List and returns the distinct audit names. The cell stays blank when the month has no controls.

```excel
=LET(c,FILTER('Control Coverage Plan'!$A$2:$A$117,(INDEX('Control Coverage Plan'!$J$2:$AU$117,0,(A2-2027)*13+B2)&"")="1",""),IF(E2=0,"",TEXTJOIN(", ",TRUE,UNIQUE(XLOOKUP(c,'Control List'!$B$3:$B$118,'Control List'!$N$3:$N$118,"?")))))
```

??? tip "Troubleshooting"
    The control IDs are in Control List column B (header in row 2), so the lookup range is `B3:B118`, not column A. If the audit name is not in column N, change both N references. A `?` means a control ID could not be matched, often because of different spelling such as `A.5.1` and `A 5.1`.

#### Check (G1:J4)

The check sits in **G1:J4**, beside the schedule. It is not part of the block copied down to row 37.

Headers: G1 **Year**, H1 **Scheduled**, I1 **Should be**, J1 **Check**. Type `2027`, `2028` and `2029` in G2:G4.

| | G | H | I | J |
| --- | --- | --- | --- | --- |
| 1 | Year | Scheduled | Should be | Check |
| 2 | 2027 | H2 | I2 | J2 |
| 3 | 2028 | H3 | I3 | J3 |
| 4 | 2029 | H4 | I4 | J4 |

**H2 – Scheduled** (copy to H4)

```excel
=SUMIFS(E:E,A:A,G2)
```

??? tip "Troubleshooting"
    Copy H2 down to H4. It totals column E for the year in column G.

**I2 – Should be (2027)**

```excel
=COUNTIF('Control Coverage Plan'!$I$2:$I$117,"Y")
```

??? tip "Troubleshooting"
    Each year has its own Y/N column, so I2, I3 and I4 are entered separately rather than copied down.

**I3 – Should be (2028)**

```excel
=COUNTIF('Control Coverage Plan'!$V$2:$V$117,"Y")
```

??? tip "Troubleshooting"
    Each year has its own Y/N column, so I2, I3 and I4 are entered separately rather than copied down.

**I4 – Should be (2029)**

```excel
=COUNTIF('Control Coverage Plan'!$AI$2:$AI$117,"Y")
```

??? tip "Troubleshooting"
    Each year has its own Y/N column, so I2, I3 and I4 are entered separately rather than copied down.

**J2 – Check** (copy to J4)

```excel
=IF(H2=I2,"OK","CHECK")
```

??? tip "Troubleshooting"
    **CHECK** means a control has a Y but no month, a `1` under an N year, or a `1` in more than one month.

The Times column (AV) on the Coverage Plan showing 0 means that control is not scheduled in any year.

<a id="9-december-2026-audit-schedule-2027-2029-one-row-per-control-years-stacked"></a>

### B2. One row per control – "Audit Schedule 2027-2029"

Builds one row per control, grouped under its audit, sorted by year, then month, then audit, then control. Each month can hold two or three audit groups. Year and audit title show only on the first row of a group, so they look merged.

Row 1, A1:K1:

| A | B | C | D | E | F | G | H | I | J | K |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Year | Audit Title | Clause/Control | Control name | Month Due | Location | Auditor | Auditee | Date Scheduled | Previous audit | Audit Report |

Helper headers in M1:P1: **Yr**, **Mo**, **Audit**, **Ctrl**. Columns G:K are typed by hand.

**M2 – helper list** (enter once; it is a single spill formula and fills M:P. Keep M:P empty below row 2.)

```excel
=LET(ids,'Control Coverage Plan'!$A$2:$A$117,f,LAMBDA(g,BYROW((g&"")="1",LAMBDA(r,IFERROR(XMATCH(TRUE,r),0)))),mo,VSTACK(f('Control Coverage Plan'!$J$2:$U$117),f('Control Coverage Plan'!$W$2:$AH$117),f('Control Coverage Plan'!$AJ$2:$AU$117)),y,VSTACK(SEQUENCE(ROWS(ids),1,2027,0),SEQUENCE(ROWS(ids),1,2028,0),SEQUENCE(ROWS(ids),1,2029,0)),c,VSTACK(ids,ids,ids),a,XLOOKUP(c,'Control List'!$B$3:$B$118,'Control List'!$N$3:$N$118,"?"),SORT(FILTER(HSTACK(y,mo,a,c),mo>0),{1,2,3,4}))
```

??? tip "Troubleshooting"
    `#SPILL!` means something is in M:P below row 2, or the tab is an Excel Table. `#NAME?` means your Excel version lacks BYROW, LAMBDA or VSTACK (Microsoft 365 is needed). If a control has two 1s in the same year, only the first month is used.

Enter these in row 2 and copy A2:F2 down to row 240.

**A2 – Year**

```excel
=IF(M2="","",IF(M2=M1,"",M2))
```

**B2 – Audit Title**

```excel
=IF(M2="","",IF(AND(M2=M1,N2=N1,O2=O1),"",O2))
```

**C2 – Clause/Control**

```excel
=IF(M2="","",P2)
```

**D2 – Control name**

```excel
=IF(M2="","",XLOOKUP(P2,'Control Coverage Plan'!$A$2:$A$117,'Control Coverage Plan'!$B$2:$B$117,""))
```

**E2 – Month Due** (format the column as `mmm-yy`)

```excel
=IF(OR(M2="",B2=""),"",DATE(M2,N2,1))
```

**F2 – Location**

```excel
=IF(M2="","",XLOOKUP(P2,'Control Coverage Plan'!$A$2:$A$117,'Control Coverage Plan'!$E$2:$E$117,""))
```

**R1 – row count check**

```excel
=ROWS(M2#)
```

??? tip "Troubleshooting"
    The result should equal the total controls due across the three years (78 + 78 + 77 = 233 in the worked example). Any `?` in Audit Title means a control has no audit name in Control List column N.

---

## Finish both variants

**Line between audit groups.** Select A2:K240 on the one-row-per-control tab. Choose Conditional Formatting, New Rule, Use a formula:

```excel
=$B2<>""
```

Set a top border, then hide columns M:P.

!!! tip
    Once the schedule is final, paste it as values and merge the Year and Audit Title cells properly.

The change history for this page is in the [changelog](../about/changelog.md).
