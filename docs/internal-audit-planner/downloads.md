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

## Templates

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [Internal_Audit_Report_TEMPLATE.docx](../downloads/Internal_Audit_Report_TEMPLATE.docx) | Generic control-based audit report, with a Control Test Record, Observation finding type, entity field, trail ownership and timescales. Replace every `[placeholder]`. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Report_TEMPLATE.docx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Report_TEMPLATE.docx) |
| [Internal_Audit_Process_TEMPLATE.docx](../downloads/Internal_Audit_Process_TEMPLATE.docx) | Generic internal audit process aligned with the report template and with ISO/IEC 27001:2022 clause 9.2.2. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Process_TEMPLATE.docx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Process_TEMPLATE.docx) |

## Generator

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [generate_internal_audit_plan.py](../downloads/generate_internal_audit_plan.py) | Rebuilds the workbook, CSVs and Word templates. Run from the repository root. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_internal_audit_plan.py](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_internal_audit_plan.py) |

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_internal_audit_plan.py
```

Python 3 with `openpyxl` and `python-docx` is required only if you want to regenerate the files.
