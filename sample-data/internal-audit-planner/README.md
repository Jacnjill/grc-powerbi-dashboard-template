# Internal Audit Planner sample data

These files are **fictional sample data and templates** for the Internal Audit Planner. They describe a made-up organisation, Example Org, with entities HQ, Entity A, Entity B and Entity C. They are not from a real organisation and must not be used as live evidence. Every row in the workbooks and CSVs is flagged `Fictional sample`.

The documentation site explains each file: see [Downloads](https://jacnjill.github.io/grc-powerbi-dashboard-template/downloads/).

| File | Contents |
| --- | --- |
| `Internal_Audit_Plan_Control_Based_SAMPLE.xlsx` | **Default.** Worked control-based schedule (Excel 365, live formulas): Audit Schedule, Control Coverage Plan, Control List, Previous Findings, Checks and Lists tabs |
| `Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx` | **Default.** Word mail-merge audit report template, one control per section |
| `Control_Based_Audit_Template_EXAMPLE_2027-7.docx` | Filled example of the report template for audit 2027-7 |
| `Internal_Audit_Process_TEMPLATE.docx` | Generic internal audit process, with placeholder fields |
| `Clause_Control_Location_Matrix_SAMPLE.xlsx` | Location-by-control matrix: one column per clause and Annex A control, one row per location; Short/Full headers switched from cell B2 |
| `location_matrix.csv` | Long CSV of the location matrix (one row per location and control) |
| `Internal_Audit_Plan_Control_List_SAMPLE.xlsx` | **Variant.** Control List design (Excel 365, live formulas), see the *Formula reference* page |
| `Internal_Audit_Plan_SAMPLE.xlsx` | **Alternative.** Manual tiered plan: Plan, Calendar and Key tabs |
| `plan.csv`, `calendar.csv` | CSV copies of the tiered plan's Plan and Calendar tabs |

The previous report template (`Internal_Audit_Report_TEMPLATE.docx`) is retired; a copy is kept under `archive/2026-12-10-restructure/`.

Regenerate from the repository root with:

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_control_based_workbook.py --page   # default workbook + worked-schedule page
python3 scripts/build_audit_template.py --force             # Word report template and example
python3 scripts/generate_internal_audit_plan.py             # tiered plan, location matrix, process template
python3 scripts/generate_control_list_workbook.py           # Control List variant
```
