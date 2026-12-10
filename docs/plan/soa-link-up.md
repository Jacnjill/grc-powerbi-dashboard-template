---
comments: true
purpose: Drive the plan's control list from the Statement of Applicability, and show applicable controls not yet tested.
roles: [grc, auditor, ciso]
inputs: Your Statement of Applicability (SoA).
outputs: A plan whose rows, Operation and home audits match the SoA, and a coverage check.
tools: Excel for Microsoft 365 or Excel 2021+; Power BI Desktop for the dashboard visual (optional).
downloads: [Findings_Tracker_TEMPLATE.xlsx, Internal_Audit_Plan_Control_Based_SAMPLE.xlsx]
next: {title: Location matrix, url: location-matrix.md}
---

# Link the plan to the SoA

The Statement of Applicability (clause 6.1.3 d) says which Annex A controls apply and why. The audit plan should test exactly those controls, plus all 23 clauses. Keeping the two in one place stops them drifting apart.

The [findings tracker](../downloads/Findings_Tracker_TEMPLATE.xlsx) has a minimal **SoA** tab you can use, or copy its columns into your own SoA.

## The SoA tab

One row per Annex A control (93 rows). The table below lists the columns.

| Column | Field | Type | Notes |
| --- | --- | --- | --- |
| A | Control_ID | Fixed | `A.5.1` … `A.8.34` |
| B | Control_Name | Fixed | Short reference title |
| C | Applicable | Input | `Yes` or `No` |
| D | Justification | Input | Why it is included or excluded |
| E | Implementation | Input | `Implemented`, `Partially implemented`, `Planned` or `Not implemented` |
| F | Operation | Input | `Central`, `Local` or `Physical` |
| G | Home_Audit | Input | The audit that tests it; must match the plan's audit titles |
| H | Next_Audit | Input or link | Month and year of the next planned audit |
| I–J | Risk_Theme_ID, Risk_Theme | Input | Used by the dashboard's risk pages |
| K | Open_Findings | Formula | Open findings for this control in the tracker |
| L | Last_Result | Input | Result code from the last audit |

The **Open_Findings** formula counts rows on the Internal Audit Findings tab for this control that are not closed:

```excel
=COUNTIFS('Internal Audit Findings'!$G$2:$G$400,A2,'Internal Audit Findings'!$O$2:$O$400,"<>Closed")
```

## Drive the Control List from the SoA

In the plan workbook, look up Operation and home audit from the SoA instead of typing them twice. Put the SoA tab in the plan workbook (or link to the tracker), then use these in the Control List. They are written for row 3; copy them down.

**Operation (column E)**, falling back to `Central` for clauses, which are not in the SoA:

```excel
=IFERROR(XLOOKUP(B3,SoA!$A$2:$A$94,SoA!$F$2:$F$94),"Central")
```

**Home audit (final) (column O)**, keeping the workbook's suggestion when the SoA has none:

```excel
=LET(h,XLOOKUP(B3,SoA!$A$2:$A$94,SoA!$G$2:$G$94,""),IF(h="",N3,h))
```

**Applicable check**: a new column that flags Control List rows the SoA has excluded, so you can delete them or keep them with a note:

```excel
=IF(LEFT(B3,2)<>"A.","Clause",XLOOKUP(B3,SoA!$A$2:$A$94,SoA!$C$2:$C$94,"Not in SoA"))
```

**SoA rows missing from the plan**: a check for the Checks tab. It counts applicable controls with no row on the Control List and should be 0:

```excel
=SUMPRODUCT((SoA!$C$2:$C$94="Yes")*(COUNTIF('Control List'!$B$3:$B$118,SoA!$A$2:$A$94)=0))
```

!!! note
    Replacing typed values with formulas means a change in the SoA flows into the plan. Re-run the **Checks** tab afterwards, because the rotation can move a few controls between years.

## Applicable controls not tested this cycle

On the dashboard, the **Controls Not Yet Tested In Cycle** measure counts controls in the Audit Log with no issued report yet. Load the tracker's **Audit Log** with `powerquery/09-audit-log.m` and see the [KPIs and KRIs](../report/kpis-and-kris.md) page.

A simple table visual makes the list visible:

- Rows: `Fact Audit Log[Control_ID]`, `Fact Audit Log[Control_Name]`, `Fact Audit Log[Home_Audit]`, `Fact Audit Log[Priority]`.
- Visual-level filter: `Control Audits Tested` is blank or 0.
- Conditional format the Priority column with the same colours as the location matrix.

Because the Audit Log is built from the plan, and the plan from the SoA, the list covers exactly the applicable controls and clauses.

In Excel, the same check on the SoA tab (a new column M) shows `Not tested` for applicable controls with no issued report in the tracker's Audit Log:

```excel
=IF(C2<>"Yes","",IF(COUNTIFS('Audit Log'!$D$2:$D$400,A2,'Audit Log'!$I$2:$I$400,"<>")=0,"Not tested",""))
```
