---
comments: true
---

# Audit Schedule (Auto) - Excel formulas

## 9 December 2026 - Audit Schedule 2027-2029 (one row per control, years stacked)

Builds one row per control, grouped under its audit, sorted by year, then month, then audit, then control. Each month can hold two or three audit groups. Year and audit title show only on the first row of a group so they look merged.

Build this on a new blank tab named `Audit Schedule 2027-2029`. Do not format it as an Excel Table. Spill formulas fail inside tables.

### Step 1 - headers

Row 1, A1:K1:

| A | B | C | D | E | F | G | H | I | J | K |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Year | Audit Title | Clause/Control | Control name | Month Due | Location | Auditor | Auditee | Date Scheduled | Previous audit | Audit Report |

Helper headers in M1:P1: **Yr**, **Mo**, **Audit**, **Ctrl**. Columns G:K are typed by hand.

### Step 2 - helper list

Enter this once in M2. It is a single spill formula and fills M:P. Keep M:P empty below row 2.

```excel
=LET(ids,'Control Coverage Plan'!$A$2:$A$117,f,LAMBDA(g,BYROW((g&"")="1",LAMBDA(r,IFERROR(XMATCH(TRUE,r),0)))),mo,VSTACK(f('Control Coverage Plan'!$J$2:$U$117),f('Control Coverage Plan'!$W$2:$AH$117),f('Control Coverage Plan'!$AJ$2:$AU$117)),y,VSTACK(SEQUENCE(ROWS(ids),1,2027,0),SEQUENCE(ROWS(ids),1,2028,0),SEQUENCE(ROWS(ids),1,2029,0)),c,VSTACK(ids,ids,ids),a,XLOOKUP(c,'Control List'!$B$3:$B$118,'Control List'!$N$3:$N$118,"?"),SORT(FILTER(HSTACK(y,mo,a,c),mo>0),{1,2,3,4}))
```

!!! note "Notes / what didn't work"
    `#SPILL!` means something is in M:P below row 2 or the tab is a table. `#NAME?` means the Excel version lacks BYROW/LAMBDA/VSTACK (needs Microsoft 365). If a control has two 1s in the same year, only the first month is used.

### Step 3 - visible columns

Enter these in row 2 and copy A2:F2 down to row 240.

**A2 - Year**

```excel
=IF(M2="","",IF(M2=M1,"",M2))
```

**B2 - Audit Title**

```excel
=IF(M2="","",IF(AND(M2=M1,N2=N1,O2=O1),"",O2))
```

**C2 - Clause/Control**

```excel
=IF(M2="","",P2)
```

**D2 - Control name**

```excel
=IF(M2="","",XLOOKUP(P2,'Control Coverage Plan'!$A$2:$A$117,'Control Coverage Plan'!$B$2:$B$117,""))
```

**E2 - Month Due**

Format the column as `mmm-yy`.

```excel
=IF(OR(M2="",B2=""),"",DATE(M2,N2,1))
```

**F2 - Location**

```excel
=IF(M2="","",XLOOKUP(P2,'Control Coverage Plan'!$A$2:$A$117,'Control Coverage Plan'!$E$2:$E$117,""))
```

### Step 4 - line between groups

Select A2:K240. Conditional Formatting, New Rule, Use a formula:

```excel
=$B2<>""
```

Set a top border. Then hide columns M:P.

!!! tip
    Once final, paste as values and truly merge the Year and Audit Title cells.

### Check

In R1:

```excel
=ROWS(M2#)
```

The result should equal the total controls due across the three years (78 + 78 + 77 = 233 in the worked example). Any `?` in Audit Title means a control has no audit name in the Control List.

## Audit Schedule (Auto)

Builds a month-by-month audit schedule for 2027-2029 automatically from the Control Coverage Plan tab.

Put the formulas on a new tab named **Audit Schedule (Auto)**. Do not format that tab as an Excel Table. Row 1 headers are **Year**, **Month no.**, **Month**, **Controls due**, **No. of controls** and **Audits**. Enter the formulas in row 2, then copy **A2:F2** down to row 37.

## Assumed layout

**Control Coverage Plan.** Column A is the control ID, rows 2-117. A `1` marks the month the control is audited.

| Columns | Contents |
| --- | --- |
| I | 2027 Y/N |
| J:U | Jan-Dec 2027 |
| V | 2028 Y/N |
| W:AH | Jan-Dec 2028 |
| AI | 2029 Y/N |
| AJ:AU | Jan-Dec 2029 |

Each year takes 13 columns: the Y/N flag, then 12 month columns. Inside `J:AU`, the month column is `(Year - 2027) * 13 + Month number`. January 2027 is column 1 (J), January 2028 is column 14 (W) and January 2029 is column 27 (AJ).

**Control List.** The control ID is in column B, with the header in row 2, so the IDs used by the lookup run from row 3. The audit name is in column N.

## A2 - Year

```excel
=2026+ROUNDUP((ROW()-1)/12,0)
```

!!! note "What didn't work"
    First tried one spilling formula in A2 (`=LET(i,SEQUENCE(36),...HSTACK(...))`). It gave `#SPILL!` because the target cells were not empty / the area was inside an Excel Table. Replaced with simple per-row formulas copied down.

## B2 - Month no.

```excel
=MOD(ROW()-2,12)+1
```

!!! note "What didn't work"
    Part of the same `#SPILL!` fix - one plain formula per row instead of a spill.

## C2 - Month

```excel
=TEXT(DATE(A2,B2,1),"mmm")
```

!!! note "What didn't work"
    Part of the same `#SPILL!` fix.

## D2 - Controls due

Lists the control IDs that have a `1` in this row's year and month.

```excel
=TEXTJOIN(", ",TRUE,FILTER('Control Coverage Plan'!$A$2:$A$117,(INDEX('Control Coverage Plan'!$J$2:$AU$117,0,(A2-2027)*13+B2)&"")="1",""))
```

!!! note "What didn't work"
    The first version assumed the Coverage Plan had one month column per year (F/G/H) and an audit-name column. The real tab has a Y/N column plus 12 month columns per year with a 1 marker, so the formula was rewritten to pick the right month column with `(Year-2027)*13+Month`. The `&""` makes it work whether the 1 is stored as a number or text.

## E2 - No. of controls

```excel
=SUMPRODUCT(--((INDEX('Control Coverage Plan'!$J$2:$AU$117,0,(A2-2027)*13+B2)&"")="1"))
```

!!! note "What didn't work"
    Same column-layout fix as D2. Oct-Dec should show 0 because audits only run Jan-Sep.

## F2 - Audits

Looks those control IDs up on the Control List and returns the distinct audit names. The cell stays blank when the month has no controls.

```excel
=LET(c,FILTER('Control Coverage Plan'!$A$2:$A$117,(INDEX('Control Coverage Plan'!$J$2:$AU$117,0,(A2-2027)*13+B2)&"")="1",""),IF(E2=0,"",TEXTJOIN(", ",TRUE,UNIQUE(XLOOKUP(c,'Control List'!$B$3:$B$118,'Control List'!$N$3:$N$118,"?")))))
```

!!! note "What didn't work"
    First version looked up control IDs in Control List column A; the IDs are actually in column B (header in row 2), so the lookup range was changed to `B3:B118`. If the audit name is not in column N, change both N references. A `?` means a control ID could not be matched (often different spelling such as `A.5.1` vs `A 5.1`).

## Checks

The check sits in **G1:J4**, beside the schedule. It is not part of the block copied down to row 37.

Headers: G1 **Year**, H1 **Scheduled**, I1 **Should be**, J1 **Check**. Type `2027`, `2028` and `2029` in G2:G4.

| | G | H | I | J |
| --- | --- | --- | --- | --- |
| 1 | Year | Scheduled | Should be | Check |
| 2 | 2027 | H2 | I2 | J2 |
| 3 | 2028 | H3 | I3 | J3 |
| 4 | 2029 | H4 | I4 | J4 |

### H2 - Scheduled (copy to H4)

```excel
=SUMIFS(E:E,A:A,G2)
```

!!! note "What didn't work"
    No separate rewrite. Copy H2 down to H4; it totals column E for the year in column G.

### I2 - Should be (2027)

```excel
=COUNTIF('Control Coverage Plan'!$I$2:$I$117,"Y")
```

!!! note "What didn't work"
    Each year needs its own Y/N column, so these cannot simply be copied down.

### I3 - Should be (2028)

```excel
=COUNTIF('Control Coverage Plan'!$V$2:$V$117,"Y")
```

!!! note "What didn't work"
    Each year needs its own Y/N column, so these cannot simply be copied down.

### I4 - Should be (2029)

```excel
=COUNTIF('Control Coverage Plan'!$AI$2:$AI$117,"Y")
```

!!! note "What didn't work"
    Each year needs its own Y/N column, so these cannot simply be copied down.

### J2 - Check (copy to J4)

```excel
=IF(H2=I2,"OK","CHECK")
```

!!! note "What didn't work"
    The first explanation of this check was unclear; it is now laid out as a small 4-row table. CHECK means a control has a Y but no month, a 1 under an N year, or a 1 in more than one month.

## Final tip

The Times column (AV) on the Coverage Plan showing 0 means that control is not scheduled in any year.
