---
comments: true
purpose: Map the audit report's result codes to the dashboard's finding types and severities.
roles: [grc, auditor]
inputs: Result codes from audit reports or the plan's Previous Findings.
outputs: Findings with Finding_Type and Severity the dashboard understands.
tools: Excel or Power Query.
downloads: [Findings_Tracker_TEMPLATE.xlsx]
next: {title: Risk-candidate rules, url: risk-candidate-rules.md}
---

# Finding codes and mapping

The planner and the audit reports use **result codes**; the dashboard uses **finding types** and **severities**. This table joins the two. The tracker's **Code Map** tab holds the same values and fills new rows from them.

| Result code | Meaning | Dashboard `Finding_Type` | Default `Severity` | Months to close | Notes |
| --- | --- | --- | --- | --- | --- |
| `MAJNC` | Major nonconformity | `NC` | High | 3 | Raise to **Critical** if the auditor judges it so (for example, a systemic failure across entities). |
| `MINNC` | Minor nonconformity | `NC` | Medium | 6 | Single, isolated failure. |
| `OFI` | Opportunity for improvement | `OFI` | Low | 6 | Raise to Medium if the auditor judges it so. |
| `OBS` | Observation | `OBS` | Low | — | No closure date; re-checked at the next audit. |
| `TRAIL` | Audit trail | Not a finding | — | — | Logged on the Audit Trails tab, not on the dashboard. Raises the control's priority in the planner. |
| `MEETS` | Meets the requirement | Not a finding | — | — | Recorded in the report and Previous Findings only. |

The dashboard's fourth type, **`Gap`**, has no audit result code. Use it for items from a gap assessment or a certification-body pre-assessment, logged with `Source` = *Gap assessment*.

### Other labels you may meet

If your existing reports or register use other words, map them once, here, before loading:

| You may see | Map to |
| --- | --- |
| Major, Major NC, Major non-conformity, Category 1 | `MAJNC` |
| Minor, Minor NC, Minor non-conformity, Category 2 | `MINNC` |
| Improvement, Recommendation, OFI | `OFI` |
| Observation, Comment, Note for attention | `OBS` |
| Conforms, Compliant, Effective, Met | `MEETS` |
| Open point, Follow-up, Trail | `TRAIL` |

## In Power Query

If your register holds result codes rather than finding types, add these steps to `Fact Findings` after `Promoted`. They create `Finding_Type` and a default `Severity` only where those columns are blank, and drop trails and `MEETS` rows.

```powerquery
    CodeMap = #table(
        type table [Result_Code = text, Map_Type = text, Map_Severity = text],
        {
            {"MAJNC", "NC",  "High"},
            {"MINNC", "NC",  "Medium"},
            {"OFI",   "OFI", "Low"},
            {"OBS",   "OBS", "Low"}
        }
    ),
    OnlyFindings = Table.SelectRows(Promoted, each List.Contains({"MAJNC", "MINNC", "OFI", "OBS"}, [Result_Code])),
    Joined = Table.NestedJoin(OnlyFindings, {"Result_Code"}, CodeMap, {"Result_Code"}, "Map", JoinKind.LeftOuter),
    Expanded = Table.ExpandTableColumn(Joined, "Map", {"Map_Type", "Map_Severity"}),
    WithType = Table.AddColumn(Expanded, "Finding_Type_Mapped",
        each if [Finding_Type] = null or [Finding_Type] = "" then [Map_Type] else [Finding_Type], type text),
    WithSeverity = Table.AddColumn(WithType, "Severity_Mapped",
        each if [Severity] = null or [Severity] = "" then [Map_Severity] else [Severity], type text),
    Cleaned = Table.RenameColumns(
        Table.RemoveColumns(WithSeverity, {"Finding_Type", "Severity", "Map_Type", "Map_Severity"}),
        {{"Finding_Type_Mapped", "Finding_Type"}, {"Severity_Mapped", "Severity"}}
    ),
```

Then change the next step (`Renamed`) to start from `Cleaned` instead of `Promoted`. If your register has no `Finding_Type` or `Severity` columns at all, drop them from the `Table.RemoveColumns` list.

## In Excel

The tracker does the same with a lookup on the Code Map. For a row with the result code in column C:

```excel
=IF($C2="","",IFERROR(INDEX('Code Map'!$C$2:$C$5,MATCH($C2,'Code Map'!$A$2:$A$5,0)),""))
```

Change `$C$2:$C$5` to `$D$2:$D$5` for the default severity.
