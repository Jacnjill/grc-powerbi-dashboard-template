// =============================================================================
// Query name: Fact Audit Log
// Enable load. Optional. Grain: one planned control-audit (one control due in
// one year), from the Audit Log tab of Findings_Tracker_TEMPLATE.xlsx.
// Feeds the audit-coverage measures (tested vs planned). Relate
// Fact Audit Log[Control_ID] to Dim Control[Control_ID] (many-to-one, single
// direction); clause rows (4.1–10.2) have no Dim Control row and stay unrelated.
// =============================================================================

let
    Source = Excel.Workbook(File.Contents(pTrackerPath), null, true),
    RawSheet = Source{[Item = pAuditLogSheet, Kind = "Sheet"]}[Data],
    Promoted = Table.PromoteHeaders(RawSheet, [PromoteAllScalars = true]),
    Kept = Table.SelectColumns(
        Promoted,
        {"Audit_ID", "Year", "Planned_Month", "Control_ID", "Control_Name", "Home_Audit",
         "Priority", "Operation", "Report_Issued", "Overall_Result"},
        MissingField.Ignore
    ),
    Typed = Table.TransformColumnTypes(
        Kept,
        {
            {"Audit_ID", type text},
            {"Year", Int64.Type},
            {"Planned_Month", type date},
            {"Control_ID", type text},
            {"Control_Name", type text},
            {"Home_Audit", type text},
            {"Priority", type text},
            {"Operation", type text},
            {"Report_Issued", type date},
            {"Overall_Result", type text}
        }
    ),
    Trimmed = Table.TransformColumns(
        Typed,
        {
            {"Audit_ID", Text.Trim, type text},
            {"Control_ID", Text.Trim, type text},
            {"Overall_Result", each if _ = null then null else Text.Upper(Text.Trim(_)), type text}
        }
    ),
    Result = Table.SelectRows(Trimmed, each [Audit_ID] <> null and [Audit_ID] <> "")
in
    Result
