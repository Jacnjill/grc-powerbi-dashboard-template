---
comments: true
---

# Downloads

All of the build artefacts can be downloaded from this page, or browsed in the [repository](https://github.com/Jacnjill/grc-powerbi-dashboard-template). The sample workbook and CSVs are **fictional** and must not be used as live evidence.

## Sample data

| File | Description |
| --- | --- |
| [Continual_Improvement_Plan_SAMPLE.xlsx](downloads/Continual_Improvement_Plan_SAMPLE.xlsx) | Four-tab sample workbook: Internal Audit Findings (~60 fictional findings), Control Maturity (ISO 27001:2022 Annex A, 93 controls × four example countries), Risk Theme Mapping, and Owners |
| [findings.csv](downloads/findings.csv) | CSV copy of Internal Audit Findings |
| [control_maturity.csv](downloads/control_maturity.csv) | CSV copy of Control Maturity (wide layout, before the Power Query unpivot) |
| [risk_theme_mapping.csv](downloads/risk_theme_mapping.csv) | CSV copy of Risk Theme Mapping |
| [owners.csv](downloads/owners.csv) | CSV copy of Owners |
| [generate_sample_data.py](downloads/generate_sample_data.py) | Script that regenerates the workbook and CSVs |

To regenerate the sample files from the repository root (Python 3 with `openpyxl`):

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_sample_data.py
```

The four example entities in the sample are United Kingdom, Spain, France and Germany. Treat them as placeholders for any `<Entity>` grain you report on.

## Power BI theme

| File | Description |
| --- | --- |
| [powerbi-theme.json](downloads/powerbi-theme.json) | Importable Power BI theme (**View → Browse for themes**). Palette and RAG rules are described in [Theme and style](05-theme-and-style.md). |

## DAX measures

| File | Description |
| --- | --- |
| [measures.dax](downloads/measures.dax) | Full measure set (open, overdue, on-time closure, ageing, type counts, maturity, ownership, risk-candidate flags and heat-map scores), with comments. Paste into a measures table in Power BI Desktop. |

## Power Query (M) scripts

Copy these into blank queries in Power BI Desktop after creating the parameters. Details are in the [data model](02-data-model.md) and the [build checklist](06-build-checklist.md).

| File | Query name |
| --- | --- |
| [01-parameters.m](downloads/powerquery/01-parameters.m) | Parameters and a source-workbook staging note |
| [02-findings.m](downloads/powerquery/02-findings.m) | Fact Findings |
| [03-control-maturity.m](downloads/powerquery/03-control-maturity.m) | Fact Control Maturity (unpivots entity blocks) |
| [04-date-table.m](downloads/powerquery/04-date-table.m) | Dim Date |
| [05-controls.m](downloads/powerquery/05-controls.m) | Dim Control |
| [06-entities.m](downloads/powerquery/06-entities.m) | Dim Entity |
| [07-owners.m](downloads/powerquery/07-owners.m) | Dim Owner |
| [08-risk-themes.m](downloads/powerquery/08-risk-themes.m) | Dim Risk Theme |

The same files live in [`powerquery/`](https://github.com/Jacnjill/grc-powerbi-dashboard-template/tree/main/powerquery) in the repository.


## Internal Audit Planner

A control-based ISO/IEC 27001:2022 audit plan for a fictional Example Org, plus generic Word templates. See the [Internal Audit Planner](internal-audit-planner/index.md) section for the method and a walkthrough. These files are **fictional** and must not be used as live evidence.

Site links and [raw GitHub URLs](internal-audit-planner/downloads.md) are also listed on the planner downloads page.

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [Internal_Audit_Plan_SAMPLE.xlsx](downloads/Internal_Audit_Plan_SAMPLE.xlsx) | Plan, Calendar and Key tabs (116 fictional rows) | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Plan_SAMPLE.xlsx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Plan_SAMPLE.xlsx) |
| [plan.csv](downloads/plan.csv) | CSV copy of the Plan tab | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/plan.csv](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/plan.csv) |
| [calendar.csv](downloads/calendar.csv) | CSV copy of the Calendar tab | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/calendar.csv](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/calendar.csv) |
| [Clause_Control_Location_Matrix_SAMPLE.xlsx](downloads/Clause_Control_Location_Matrix_SAMPLE.xlsx) | Location-by-control matrix (All years, 2027, 2028, 2029, Header text, Key). Short/Full headers switched in cell B2. See the [location matrix](internal-audit-planner/location-matrix.md) page. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Clause_Control_Location_Matrix_SAMPLE.xlsx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Clause_Control_Location_Matrix_SAMPLE.xlsx) |
| [location_matrix.csv](downloads/location_matrix.csv) | Long CSV of the location matrix (one row per location and control, including a Full description column) | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/location_matrix.csv](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/location_matrix.csv) |
| [Internal_Audit_Report_TEMPLATE.docx](downloads/Internal_Audit_Report_TEMPLATE.docx) | Generic control-based audit report template | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Report_TEMPLATE.docx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Report_TEMPLATE.docx) |
| [Internal_Audit_Process_TEMPLATE.docx](downloads/Internal_Audit_Process_TEMPLATE.docx) | Generic internal audit process template | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Process_TEMPLATE.docx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Internal_Audit_Process_TEMPLATE.docx) |
| [generate_internal_audit_plan.py](downloads/generate_internal_audit_plan.py) | Regenerates the planner workbook, location matrix, CSVs and Word templates | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_internal_audit_plan.py](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/scripts/generate_internal_audit_plan.py) |

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_internal_audit_plan.py
```
