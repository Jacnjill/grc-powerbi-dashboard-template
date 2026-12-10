---
comments: true
---

# Control-based audit report template (Word + Mail Merge)

**Added 10 December 2026**

One Word report per control-based audit. One Audit ID row is one control. The layout follows the [control-based schedule](control-based-schedule.md) on this site. The checklist for changing a department-shaped report is a different page: [Audit template and process](template-and-process.md).

## What it is

The draft is a Word document with real merge fields. The example is the same document with one sample row already filled in, so you can see the layout before connecting a spreadsheet.

Sections:

- Header table (audit, control, theme, entity or site, planned month, date, previous audits, auditors, auditees, other roles)
- Scope and criteria
- Executive summary
- Audit outcomes
- Nonconformity and opportunity-for-improvement tables
- Appendix – scope of the audit, with a colour key
- Appendix – evidence reviewed

**Red text is text to update or delete before sending.**

Closure timescales written into the tables:

| Item | Time |
| --- | --- |
| Correction | 1 month |
| Major nonconformity | 3 months |
| Minor nonconformity | 6 months |
| Opportunity for improvement | 6 months |

If an opportunity for improvement is still open after 1 year, a statement is needed: either a revised deadline, or an agreement not to proceed.

The scope appendix colours are: meets the requirement, observation or opportunity for improvement, minor nonconformity, major nonconformity, and outstanding audit trail.

## Download

- [Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx](downloads/Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx) – merge fields, this is the file you mail-merge
- [Control_Based_Audit_Template_EXAMPLE_2027-7.docx](downloads/Control_Based_Audit_Template_EXAMPLE_2027-7.docx) – the same layout, pre-filled with sample row 2027-7

## Prepare your Excel data source

Use one sheet with one row per audit. The header is in row 1. Do not merge cells. Do not leave a blank row above the headers.

Column headers, spelled exactly like this:

`Audit_ID`, `Year`, `Scheduled_Month`, `Entity_Site`, `Previous_Audit_IDs`, `Previous_Audit_Titles`, `Control_ID`, `Control_Name`, `Theme`

| Audit_ID | Year | Scheduled_Month | Entity_Site | Previous_Audit_IDs | Previous_Audit_Titles | Control_ID | Control_Name | Theme |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2027-1 | 2027 | January | Example Site | None | None | 4.1 | Understanding the organisation and its context | Clause |
| 2027-7 | 2027 | January | Example Site | None | None | A.5.6 | Contact with special interest groups | Organisational |
| 2027-12 | 2027 | March | Example Site | None | None | A.8.15 | Logging | Technological |

Tips:

- If the schedule shows the audit name only on the first row of a group (it looks merged), build a flat helper sheet with formulas so every row is complete.
- Close the workbook before merging.
- Save as `.xlsx`.
- Format dates and months as text if Word shows odd numbers.

## Step-by-step Mail Merge (Word for Microsoft 365, Windows)

1. Open the DRAFT template.
2. Go to Mailings > Start Mail Merge > Letters.
3. Go to Select Recipients > Use an Existing List and pick the workbook. Choose the sheet and tick "First row of data contains column headers".
4. Use Edit Recipient List to filter, for example by Year = 2027 or by specific Audit IDs, or sort by Audit_ID.
5. If your headers differ, use Match Fields (or right-click a field > Edit Field) to map them.
6. Use Preview Results with the arrows to check records.
7. Choose Finish & Merge > Edit Individual Documents > All. This creates one combined document with a section per record.
8. Save it.
9. To split it into one file per Audit ID: either merge one record at a time (Edit Individual Documents > Current record, then save as `Audit <Audit_ID> - <Control_ID>.docx`), or use the optional VBA macro below.
10. Complete or delete all red text before sending.

## An optional VBA macro

This loops the records of the active mail merge, merges each record into a new document, and saves `Audit <Audit_ID> - <Control_ID>.docx` in the same folder as the template.

Save the template first, with recipients already selected. Press Alt+F11, choose Insert > Module, paste the macro, and run `SplitAuditReports`. Macros may be blocked by company policy. `Audit_ID` and `Control_ID` must not contain characters that are illegal in a file name (`\ / : * ? " < > |`).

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

## Troubleshooting

- Fields show «Field» rather than values: click Preview Results.
- Wrong sheet listed: check the sheet name.
- "Data source contains no records": check for a blank row 1, or for filters that exclude every row.
- Leading zeros or dates look wrong: format the column as text.
- Merge fields don't update: select all and press F9.
- On a Mac the Mailings menu is similar. The macro needs adapting.

## Customise

Edit `tools/build_audit_template.py` and run it again, or edit the DRAFT document directly. Alt+F9 toggles field codes. Insert Merge Field adds a new one.

The script stops if a generated file is already in the output folder, so it does not overwrite an existing document. Move or delete that file before generating it again.

```bash
python tools/build_audit_template.py docs/internal-audit-planner/downloads
```
