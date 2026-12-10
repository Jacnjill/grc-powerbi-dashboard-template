---
comments: true
purpose: Keep one register of findings, trails and control-audits that the reports feed and the dashboard reads.
roles: [grc, auditor, risk, ciso]
inputs: Issued audit reports and the plan's Mail Merge Source.
outputs: A findings register with due dates, verification and risk links; an audit log for coverage.
tools: Excel (any recent version); Power BI Desktop to report on it.
downloads: [Findings_Tracker_TEMPLATE.xlsx, generate_findings_tracker.py]
next: {title: Finding codes and mapping, url: finding-codes.md}
---

# Findings tracker

The [findings tracker](../downloads/Findings_Tracker_TEMPLATE.xlsx) is the register that joins the planner and the dashboard. Its **Internal Audit Findings** tab uses the dashboard's column names, so Power BI can read it directly, and adds the audit columns the reports produce. The seed rows are the fictional findings from the [worked example](../start-here/worked-example.md).

## Tabs

The table lists each tab and what it is for.

| Tab | One row per | Used by |
| --- | --- | --- |
| README | — | How to use the workbook |
| Internal Audit Findings | Finding (NC, OFI or observation) | Dashboard `Fact Findings`; follow-up |
| Audit Trails | Audit trail (`TRAIL`) | Follow-up; next year's plan |
| SoA | Annex A control | [SoA link-up](../plan/soa-link-up.md); theme lookup |
| Audit Log | Planned control-audit | Dashboard `Fact Audit Log` (coverage) |
| Code Map | Result code | Type, severity and closure months for new rows |
| Lists | — | Drop-down values |

## Internal Audit Findings columns

The dashboard columns are specified on the [source workbook](../dashboard/source-workbook.md) page. The tracker adds eight audit columns, shown in bold.

| Column | Filled by | Notes |
| --- | --- | --- |
| Finding_ID | You | For example `IA-2027-001` |
| **Audit_ID** | You | From the report header, for example `2027-7` |
| **Result_Code** | You (drop-down) | `MAJNC`, `MINNC`, `OFI` or `OBS` |
| Finding_Title | You | Short title |
| Finding_Type | Formula | From the Code Map: `NC`, `OFI` or `OBS` |
| Severity | Formula, then you | Default from the Code Map; overwrite if the auditor judges it higher |
| Control_ID, Entity, Owner_ID, Owner_Name | You | Owner IDs match the dashboard's Owners sheet |
| Raised_Date | You | The report date |
| **Correction_Due** | Formula | NCs only: report date + 1 month |
| **CAP_Due** | Formula | NCs only: report date + 30 days |
| Target_Date | Formula | Report date + 3 months (major NC) or 6 months (minor NC, OFI); blank for observations |
| Status | You (drop-down) | `Open`, `In Progress`, `Closed` |
| Closed_Date | You | Only after verification |
| **Verified_By**, **Verified_Date** | Auditor | Who checked the fix, and when |
| **Retest_Month** | You | Month of the control's next audit |
| **Linked_Risk** | Risk manager | Risk-register ID, if the finding was promoted |
| Risk_Theme_ID, Risk_Theme | Formula | Looked up from the SoA tab |
| Description, Root_Cause, Source, Auditor | You | |
| Data_Flag | Sample only | Delete in live use |

The formulas fill new rows automatically. The seed rows hold values, because a file written by a script has no calculated results until Excel saves it.

!!! warning "Save in Excel before Power BI reads it"
    Power BI reads the last saved result of each formula. After you add rows, open and save the workbook in Excel once, so the type, severity and dates are stored.

## Using it with the dashboard

- **Findings**: set `pWorkbookPath` to the tracker and `pFindingsSheet` to `Internal Audit Findings`. The [Fact Findings query](../dashboard/data-model.md#fact-findings) keeps the dashboard columns and ignores the rest. If your Control Maturity, Risk Theme Mapping and Owners sheets live in another workbook, either copy them into the tracker or paste the findings rows into that workbook instead.
- **Coverage**: set `pTrackerPath` and load `powerquery/09-audit-log.m` to get `Fact Audit Log` and the coverage measures on the [KPIs and KRIs](../report/kpis-and-kris.md) page.

## Using it with the planner

- Copy the plan's **Mail Merge Source** rows into the **Audit Log** (`Audit_ID`, year, planned month, control, home audit, priority, operation). Fill `Report_Issued` and `Overall_Result` when each report is issued.
- At the annual plan review, copy each year's results into the plan's **Previous Findings** tab.

## Rebuild

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_findings_tracker.py
```

The script reads the plan workbook (for the Audit Log) and the dashboard sample's control-to-theme map, so run it after `generate_control_based_workbook.py`.
