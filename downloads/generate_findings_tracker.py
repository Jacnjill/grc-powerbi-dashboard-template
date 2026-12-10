#!/usr/bin/env python3
"""Generate the findings / nonconformity tracker template.

Output: sample-data/Findings_Tracker_TEMPLATE.xlsx

The "Internal Audit Findings" tab uses the canonical column names that the dashboard's
Fact Findings query reads (docs/dashboard/source-workbook.md), plus planner columns
(Audit_ID, Result_Code) and follow-up columns. Seed rows come from the end-to-end
worked example and are written as values so Power BI can read them without a recalc;
the empty rows below them carry formulas that fill in type, severity and due dates.

    python3 scripts/generate_findings_tracker.py
"""
from __future__ import annotations

import calendar
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_control_based_workbook as cbw  # noqa: E402
from generate_sample_data import CONTROL_TO_THEME  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "sample-data" / "Findings_Tracker_TEMPLATE.xlsx"
DATA_FLAG = "Fictional sample"
LAST_ROW = 400

NAVY = "1B365D"
HEAD_FILL = PatternFill("solid", fgColor=NAVY)
HEAD_FONT = Font(name="Calibri", bold=True, color="FFFFFF")
INPUT_FILL = PatternFill("solid", fgColor="FFF9DB")
THIN = Border(*(Side(style="thin", color="BFBFBF"),) * 4)
WRAP = Alignment(wrap_text=True, vertical="top")

# Result code -> dashboard Finding_Type, default Severity, months to close (blank = not closed by date)
CODE_MAP = [
    ("MAJNC", "Major nonconformity", "NC", "High", 3,
     "Systemic failure, or several related minor NCs. Raise Severity to Critical if the auditor judges it so."),
    ("MINNC", "Minor nonconformity", "NC", "Medium", 6, "Single, isolated failure to meet a requirement."),
    ("OFI", "Opportunity for improvement", "OFI", "Low", 6,
     "Control meets the requirement but could be stronger. Raise to Medium if the auditor judges it so."),
    ("OBS", "Observation", "OBS", "Low", "",
     "No breach yet, but could lead to an NC. Owner records a response; re-checked at the next audit."),
]
TRAIL = ("TRAIL", "Audit trail",
         "A topic or related control not covered in depth. Tracked on the Audit Trails tab, not reported as a finding.")
MEETS = ("MEETS", "Meets the requirement", "Recorded in the Control Test Record and Previous Findings only.")

COLS = [
    ("Finding_ID", 13), ("Audit_ID", 10), ("Result_Code", 11), ("Finding_Title", 44), ("Finding_Type", 11),
    ("Severity", 10), ("Control_ID", 10), ("Entity", 11), ("Owner_ID", 10), ("Owner_Name", 16),
    ("Raised_Date", 12), ("Correction_Due", 13), ("CAP_Due", 12), ("Target_Date", 12), ("Status", 12),
    ("Closed_Date", 12), ("Verified_By", 16), ("Verified_Date", 13), ("Retest_Month", 12), ("Linked_Risk", 11),
    ("Risk_Theme_ID", 12), ("Risk_Theme", 28), ("Description", 50), ("Root_Cause", 36), ("Source", 16),
    ("Auditor", 20), ("Data_Flag", 16),
]
C = {name: L(i) for i, (name, _) in enumerate(COLS, 1)}
DERIVED = {"Finding_Type", "Severity", "Correction_Due", "CAP_Due", "Target_Date", "Risk_Theme_ID", "Risk_Theme"}

# Worked example: audit 2027-7 (A.5.24, Data Protection, January 2027) and two other January 2027 audits.
REPORT = date(2027, 1, 29)
SEED = [
    dict(Finding_ID="IA-2027-001", Audit_ID="2027-7", Result_Code="MINNC", Control_ID="A.5.24", Entity="Entity B",
         Owner_ID="OWN-08", Owner_Name="Owner 08",
         Finding_Title="Entity B incident playbook not updated after the 2026 contact-list change",
         Status="In Progress", Retest_Month="Jan 2028", Linked_Risk="R-014",
         Description="The Entity B incident response playbook still lists two former contacts and the old escalation "
                     "number. The HQ playbook was updated in 2026; Entity B's was not.",
         Root_Cause="No owner was set for keeping local playbooks in step with the group version.",
         Source="Internal audit", Auditor="Internal Audit (OWN-12)"),
    dict(Finding_ID="IA-2027-002", Audit_ID="2027-7", Result_Code="OFI", Control_ID="A.5.24", Entity="HQ",
         Owner_ID="OWN-01", Owner_Name="Owner 01",
         Finding_Title="Incident plan exercise covers only ransomware",
         Status="Open", Retest_Month="Jan 2028", Linked_Risk="",
         Description="The annual exercise has used the same ransomware scenario for two years. A data-loss or "
                     "supplier-breach scenario would test more of the plan.",
         Root_Cause="Exercise scenarios are not rotated.", Source="Internal audit", Auditor="Internal Audit (OWN-12)"),
    dict(Finding_ID="IA-2027-003", Audit_ID="2027-7", Result_Code="OBS", Control_ID="A.5.24", Entity="Entity C",
         Owner_ID="OWN-04", Owner_Name="Owner 04",
         Finding_Title="Incident roles held by one person at Entity C",
         Status="Open", Retest_Month="Jan 2028", Linked_Risk="",
         Description="Entity C names one person for both incident coordinator and deputy. No breach yet, but cover "
                     "during absence is not assured.",
         Root_Cause="Small local team.", Source="Internal audit", Auditor="Internal Audit (OWN-12)"),
    dict(Finding_ID="IA-2027-004", Audit_ID="2027-5", Result_Code="MAJNC", Control_ID="A.5.12", Entity="Entity A",
         Owner_ID="OWN-06", Owner_Name="Owner 06",
         Finding_Title="Classification scheme not applied to any Entity A shared workspaces",
         Status="Open", Retest_Month="Jan 2028", Linked_Risk="R-021",
         Description="None of the 14 sampled Entity A shared workspaces carried a classification. The same point was "
                     "raised as a minor NC in 2025 and 2026.",
         Root_Cause="Labelling tool never rolled out at Entity A; repeat finding.",
         Source="Internal audit", Auditor="Internal Audit (OWN-12)"),
    dict(Finding_ID="IA-2027-005", Audit_ID="2027-8", Result_Code="MINNC", Control_ID="A.5.31", Entity="HQ",
         Owner_ID="OWN-10", Owner_Name="Owner 10",
         Finding_Title="Legal and regulatory register last reviewed 18 months ago",
         Status="Closed", Retest_Month="Jan 2028", Linked_Risk="",
         Description="The register of legal, statutory and contractual requirements was last reviewed in mid-2025, "
                     "against an annual review requirement.",
         Root_Cause="Review reminder sat with a role that was vacant.", Source="Internal audit",
         Auditor="Internal Audit (OWN-12)", Closed_Date=date(2027, 3, 31), Verified_By="Internal Audit (OWN-12)",
         Verified_Date=date(2027, 4, 7)),
]
SEED_TRAILS = [
    ("TR-2027-001", "2027-7", "A.5.24", "A.5.26", "HQ",
     "Incident logs referred to a supplier-managed SOC; supplier response times were not tested.",
     "Supplier Management audit, April 2027", "Open"),
    ("TR-2027-002", "2027-5", "A.5.12", "A.5.13", "Entity A",
     "Labelling (A.5.13) depends on the classification fix; check together.", "Data Protection audit, January 2028",
     "Open"),
]


def header(ws, names_widths, row=1):
    for j, (name, width) in enumerate(names_widths, 1):
        c = ws.cell(row, j, name)
        c.fill, c.font, c.border = HEAD_FILL, HEAD_FONT, THIN
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[L(j)].width = width
    ws.freeze_panes = ws.cell(row + 1, 1)


def edate(d: date, months: int) -> date:
    """Excel EDATE: same day n months later, clipped to the month end."""
    y, m = divmod(d.month - 1 + months, 12)
    y, m = d.year + y, m + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def build() -> Path:
    wb = Workbook()
    ws = wb.active
    ws.title = "README"
    lines = [
        ("Findings and nonconformity tracker – template", True),
        ("FICTIONAL SAMPLE DATA in the seed rows. Replace them with your own findings.", False),
        ("", False),
        ("Internal Audit Findings – one row per finding (NC, OFI or observation). Column names match the dashboard's "
         "Fact Findings query, so Power BI can read this tab directly (set pFindingsSheet to \"Internal Audit Findings\").", False),
        ("Enter the Result_Code from the audit report (MAJNC, MINNC, OFI, OBS). Finding_Type, default Severity and the "
         "due dates fill in from the Code Map in the empty rows. Overwrite Severity when the auditor judges it higher.", False),
        ("Correction_Due (nonconformities only) = report date + 1 month. CAP_Due (corrective action plan) = report date + 30 days. "
         "Target_Date = report date + 3 months (major NC) or 6 months (minor NC, OFI). Observations have no target date.", False),
        ("Close a finding only after the auditor has verified the fix: fill Verified_By and Verified_Date, then set "
         "Status to Closed and Closed_Date. Retest_Month is when the control is next audited.", False),
        ("Audit Trails – topics to follow up that are not findings (result code TRAIL). They raise the control's "
         "priority in the planner but are not reported on the dashboard.", False),
        ("Audit Log – one row per planned control-audit (from the planner's Mail Merge Source tab). Fill Report_Issued "
         "and Overall_Result when the report is issued; the dashboard's coverage measures read this tab.", False),
        ("SoA – one row per Annex A control: applicability, how it is operated, home audit, next audit and open findings.", False),
        ("Code Map – how planner result codes map to dashboard finding types and severities.", False),
        ("After you add rows in Excel, save the file once so Power BI can read the calculated values.", False),
    ]
    for i, (text, bold) in enumerate(lines, 1):
        c = ws.cell(i, 1, text)
        c.font = Font(name="Calibri", bold=bold, size=14 if bold else 11)
        c.alignment = Alignment(wrap_text=True)
    ws.column_dimensions["A"].width = 120

    # Code Map
    cm = wb.create_sheet("Code Map")
    header(cm, [("Result_Code", 12), ("Meaning", 28), ("Finding_Type", 13), ("Default_Severity", 15),
                ("Months_To_Close", 15), ("Notes", 80)])
    for i, row in enumerate(CODE_MAP, 2):
        for j, v in enumerate(row, 1):
            cm.cell(i, j, v).alignment = WRAP
    for k, (code, meaning, note) in enumerate([TRAIL, MEETS], len(CODE_MAP) + 2):
        cm.cell(k, 1, code)
        cm.cell(k, 2, meaning)
        cm.cell(k, 3, "(not a finding)")
        cm.cell(k, 6, note).alignment = WRAP
    n_codes = len(CODE_MAP) + 1
    code_rng = f"'Code Map'!$A$2:$A${n_codes}"

    # Findings
    fs = wb.create_sheet("Internal Audit Findings", 1)
    header(fs, COLS)
    themes = {cid: t for cid, t in CONTROL_TO_THEME.items()}
    for i, rec in enumerate(SEED, 2):
        cm_row = next(c for c in CODE_MAP if c[0] == rec["Result_Code"])
        months = cm_row[4]
        t = themes.get(rec["Control_ID"], {})
        vals = dict(rec)
        vals.update(Finding_Type=cm_row[2], Severity=cm_row[3], Raised_Date=REPORT,
                    Correction_Due=edate(REPORT, 1) if rec["Result_Code"] in ("MAJNC", "MINNC") else None,
                    CAP_Due=None if rec["Result_Code"] in ("OBS", "OFI") else date.fromordinal(REPORT.toordinal() + 30),
                    Target_Date=edate(REPORT, months) if months else None,
                    Risk_Theme_ID=t.get("id", ""), Risk_Theme=t.get("name", ""), Data_Flag=DATA_FLAG)
        for j, (name, _) in enumerate(COLS, 1):
            cell = fs.cell(i, j, vals.get(name))
            cell.border = THIN
            cell.alignment = WRAP
            if isinstance(vals.get(name), date):
                cell.number_format = "dd/mm/yyyy"
    first_blank = len(SEED) + 2
    for r in range(first_blank, LAST_ROW + 1):
        rc, raised = f"${C['Result_Code']}{r}", f"${C['Raised_Date']}{r}"
        f = {
            "Finding_Type": f'=IF({rc}="","",IFERROR(INDEX(\'Code Map\'!$C$2:$C${n_codes},MATCH({rc},{code_rng},0)),""))',
            "Severity": f'=IF({rc}="","",IFERROR(INDEX(\'Code Map\'!$D$2:$D${n_codes},MATCH({rc},{code_rng},0)),""))',
            "Correction_Due": f'=IF(OR({raised}="",AND({rc}<>"MAJNC",{rc}<>"MINNC")),"",EDATE({raised},1))',
            "CAP_Due": f'=IF(OR({raised}="",{rc}="OBS",{rc}="OFI"),"",{raised}+30)',
            "Target_Date": (f'=IF({raised}="","",IFERROR(IF(INDEX(\'Code Map\'!$E$2:$E${n_codes},MATCH({rc},{code_rng},0))="","",'
                            f'EDATE({raised},INDEX(\'Code Map\'!$E$2:$E${n_codes},MATCH({rc},{code_rng},0)))),""))'),
            "Risk_Theme_ID": f'=IF(${C["Control_ID"]}{r}="","",IFERROR(INDEX(SoA!$I$2:$I$94,MATCH(${C["Control_ID"]}{r},SoA!$A$2:$A$94,0)),""))',
            "Risk_Theme": f'=IF(${C["Control_ID"]}{r}="","",IFERROR(INDEX(SoA!$J$2:$J$94,MATCH(${C["Control_ID"]}{r},SoA!$A$2:$A$94,0)),""))',
        }
        for j, (name, _) in enumerate(COLS, 1):
            cell = fs.cell(r, j, f.get(name))
            cell.border = THIN
            if name not in DERIVED:
                cell.fill = INPUT_FILL
            if name in {"Raised_Date", "Correction_Due", "CAP_Due", "Target_Date", "Closed_Date", "Verified_Date"}:
                cell.number_format = "dd/mm/yyyy"
    fs.auto_filter.ref = f"A1:{L(len(COLS))}{LAST_ROW}"

    # Lists and validation
    li = wb.create_sheet("Lists")
    lists = {
        "Result_Code": [c[0] for c in CODE_MAP],
        "Severity": ["Critical", "High", "Medium", "Low"],
        "Status": ["Open", "In Progress", "Closed"],
        "Entity": ["HQ", "Entity A", "Entity B", "Entity C", "Group"],
        "Trail_Status": ["Open", "Scheduled", "Closed"],
        "Applicable": ["Yes", "No"],
        "Implementation": ["Implemented", "Partially implemented", "Planned", "Not implemented"],
        "Operation": ["Central", "Local", "Physical"],
    }
    refs = {}
    for j, (name, values) in enumerate(lists.items(), 1):
        li.cell(1, j, name).font = Font(bold=True)
        for i, v in enumerate(values, 2):
            li.cell(i, j, v)
        refs[name] = f"Lists!${L(j)}$2:${L(j)}${len(values) + 1}"
        li.column_dimensions[L(j)].width = 22

    def validate(sheet, col_letter, list_name, last=LAST_ROW):
        dv = DataValidation(type="list", formula1=f"={refs[list_name]}", allow_blank=True)
        dv.add(f"{col_letter}2:{col_letter}{last}")
        sheet.add_data_validation(dv)

    for col in ("Result_Code", "Severity", "Status", "Entity"):
        validate(fs, C[col], col)

    # Audit trails
    at = wb.create_sheet("Audit Trails", 2)
    header(at, [("Trail_ID", 12), ("Audit_ID", 10), ("Control_ID", 11), ("Related_Control", 15), ("Entity", 11),
                ("Topic", 60), ("Follow_Up_In", 34), ("Status", 11), ("Data_Flag", 16)])
    for i, row in enumerate(SEED_TRAILS, 2):
        for j, v in enumerate(list(row) + [DATA_FLAG], 1):
            at.cell(i, j, v).alignment = WRAP
    validate(at, "E", "Entity", 200)
    validate(at, "H", "Trail_Status", 200)

    findings = cbw.synthetic_findings()
    rows = cbw.mirror(findings)

    # Audit log: planned control-audits; the January 2027 audits of the worked example are complete
    al = wb.create_sheet("Audit Log", 3)
    header(al, [("Audit_ID", 10), ("Year", 7), ("Planned_Month", 13), ("Control_ID", 10), ("Control_Name", 44),
                ("Home_Audit", 30), ("Priority", 9), ("Operation", 10), ("Report_Issued", 13), ("Overall_Result", 14),
                ("Data_Flag", 16)])
    worst = {}
    order = ["MEETS", "OBS", "OFI", "MINNC", "MAJNC"]
    for rec in SEED:
        cur = worst.get(rec["Audit_ID"], "MEETS")
        worst[rec["Audit_ID"]] = max(cur, rec["Result_Code"], key=order.index)
    mon = {m: i for i, m in enumerate(cbw.MONTH_NAME.values(), 1)}
    for i, m in enumerate(cbw.merge_rows(rows, findings), 2):
        done = m["Year"] == 2027 and m["Scheduled_Month"] == "January"
        vals = [m["Audit_ID"], m["Year"], date(m["Year"], mon[m["Scheduled_Month"]], 1), m["Control_ID"],
                m["Control_Name"], m["Home_Audit"], m["Priority"], m["Operation"],
                REPORT if done else None, worst.get(m["Audit_ID"], "MEETS") if done else None, DATA_FLAG]
        for j, v in enumerate(vals, 1):
            cell = al.cell(i, j, v)
            if j in (3, 9):
                cell.number_format = "dd/mm/yyyy" if j == 9 else "mmm yyyy"
            if j in (9, 10):
                cell.fill = INPUT_FILL
    al.auto_filter.ref = f"A1:K{al.max_row}"
    dv = DataValidation(type="list", formula1='"MEETS,OBS,OFI,MINNC,MAJNC"', allow_blank=True)
    dv.add(f"J2:J{al.max_row}")
    al.add_data_validation(dv)

    # SoA (Annex A only)
    so = wb.create_sheet("SoA", 3)
    header(so, [("Control_ID", 10), ("Control_Name", 44), ("Applicable", 11), ("Justification", 40),
                ("Implementation", 20), ("Operation", 11), ("Home_Audit", 30), ("Next_Audit", 12),
                ("Risk_Theme_ID", 13), ("Risk_Theme", 28), ("Open_Findings", 13), ("Last_Result", 12)])
    last_result = {}
    for _aid, y, _e, _s, _t, c, res in findings:
        if c not in last_result or y >= last_result[c][0]:
            last_result[c] = (y, res)
    r = 2
    for rec in rows:
        if not rec["id"].startswith("A."):
            continue
        nxt = next((f"{m} {y}" for m, y in zip(rec["sched"], cbw.YEARS) if m), "")
        op = "Physical" if rec["home"] == "Physical Security" else ("Local" if rec["id"] in cbw.LOCAL else "Central")
        t = themes.get(rec["id"], {})
        vals = [rec["id"], rec["name"], "Yes", "Required by risk assessment (sample)", "Implemented", op, rec["home"],
                nxt, t.get("id", ""), t.get("name", ""),
                f'=COUNTIFS(\'Internal Audit Findings\'!${C["Control_ID"]}$2:${C["Control_ID"]}${LAST_ROW},A{r},'
                f'\'Internal Audit Findings\'!${C["Status"]}$2:${C["Status"]}${LAST_ROW},"<>Closed")',
                last_result.get(rec["id"], ("", ""))[1]]
        for j, v in enumerate(vals, 1):
            cell = so.cell(r, j, v)
            cell.border = THIN
            if j in (3, 4, 5, 6):
                cell.fill = INPUT_FILL
        r += 1
    assert r - 2 == 93, r - 2
    validate(so, "C", "Applicable", 94)
    validate(so, "E", "Implementation", 94)
    validate(so, "F", "Operation", 94)

    wb.properties.title = "Findings and nonconformity tracker – template"
    wb.properties.creator = "GRC Power BI dashboard template"
    wb.calculation.fullCalcOnLoad = True
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    return OUT


if __name__ == "__main__":
    print("Wrote", build())
