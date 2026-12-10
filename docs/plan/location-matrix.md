---
comments: true
purpose: See, for every clause and Annex A control, where it is tested and in which months.
roles: [auditor, grc, owner]
inputs: The default control-based plan.
outputs: A location-by-control matrix (Excel) and a long CSV.
tools: Excel, Google Sheets or LibreOffice.
downloads: [Clause_Control_Location_Matrix_SAMPLE.xlsx, location_matrix.csv]
next: {title: Audit process, url: ../run/audit-process.md}
---

# Location matrix

A wide Excel view of the default [control-based plan](worked-schedule.md): **every ISO/IEC 27001:2022 clause and every Annex A control is its own column**, and **each row is a location where the test is performed**. Each cell shows the months in which the control is audited there.

The workbook and the tables on this page are **fictional**. They belong to Example Org and must not be used as live evidence.

## How to read it

The workbook has **117 columns** (Location, plus 23 clauses and 93 Annex A controls) and **four location rows**: HQ, Entity A, Entity B and Entity C. The first column and the top five rows (title, header-style selector and the display header) are frozen. Clause columns and Annex A columns can be collapsed with Excel's outline controls.

### Short or Full headers

Each clause and Annex A column has two headers, and you can choose which one is shown:

- **Short** (the default): the control ID and short title, for example `A.5.1 Policies for information security`.
- **Full**: the control ID plus an original planning summary of what the requirement covers, tagged with its theme and whether it is tested as Central, Local or Physical. These summaries are written for this kit. They are **not** copied from ISO/IEC 27001 and they are not a substitute for the standard.

To switch, in a way that works in Excel, Google Sheets and LibreOffice:

1. On any year sheet, go to cell **B2** (Header style) and choose **Short** or **Full** from the drop-down. The display header in row 5 updates at once. Each year sheet has its own B2.
2. Optionally, in Excel or LibreOffice, click the outline **+ / −** at the left of row 5 to show or hide the two source header rows (rows 3 and 4). Google Sheets always honours the B2 drop-down; the outline buttons may not appear after an import, but you can still unhide rows 3 and 4, or use the **Header text** sheet, which lists every Short and Full header in a readable table.

The Key tab repeats these instructions. The table below explains each kind of cell.

| Cell | Meaning |
| --- | --- |
| A coloured date, such as `Mar 2027; Mar 2029` | The control is audited at that location in those months. Rose is High, amber is Medium, green is Low. |
| `N/A – central (HQ)` | The control is operated once for the group and tested only at HQ. The other entities rely on that test. |
| Blank | The control is in scope at that location, but is not due in the year (or years) shown on that sheet. |

Where a test happens follows the [method](method.md#operation-central-local-or-physical):

- **Central**: tested once, at HQ, desk-based or remotely.
- **Local**: tested at all four locations in the home audit's month, remotely where possible.
- **Physical**: belongs to the Physical Security audit and is tested on site at every location in that audit's month (March in the sample).

There is no Entity A, B or C fieldwork in July or August: audits that include them run between January and June or in September.

The All years sheet lists every planned month in the 2027–2029 cycle. Use the year tabs when you want a single year at a time.

## Preview

The Excel file is too wide to show as-is in a browser, so the preview below is **transposed**: each row is a clause or Annex A control, and each column is a location. Tick **Show full descriptions** to add a Summary column, or hover a control name to read the same text.

??? note "Preview: 116 controls by location"

    --8<-- "docs/includes/location-matrix-preview.md"

## Rebuild

The matrix is generated from the default control-based workbook. From the repository root:

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_control_based_workbook.py --page
python3 scripts/generate_internal_audit_plan.py
```

To use your own programme, change the Control List and Audit Schedule in the control-based workbook (see [build the plan](build-the-plan.md)), then rebuild.
