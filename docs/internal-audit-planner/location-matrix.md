---
comments: true
---

# Location matrix

A wide Excel view of the fictional [sample plan](sample-plan.md): **every ISO/IEC 27001:2022 clause and every Annex A control is its own column**, and **each row is the location where the test is performed**.

The workbook and the tables on this page are **fictional**. They belong to Example Org and must not be used as live evidence.

## Download

| File | Description | Raw GitHub URL |
| --- | --- | --- |
| [Clause_Control_Location_Matrix_SAMPLE.xlsx](../downloads/Clause_Control_Location_Matrix_SAMPLE.xlsx) | Workbook with All years, 2027, 2028, 2029 and Key tabs. One column per clause (4.1–10.2) and Annex A control (A.5.1–A.8.34). Four location rows. Cells show the planned month(s). | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Clause_Control_Location_Matrix_SAMPLE.xlsx](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/Clause_Control_Location_Matrix_SAMPLE.xlsx) |
| [location_matrix.csv](../downloads/location_matrix.csv) | Long CSV of the same data: one row per location and control, with 2027, 2028, 2029 and All years columns. | [https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/location_matrix.csv](https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/sample-data/internal-audit-planner/location_matrix.csv) |

All planner files are also listed on the [downloads](downloads.md) page.

## How to read it

The workbook has **117 columns** (Location, plus 23 clauses and 93 Annex A controls) and **four location rows**: HQ (UK), Entity FR, Entity DE and Entity ES. Headers are the control ID and its short title, for example `A.5.1 Policies for information security`. The first column and the header row are frozen. Clause columns and Annex A columns can be collapsed with Excel's outline controls.

| Cell | Meaning |
| --- | --- |
| A coloured date, such as `Mar 2027; Mar 2029` | The control is planned at that location in those months. Rose is High, amber is Medium, green is Standard. |
| `N/A – central (HQ)` | The control is operated once for the group and tested only at HQ (UK). The other entities rely on that test. |
| Blank | The control is in scope at that location, but is not scheduled in the year (or years) shown on that sheet. |

Where a test happens follows the [method](method.md):

- **Central** — tested once, at HQ (UK).
- **Local** — tested at all four entities in the same month, remotely where possible.
- **Physical** — tested on the sample visit calendar: Entity FR in April, Entity ES in May, Entity DE in June, HQ (UK) walk-rounds in September. High-tier physical controls also have an HQ follow-up in March.

There is no Entity FR, Entity DE or Entity ES fieldwork in July or August. Later-year months reuse the 2027 month where one exists. Standard-tier controls, which are not in 2027, are given a later-year month (documented on the Key tab).

The All years sheet lists every planned month in the 2027–2029 cycle. Use the year tabs when you want a single year at a time.

## Preview

The Excel file is too wide to show as-is in a browser, so the preview below is **transposed**: each row is a clause or Annex A control, and each column is a location. Use the year tabs, or download the workbook for the wide layout.

--8<-- "docs/internal-audit-planner/includes/location-matrix-preview.md"

## Rebuild

The matrix is generated from the same sample plan as the [planner workbook](downloads.md). From the repository root:

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_internal_audit_plan.py
```

Overwrite the sample months, entities and priorities before this is used for a real programme. The [how to use](how-to-use.md) page lists the steps.
