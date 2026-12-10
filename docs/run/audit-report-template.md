---
comments: true
purpose: Produce one consistent Word report per control-audit, filled from the plan with Word mail merge.
roles: [auditor, owner]
inputs: The Mail Merge Source tab of the plan workbook (one row per control-audit, with an Audit_ID).
outputs: One report per control, with a Control Test Record, findings tables and an evidence list.
tools: Microsoft Word with mail merge (Word for Microsoft 365 on Windows for the optional macro), and Excel.
downloads: [Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx, Control_Based_Audit_Template_EXAMPLE_2027-7.docx]
next: {title: Auditee guide, url: auditee-guide.md}
---

# Audit report template

One Word report per control-audit. One row of the plan's **Mail Merge Source** tab is one control tested in one year, identified by its `Audit_ID` (for example `2027-7`). The [audit process](audit-process.md) explains when each section is completed.

The **DRAFT** file has real merge fields. The **EXAMPLE** file is the same document with row `2027-7` already filled in (A.5.24, Data Protection audit, January 2027), so you can see the layout before you connect a spreadsheet. The example's findings are the ones used in the [worked example](../start-here/worked-example.md).

## What is in the report

The table below lists each section and what goes in it.

| Section | Contents |
| --- | --- |
| Header table | Audit ID, control, theme, home audit, entity or site, planned month, report date, previous audit IDs and titles, auditors, auditees, other roles. Merge fields fill the first nine. |
| Audit scope and criteria | Scope worded around the control, not a department: the design and operating effectiveness of the control, as applied at the entity or site, for the period tested. Audit criteria rows list the requirement, policy or procedure clause tested. |
| Control Test Record | Test performed (inquiry, inspection, observation, re-performance), population, sample size and selection, result code, evidence references. Complete the test, population and sample **before** fieldwork. |
| Executive summary | One or two paragraphs for the control owner and their line management. |
| Audit outcomes | Open actions from previous audits, and the number of NCs, OFIs and observations raised. |
| Findings | Separate tables for nonconformities, opportunities for improvement and observations. Each has a requirement, finding, evidence, root cause (NCs), correction and corrective action, owner and due dates. |
| Appendix – Scope of audit | The control and its result code, with the colour key below. |
| Appendix – Evidence reviewed | One line per evidence item: reference, name with system or repository and version, who provided it, date. |

**Red text is guidance. Update or delete it before you issue the report.** The last table in the DRAFT ("How to use") is also deleted before issue.

### Result codes and colour key

The report concludes each control with one result code. The same codes are used in the planner's Previous Findings tab, the [findings tracker](../track/findings-tracker.md) and the scope appendix. The [finding codes](../track/finding-codes.md) page maps them to dashboard finding types.

| Code | Meaning | Colour |
| --- | --- | --- |
| `MEETS` | Meets the requirement | Green |
| `OBS` / `OFI` | Observation, or opportunity for improvement | Yellow |
| `MINNC` | Minor nonconformity: a single, isolated failure to meet a requirement that does not significantly affect the ISMS's ability to achieve its intended outcomes | Orange |
| `MAJNC` | Major nonconformity: the absence or systemic failure of a control, or several related minor NCs | Red |
| `TRAIL` | Audit trail: a topic or related control that could not be covered in depth and is followed up later | Purple |

An **observation** is a condition that does not breach a requirement yet but could lead to a nonconformity if not addressed. No formal corrective action is needed; the owner records a response and the point is re-checked at the next audit of the control.

### Timescales

The report and the process use the same timescales. They are on one page: [timescales](timescales.md).

## Prepare the data source

Use the **Mail Merge Source** tab of the plan workbook. It is a flat table: one row per control-audit, headers in row 1, no merged cells, values rather than formulas, so Word can read it. Its columns are:

`Audit_ID`, `Year`, `Scheduled_Month`, `Home_Audit`, `Entity_Site`, `Previous_Audit_IDs`, `Previous_Audit_Titles`, `Control_ID`, `Control_Name`, `Theme`, `Priority`, `Operation`

The first rows of the sample are shown on the [worked schedule](../plan/worked-schedule.md#mail-merge-source) page. When a control has no previous audits, the two `Previous_Audit_` columns say `None recorded`, so the report never reads "None – None".

To build the tab for your own plan:

1. Build the one-row-per-control schedule with the [schedule formulas](../plan/schedule-formulas.md) (A2 or B2).
2. Copy it and **Paste Special → Values** into a new tab named `Mail Merge Source`. Fill the audit name and year down so every row is complete.
3. Add the `Audit_ID` column. With `Year` in column B, this numbers the rows `2027-1`, `2027-2` and so on:

    ```excel
    =B2&"-"&COUNTIF(B$2:B2,B2)
    ```

4. Paste the Audit_ID column as values too, so the IDs do not change when you re-sort.
5. Copy each Audit_ID into the **Audit Log** tab of the [findings tracker](../track/findings-tracker.md), so coverage can be measured.

Close the workbook before you merge, and save it as `.xlsx`.

## Mail merge, step by step (Word for Microsoft 365, Windows)

1. Open the DRAFT template.
2. Go to **Mailings → Start Mail Merge → Letters**.
3. Go to **Select Recipients → Use an Existing List** and pick the plan workbook. Choose the `Mail Merge Source` sheet and tick **First row of data contains column headers**.
4. Use **Edit Recipient List** to filter, for example by `Year` = 2027 or by specific Audit IDs, or to sort by `Audit_ID`.
5. If your headers differ, use **Match Fields** (or right-click a field → Edit Field) to map them.
6. Use **Preview Results** and the arrows to check records.
7. Choose **Finish & Merge → Edit Individual Documents → All**. This creates one combined document with a section per record.
8. Save it.
9. To split it into one file per Audit ID, either merge one record at a time (**Edit Individual Documents → Current record**, then save as `Audit <Audit_ID> - <Control_ID>.docx`), or use the optional macro below.
10. Complete or delete all red text before you send the report.

## Optional macro: one file per Audit ID

This loops through the records of the active mail merge, merges each record into a new document, and saves `Audit <Audit_ID> - <Control_ID>.docx` in the same folder as the template.

Save the template first, with recipients already selected. Press **Alt+F11**, choose **Insert → Module**, paste the macro, and run `SplitAuditReports`. Your organisation's policy may block macros. `Audit_ID` and `Control_ID` must not contain characters that are not allowed in a file name (`\ / : * ? " < > |`).

```vba
Sub SplitAuditReports()
    Dim mainDoc As Document
    Dim i As Long
    Dim firstRec As Long
    Dim lastRec As Long
    Dim auditId As String
    Dim controlId As String
    Dim folder As String

    Set mainDoc = ActiveDocument
    folder = mainDoc.Path
    If Len(folder) = 0 Then
        MsgBox "Save the template before running this macro."
        Exit Sub
    End If

    With mainDoc.MailMerge
        firstRec = .DataSource.FirstRecord
        lastRec = .DataSource.LastRecord
        If firstRec = wdDefaultFirstRecord Then
            .DataSource.ActiveRecord = wdFirstRecord
            firstRec = .DataSource.ActiveRecord
        End If
        If lastRec = wdDefaultLastRecord Then
            .DataSource.ActiveRecord = wdLastRecord
            lastRec = .DataSource.ActiveRecord
        End If

        For i = firstRec To lastRec
            mainDoc.Activate
            .DataSource.ActiveRecord = i
            auditId = Trim$(CStr(.DataSource.DataFields("Audit_ID").Value))
            controlId = Trim$(CStr(.DataSource.DataFields("Control_ID").Value))
            .Destination = wdSendToNewDocument
            .DataSource.FirstRecord = i
            .DataSource.LastRecord = i
            .Execute Pause:=False
            ActiveDocument.SaveAs2 FileName:=folder & Application.PathSeparator & _
                "Audit " & auditId & " - " & controlId & ".docx"
            ActiveDocument.Close SaveChanges:=False
        Next i

        .DataSource.FirstRecord = wdDefaultFirstRecord
        .DataSource.LastRecord = wdDefaultLastRecord
        .DataSource.ActiveRecord = wdFirstRecord
    End With
End Sub
```

??? tip "Troubleshooting"
    - **Fields show «Field» rather than values.** Click **Preview Results**.
    - **The wrong sheet is listed.** Check the sheet name is exactly `Mail Merge Source`.
    - **"Data source contains no records".** Check for a blank row 1, or for filters that exclude every row.
    - **Fields are blank for every record.** The tab holds formulas rather than values: Word reads the last saved result, and a file written by a script has none. Paste the tab as values and save it in Excel.
    - **Leading zeros or dates look wrong.** Format the column as text.
    - **Merge fields don't update.** Select all and press **F9**.
    - **On a Mac** the Mailings menu is similar, but the macro needs adapting.

## Customise the template

Edit the DRAFT document directly (**Alt+F9** toggles field codes; **Insert Merge Field** adds one), or edit the generator and rebuild both files. From the repository root:

```bash
pip install -r scripts/requirements.txt
python3 scripts/build_audit_template.py --force
```

The script writes to `sample-data/internal-audit-planner/`, and the site build copies both files to the downloads. Without `--force` it stops rather than overwrite an existing file.
