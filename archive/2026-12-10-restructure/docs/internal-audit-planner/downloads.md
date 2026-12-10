---
comments: true
---

# Downloads

All of the Internal Audit Planner files can be downloaded from this page, or browsed in the [repository folder](https://github.com/Jacnjill/grc-powerbi-dashboard-template/tree/main/sample-data/internal-audit-planner). The workbook, CSVs and Word files are **fictional templates**. They must not be used as live evidence or as a report of any real organisation.

Site links below are the built copies. Raw GitHub URLs point at the same files on the `main` branch.

## Sample plan

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [Internal_Audit_Plan_SAMPLE.xlsx](../downloads/Internal_Audit_Plan_SAMPLE.xlsx) | Workbook with Plan, Calendar and Key tabs. Frozen headers, filters, a Status drop-down, and priority colours. 116 fictional rows for Example Org. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Plan_SAMPLE.xlsx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Plan_SAMPLE.xlsx) |
| [plan.csv](../downloads/plan.csv) | CSV copy of the Plan tab. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/plan.csv](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/plan.csv) |
| [calendar.csv](../downloads/calendar.csv) | CSV copy of the Calendar tab (one row per control-month). | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/calendar.csv](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/calendar.csv) |

## Control List workbook (Excel 365)

The newer, formula-driven design: priority from previous findings, a rotation across 2027–2029, home audits that keep the familiar function-based audit grouping, an Audit Calendar and a Checks tab. Every cell that is not yellow is a live formula. See [How it was built](how-it-was-built.md) for each formula explained.

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [Internal_Audit_Plan_Control_List_SAMPLE.xlsx](../downloads/Internal_Audit_Plan_Control_List_SAMPLE.xlsx) | README, Control List (116 rows), Previous Findings (218 synthetic results), Checks, Audit Calendar, Control Coverage Plan and Lists tabs. Needs Excel for Microsoft 365 or Excel 2021+. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Plan_Control_List_SAMPLE.xlsx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Plan_Control_List_SAMPLE.xlsx) |
| [generate_control_list_workbook.py](../downloads/generate_control_list_workbook.py) | Rebuilds the Control List workbook (same fictional data every time). | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_control_list_workbook.py](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_control_list_workbook.py) |

## Control-based schedule workbook (Excel 365)

The worked control-based schedule: Audit Schedule (one month per audit, used in 2027, 2028 and 2029), Control Coverage Plan (all 116 controls with the month they are audited in each year, plus a summary), and the Control List and Previous Findings working behind them. See the [Control-based schedule](control-based-schedule.md) page for the same results as tables.

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [Internal_Audit_Plan_Control_Based_SAMPLE.xlsx](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx) | README, Audit Schedule, Control Coverage Plan, Control List, Previous Findings, Checks and Lists tabs. Needs Excel for Microsoft 365 or Excel 2021+. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx) |
| [generate_control_based_workbook.py](../downloads/generate_control_based_workbook.py) | Rebuilds the workbook and the Control-based schedule page (same fictional data every time). | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_control_based_workbook.py](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_control_based_workbook.py) |

## Location matrix

A wide view of the same sample plan: one column per clause and Annex A control, one row per location. See the [location matrix](location-matrix.md) page for a transposed preview and a key.

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [Clause_Control_Location_Matrix_SAMPLE.xlsx](../downloads/Clause_Control_Location_Matrix_SAMPLE.xlsx) | All years, 2027, 2028, 2029, Header text and Key tabs. 116 control columns, four location rows, Short/Full headers (cell B2), priority colours. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Clause_Control_Location_Matrix_SAMPLE.xlsx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Clause_Control_Location_Matrix_SAMPLE.xlsx) |
| [location_matrix.csv](../downloads/location_matrix.csv) | Long CSV: one row per location and control, including a Full description column. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/location_matrix.csv](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/location_matrix.csv) |

## Templates

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [Internal_Audit_Report_TEMPLATE.docx](../downloads/Internal_Audit_Report_TEMPLATE.docx) | Generic control-based audit report, with a Control Test Record, Observation finding type, entity field, trail ownership and timescales. Replace every `[placeholder]`. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Report_TEMPLATE.docx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Report_TEMPLATE.docx) |
| [Internal_Audit_Process_TEMPLATE.docx](../downloads/Internal_Audit_Process_TEMPLATE.docx) | Generic internal audit process aligned with the report template and with ISO/IEC 27001:2022 clause 9.2.2. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Process_TEMPLATE.docx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Process_TEMPLATE.docx) |

## Generator

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [generate_internal_audit_plan.py](../downloads/generate_internal_audit_plan.py) | Rebuilds the workbook, location matrix, CSVs and Word templates. Run from the repository root. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_internal_audit_plan.py](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_internal_audit_plan.py) |

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_internal_audit_plan.py
python3 scripts/generate_control_list_workbook.py
python3 scripts/generate_control_based_workbook.py --page
```

Python 3 with `openpyxl` and `python-docx` is required only if you want to regenerate the files.
