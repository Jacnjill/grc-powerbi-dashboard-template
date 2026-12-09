# Internal Audit Planner sample data

These files are **fictional sample data and templates** for the Internal Audit Planner. They describe a made-up organisation, Example Org, with entities HQ (UK), Entity FR, Entity DE and Entity ES. They are not from a real organisation and must not be used as live evidence. Every row in the workbook and CSVs is flagged `Fictional sample`.

| File | Contents |
| --- | --- |
| `Internal_Audit_Plan_SAMPLE.xlsx` | Three tabs: Plan (116 clause and Annex A rows), Calendar (control-months for 2027), and Key |
| `Internal_Audit_Plan_Control_List_SAMPLE.xlsx` | Control List design (Excel 365, live formulas): README, Control List, Previous Findings (218 synthetic results), Checks, Audit Calendar, Control Coverage Plan and Lists tabs. See the *How it was built* page |
| `Internal_Audit_Plan_Control_Based_SAMPLE.xlsx` | Worked control-based schedule (Excel 365, live formulas): Audit Schedule, Control Coverage Plan, Control List, Previous Findings (255 synthetic results), Checks and Lists tabs |
| `plan.csv` | CSV copy of the Plan tab |
| `calendar.csv` | CSV copy of the Calendar tab |
| `Clause_Control_Location_Matrix_SAMPLE.xlsx` | Location-by-control matrix: one column per clause and Annex A control, one row per location; All years, 2027, 2028, 2029, Header text and Key tabs; Short/Full headers switched from cell B2 |
| `location_matrix.csv` | Long CSV of the location matrix (one row per location and control, including a Full description column) |
| `Internal_Audit_Report_TEMPLATE.docx` | Generic control-based audit report, with placeholder fields |
| `Internal_Audit_Process_TEMPLATE.docx` | Generic internal audit process, with placeholder fields |

Regenerate from the repository root with:

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_internal_audit_plan.py
python3 scripts/generate_control_list_workbook.py   # Control List workbook only
python3 scripts/generate_control_based_workbook.py --page   # control-based workbook + docs page
```
