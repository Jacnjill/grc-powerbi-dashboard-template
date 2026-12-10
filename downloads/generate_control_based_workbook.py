"""Build the Example Org control-based audit schedule workbook (Excel 365, live formulas).

This is the worked version of the Control List design: one home audit per control, one month
per audit (the same month in 2027, 2028 and 2029), and a three-year view per control.

Everything in the workbook is FICTIONAL example data for a made-up organisation, Example Org.
Run from the repository root:

    python3 scripts/generate_control_based_workbook.py            # workbook only
    python3 scripts/generate_control_based_workbook.py --page     # workbook + docs page

Outputs:
    sample-data/internal-audit-planner/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx
    docs/plan/worked-schedule.md   (with --page; every line of the page, including its links, comes from here)
"""
from __future__ import annotations

import random
import sys
from collections import Counter
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.formula import ArrayFormula

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_control_list_workbook import CONTROLS  # noqa: E402  (ISO 27001:2022 clauses + Annex A)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "sample-data" / "internal-audit-planner" / "Internal_Audit_Plan_Control_Based_SAMPLE.xlsx"
PAGE = ROOT / "docs" / "plan" / "worked-schedule.md"

MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"]
YEARS = [2027, 2028, 2029]
ENTITIES = ["HQ", "EA", "EB", "EC"]
SITES = {  # site -> entity (Example Org)
    "HQ": "HQ", "HQ Site 2": "HQ", "HQ Site 3": "HQ",
    "Entity A office": "EA",
    "Entity B Site 1": "EB", "Entity B Site 2": "EB",
    "Entity C office": "EC",
}
PER_SITE = {"Physical Security", "Local IT"}
PER_ENTITY = {"Asset and Endpoint Management", "Supplier Management", "HR Security", "Data Protection"}

HOME_AUDITS = {  # home audit -> controls tested in it (one home per control)
    'ISMS: Context (Clause 4)': ['4.1', '4.2', '4.3', '4.4', 'A.5.5', 'A.5.6'],
    'ISMS: Leadership (Clause 5)': ['5.1', '5.2', '5.3', 'A.5.4'],
    'ISMS: Planning (Clause 6)': ['6.1', '6.2', '6.3'],
    'ISMS: Support (Clause 7)': ['7.1', '7.2', '7.3', '7.4', '7.5'],
    'ISMS: Operation (Clause 8)': ['8.1', '8.2', '8.3'],
    'ISMS: Performance Evaluation (Clause 9)': ['9.1', '9.3', 'A.5.36'],
    'ISMS: Internal Audit (Clause 9.2)': ['9.2', 'A.5.35'],
    'ISMS: Improvement (Clause 10)': ['10.1', '10.2'],
    'Information Classification': ['A.5.14'],
    'Incident Management': ['A.5.28'],
    'Post-Incident Review': ['A.5.27'],
    'Disaster Recovery': ['A.5.29'],
    'Project Management': ['A.5.8'],
    'Software Engineering': ['A.8.4', 'A.8.24', 'A.8.27', 'A.8.28', 'A.8.31', 'A.8.32', 'A.8.33', 'A.8.34'],
    'IT Applications': ['A.5.30', 'A.8.2', 'A.8.6', 'A.8.16', 'A.8.18', 'A.8.23', 'A.8.26', 'A.8.29'],
    'IT Operations': ['A.8.7', 'A.8.14', 'A.8.17', 'A.8.19', 'A.8.21', 'A.8.22'],
    'Cyber and Cryptography': ['A.5.1', 'A.5.2', 'A.5.3'],
    'Customer Onboarding and Access': ['A.5.37', 'A.8.3', 'A.8.30'],
    'Customer-Facing Systems': ['A.8.5', 'A.8.15', 'A.8.25'],
    'Asset and Endpoint Management': ['A.5.9', 'A.5.10', 'A.5.11', 'A.5.16', 'A.8.1', 'A.8.8', 'A.8.12', 'A.8.13'],
    'Supplier Management': ['A.5.19', 'A.5.20', 'A.5.21', 'A.5.22', 'A.5.23'],
    'HR Security': ['A.6.1', 'A.6.2', 'A.6.4', 'A.6.5', 'A.6.6', 'A.6.7', 'A.6.8'],
    'Data Protection': ['A.5.12', 'A.5.13', 'A.5.24', 'A.5.25', 'A.5.31', 'A.5.32', 'A.5.33', 'A.5.34', 'A.6.3'],
    'Physical Security': ['A.5.7', 'A.7.1', 'A.7.2', 'A.7.3', 'A.7.4', 'A.7.5', 'A.7.6', 'A.7.7', 'A.7.8', 'A.7.9', 'A.7.10', 'A.7.11', 'A.7.12', 'A.7.13', 'A.7.14'],
    'Local IT': ['A.5.15', 'A.5.17', 'A.5.18', 'A.5.26', 'A.8.9', 'A.8.10', 'A.8.11', 'A.8.20'],
}
LOCAL = set(['A.5.9', 'A.5.10', 'A.5.11', 'A.5.12', 'A.5.13', 'A.5.15', 'A.5.16', 'A.5.17', 'A.5.18', 'A.5.19', 'A.5.20', 'A.5.21', 'A.5.22', 'A.5.24', 'A.5.26', 'A.5.31', 'A.5.32', 'A.5.33', 'A.5.34', 'A.6.1', 'A.6.2', 'A.6.3', 'A.6.4', 'A.6.5', 'A.6.6', 'A.6.7', 'A.6.8', 'A.7.1', 'A.7.2', 'A.7.3', 'A.7.4', 'A.7.5', 'A.7.6', 'A.7.7', 'A.7.8', 'A.7.9', 'A.7.10', 'A.7.11', 'A.7.12', 'A.7.13', 'A.7.14', 'A.8.1', 'A.8.9', 'A.8.10', 'A.8.11', 'A.8.12', 'A.8.20'])

# Suggested priority before manual overrides (drives the synthetic findings below)
SUGGESTED_HIGH = ['A.5.3', 'A.5.9', 'A.5.10', 'A.5.12', 'A.5.13', 'A.5.15', 'A.5.16', 'A.5.20', 'A.5.21', 'A.5.23', 'A.5.30', 'A.5.33', 'A.5.34', 'A.7.3', 'A.7.4', 'A.7.7', 'A.7.8', 'A.7.13', 'A.8.1', 'A.8.8', 'A.8.9', 'A.8.10', 'A.8.12', 'A.8.20', 'A.8.24', 'A.8.25']
SUGGESTED_LOW = ['A.5.1', 'A.5.4', 'A.5.5', 'A.5.6', 'A.5.7', 'A.5.11', 'A.5.14', 'A.5.28', 'A.5.35', 'A.5.36', 'A.6.6', 'A.6.7', 'A.6.8', 'A.7.10', 'A.7.12', 'A.7.14', 'A.8.2', 'A.8.4', 'A.8.5', 'A.8.7', 'A.8.13', 'A.8.15', 'A.8.17', 'A.8.18', 'A.8.27', 'A.8.31', 'A.8.32', 'A.8.33', 'A.8.34']
# everything else is Medium
OVERRIDES = {'6.1': 'High', '8.2': 'High', 'A.7.10': 'High'}
OVERRIDE_REASON = 'Certification body observation (example) - manual bump'
REF_ORDER = ['4.1', '4.2', '4.3', '4.4', '5.1', '5.2', '5.3', '6.1', '6.2', '6.3', '7.1', '7.2', '7.3', '7.4', '7.5', '8.1', '8.2', '8.3', '9.1', '9.2', '9.3', '10.1', '10.2', 'A.5.1', 'A.5.2', 'A.5.3', 'A.5.4', 'A.5.5', 'A.5.6', 'A.5.7', 'A.5.8', 'A.5.9', 'A.5.10', 'A.5.11', 'A.5.12', 'A.5.13', 'A.5.14', 'A.5.15', 'A.5.16', 'A.5.17', 'A.5.18', 'A.5.19', 'A.5.20', 'A.5.21', 'A.5.22', 'A.5.23', 'A.5.24', 'A.5.25', 'A.5.26', 'A.5.27', 'A.5.28', 'A.5.29', 'A.5.30', 'A.5.31', 'A.5.32', 'A.5.33', 'A.5.34', 'A.5.35', 'A.5.36', 'A.5.37', 'A.6.1', 'A.6.2', 'A.6.3', 'A.6.4', 'A.6.5', 'A.6.6', 'A.6.7', 'A.6.8', 'A.7.1', 'A.7.2', 'A.7.3', 'A.7.4', 'A.7.5', 'A.7.6', 'A.7.7', 'A.7.8', 'A.7.9', 'A.7.10', 'A.7.11', 'A.7.12', 'A.7.13', 'A.7.14', 'A.8.1', 'A.8.2', 'A.8.3', 'A.8.4', 'A.8.5', 'A.8.6', 'A.8.7', 'A.8.8', 'A.8.9', 'A.8.10', 'A.8.11', 'A.8.12', 'A.8.13', 'A.8.14', 'A.8.15', 'A.8.16', 'A.8.17', 'A.8.18', 'A.8.19', 'A.8.20', 'A.8.21', 'A.8.22', 'A.8.23', 'A.8.24', 'A.8.25', 'A.8.26', 'A.8.27', 'A.8.28', 'A.8.29', 'A.8.30', 'A.8.31', 'A.8.32', 'A.8.33', 'A.8.34']

AUDIT_SCHEDULE = [  # audit, month, reason, scope - one row per home audit, ordered by month
    ("ISMS: Context (Clause 4)", "Jan", "ISMS order: context (clause 4) opens the cycle.", "HQ only"),
    ("Data Protection", "Jan", "4 High controls, so Jan-Apr. Per entity incl. overseas entities (allowed in Jan).", "HQ + Entities A-C"),
    ("Incident Management", "Jan", "HQ only, 1 control; light add-on to balance Jan.", "HQ only"),
    ("ISMS: Leadership (Clause 5)", "Feb", "ISMS order: leadership straight after context.", "HQ only"),
    ("ISMS: Planning (Clause 6)", "Feb", "ISMS order: planning/risk early; 1 High.", "HQ only"),
    ("Asset and Endpoint Management", "Feb", "6 High controls (joint most), so Jan-Apr. Per entity incl. overseas entities.", "HQ + Entities A-C"),
    ("Physical Security", "Mar", "6 High controls and the largest audit (15 controls), so Jan-Apr with its own month. Site visits incl. overseas entities.", "HQ + Entities A-C"),
    ("Information Classification", "Mar", "HQ only, 1 control; light pairing with Physical Security.", "HQ only"),
    ("Local IT", "Apr", "4 High controls, so Jan-Apr. Site visits incl. overseas entities; kept apart from Physical Security to spread load.", "HQ + Entities A-C"),
    ("Supplier Management", "Apr", "3 High controls, so Jan-Apr. Per entity incl. overseas entities.", "HQ + Entities A-C"),
    ("ISMS: Support (Clause 7)", "May", "ISMS order: support after planning; no Highs, so after the High-heavy Jan-Apr block.", "HQ only"),
    ("ISMS: Operation (Clause 8)", "May", "ISMS order: operation after support; 1 High (Jan-Apr already full).", "HQ only"),
    ("Disaster Recovery", "May", "HQ only, 1 control; balances May.", "HQ only"),
    ("Post-Incident Review", "Jun", "HQ only, 1 control; balances Jun.", "HQ only"),
    ("Customer Onboarding and Access", "Jun", "HQ only, no Highs; balances Jun.", "HQ only"),
    ("HR Security", "Jun", "No Highs. Per entity incl. overseas entities, so must be Jan-Jun or Sep; Jun is the last pre-summer slot.", "HQ + Entities A-C"),
    ("Cyber and Cryptography", "Jul", "HQ only, so can run in Jul; 1 High (Jan-Apr already full).", "HQ only"),
    ("Customer-Facing Systems", "Jul", "HQ only, so can run in Jul; 1 High (Jan-Apr already full).", "HQ only"),
    ("IT Operations", "Jul", "HQ only, so can run in Jul; no Highs.", "HQ only"),
    ("ISMS: Performance Evaluation (Clause 9)", "Aug", "ISMS order: performance evaluation incl. management review (9.3) in Aug-Sep.", "HQ only"),
    ("ISMS: Internal Audit (Clause 9.2)", "Aug", "ISMS order: internal audit (9.2) in Aug-Sep, once most of the year's audits are done.", "HQ only"),
    ("Software Engineering", "Aug", "HQ only, so can run in Aug; 1 High (Jan-Apr already full).", "HQ only"),
    ("ISMS: Improvement (Clause 10)", "Sep", "ISMS order: improvement (clause 10) closes the cycle.", "HQ only"),
    ("Project Management", "Sep", "HQ only, 1 control; balances Sep.", "HQ only"),
    ("IT Applications", "Sep", "HQ only; 1 High (Jan-Apr already full); balances Sep.", "HQ only"),
]

AUDITS = [a for a, _, _, _ in AUDIT_SCHEDULE]
MONTH_OF = {a: m for a, m, _, _ in AUDIT_SCHEDULE}
SCOPE_OF = {a: s for a, _, _, s in AUDIT_SCHEDULE}
HOME = {c: a for a, cs in HOME_AUDITS.items() for c in cs}
NA = len(AUDITS) + 1          # Audit Schedule data rows 2..26
LAST = len(CONTROLS) + 2      # Control List data rows 3..118
PFMAX = 400                   # Previous Findings formula rows 2..400


def places_for(audit: str) -> list[tuple[str, str]]:
    """(entity, site) pairs where an audit takes place."""
    if audit in PER_SITE:
        return [(e, s) for s, e in SITES.items()]
    if audit in PER_ENTITY:
        return [(e, "") for e in ENTITIES]
    return [("HQ", "HQ")]


def suggested(c: str) -> str:
    return "High" if c in SUGGESTED_HIGH else "Low" if c in SUGGESTED_LOW else "Medium"


def synthetic_findings(seed: int = 2027):
    """Fictional previous-audit results (2024-2026) consistent with each control's suggested priority."""
    rnd = random.Random(seed)
    raw = []  # (year, audit, entity, site, control, result)
    for c, _, theme in CONTROLS:
        home, p = HOME[c], suggested(c)
        if p == "Low":
            n = rnd.choice([0, 1, 1, 2])
            results = ["MEETS"] * n
        elif p == "Medium":
            n = rnd.randint(1, 3)
            results = ["OFI"] + [rnd.choice(["MEETS", "MEETS", "OFI"]) for _ in range(n - 1)]
            if theme == "Clause" and rnd.random() < 0.5:
                results = ["MEETS"] * n          # clauses are Medium even without an OFI
        else:
            n = rnd.randint(2, 4)
            results = [rnd.choice(["MINNC", "MINNC", "TRAIL", "MAJNC"])] + \
                      [rnd.choice(["MEETS", "OFI", "MINNC", "TRAIL"]) for _ in range(n - 1)]
        for res in results:
            e, s = rnd.choice(places_for(home))
            raw.append((rnd.choice([2024, 2025, 2026]), home, e, s, c, res))
        # occasional sample in another audit (MEETS only), so the home-audit vote has something to weigh
        if len(results) >= 3 and rnd.random() < 0.5:
            other = rnd.choice([a for a in AUDITS if a != home and not a.startswith("ISMS")])
            e, s = rnd.choice(places_for(other))
            raw.append((rnd.choice([2024, 2025, 2026]), other, e, s, c, "MEETS"))
    raw.sort(key=lambda r: (r[0], AUDITS.index(r[1]), r[2], r[3], [x[0] for x in CONTROLS].index(r[4])))
    ids, rows = {}, []
    for y, a, e, s, c, res in raw:
        key = (y, a, e, s)
        if key not in ids:
            ids[key] = f"EX-{str(y)[2:]}-{sum(1 for k in ids if k[0] == y) + 1:03d}"
        rows.append((ids[key], y, e, s, a, c, res))
    return rows


def mirror(findings):
    """Python re-calculation of the workbook formulas (used for checks and the docs page)."""
    out, nm, nl = [], 0, 0
    for c, name, theme in CONTROLS:
        f = [r for r in findings if r[5] == c]
        nc = sum(r[6] in ("MINNC", "MAJNC", "TRAIL") for r in f)
        ofi = sum(r[6] == "OFI" for r in f)
        sug = "High" if nc else ("Medium" if ofi or theme == "Clause" else "Low")
        fin = OVERRIDES.get(c, sug)
        titles = list(dict.fromkeys(r[4] for r in f))
        cnt = Counter(r[4] for r in f)
        vote = sorted(titles, key=lambda t: -cnt[t])[0] if titles else ""
        rot = ""
        if fin == "Medium":
            nm += 1; rot = nm % 3
        elif fin == "Low":
            nl += 1; rot = nl % 3
        if fin == "High":
            ys = ["Y", "Y", "Y"]
        elif fin == "Medium":
            ys = {1: ["Y", "Y", ""], 2: ["", "Y", "Y"], 0: ["Y", "", "Y"]}[rot]
        else:
            ys = {1: ["Y", "", ""], 2: ["", "Y", ""], 0: ["", "", "Y"]}[rot]
        m = MONTH_OF[HOME[c]]
        out.append(dict(id=c, name=name, theme=theme, nc=nc, ofi=ofi, sug=sug, fin=fin, vote=vote,
                        home=HOME[c], rot=rot, years=ys, month=m,
                        sched=[m if y == "Y" else "" for y in ys]))
    return out


MONTH_NAME = {"Jan": "January", "Feb": "February", "Mar": "March", "Apr": "April", "May": "May",
              "Jun": "June", "Jul": "July", "Aug": "August", "Sep": "September"}
NONE_RECORDED = "None recorded"
EXAMPLE_ID = "2027-7"  # the row pre-filled in the example Word report
SCOPE_LABEL = {"HQ only": "HQ", "HQ + Entities A-C": "HQ and Entities A, B and C"}
MERGE_COLS = ["Audit_ID", "Year", "Scheduled_Month", "Home_Audit", "Entity_Site", "Previous_Audit_IDs",
              "Previous_Audit_Titles", "Control_ID", "Control_Name", "Theme", "Priority", "Operation"]


def merge_rows(rows, findings):
    """One row per control-audit (control due in a year), numbered YEAR-n in schedule order."""
    order = {c: i for i, c in enumerate(REF_ORDER)}
    hist = {}
    for aid, _y, _e, _s, title, c, _res in findings:
        h = hist.setdefault(c, ([], []))
        if aid not in h[0]:
            h[0].append(aid)
        if title not in h[1]:
            h[1].append(title)
    out = []
    for yi, year in enumerate(YEARS):
        due = [r for r in rows if r["years"][yi] == "Y"]
        due.sort(key=lambda r: (MON.index(r["month"]), AUDITS.index(r["home"]), order[r["id"]]))
        for n, r in enumerate(due, 1):
            ids, titles = hist.get(r["id"], ([], []))
            out.append({
                "Audit_ID": f"{year}-{n}", "Year": year, "Scheduled_Month": MONTH_NAME[r["month"]],
                "Home_Audit": r["home"], "Entity_Site": SCOPE_LABEL[SCOPE_OF[r["home"]]],
                "Previous_Audit_IDs": ", ".join(ids) or NONE_RECORDED,
                "Previous_Audit_Titles": ", ".join(titles) or NONE_RECORDED,
                "Control_ID": r["id"], "Control_Name": r["name"], "Theme": r["theme"],
                "Priority": r["fin"],
                "Operation": "Physical" if r["home"] == "Physical Security" else ("Local" if r["id"] in LOCAL else "Central"),
            })
    return out


# ---------------------------------------------------------------- styling (plain)
HFILL = PatternFill("solid", fgColor="D9D9D9")
INP = PatternFill("solid", fgColor="FFF2CC")
BAD = PatternFill("solid", fgColor="F4CCCC")
BOLD = Font(bold=True)
THIN = Border(bottom=Side(style="thin", color="808080"))


def header(ws, row, heads, widths=None, col=1):
    for i, h in enumerate(heads):
        c = ws.cell(row, col + i, h)
        c.font, c.fill, c.border = BOLD, HFILL, THIN
        c.alignment = Alignment(wrap_text=True, vertical="center")
        if widths:
            ws.column_dimensions[L(col + i)].width = widths[i]


def dv(ws, formula, ref):
    v = DataValidation(type="list", formula1=formula, allow_blank=True, showErrorMessage=True)
    ws.add_data_validation(v)
    v.add(ref)


def flag_bad(ws, ref, first):
    """Light red only where something needs attention."""
    ws.conditional_formatting.add(ref, FormulaRule(
        formula=[f'OR({first}="FAIL",{first}="GAP",{first}="MISMATCH",{first}="NOT SCHEDULED",'
                 f'{first}="NEVER AUDITED",{first}="HIGH MISSING A YEAR",{first}="N",LEFT({first},6)="BREACH")'],
        fill=BAD))


CL = "'Control List'"
AS = "'Audit Schedule'"
CC = "'Control Coverage Plan'"
PF = "'Previous Findings'"


def build(findings, rows) -> Path:
    wb = Workbook()

    # ------------------------------------------------ README
    rd = wb.active
    rd.title = "README"
    rd.column_dimensions["A"].width = 120
    text = [
        "Example Org - Internal Audit Plan 2027-2029 (control-based schedule)",
        "Fictional example data. Example Org, its sites, the audit IDs (EX-...) and all previous findings are made up.",
        "Requires Excel for Microsoft 365 or Excel 2021+ (XLOOKUP, FILTER, UNIQUE, SORTBY, LET, TEXTJOIN).",
        "",
        "TABS",
        "Audit Schedule - one row per home audit: month (same month in 2027, 2028 and 2029), reason, scope, control counts and a rule check.",
        "Control Coverage Plan - one row per clause and Annex A control (116): priority, frequency, home audit and the month it is audited in each year. Summary block in columns L-Q.",
        "Control List - working: finding counts, suggested and final priority, home audit, rotation, year flags and audit month.",
        "Previous Findings - working: one row per past audit result. Replace with your own data.",
        "Checks - every line should read OK.",
        "Mail Merge Source - one row per control-audit with an Audit_ID, ready for the Word mail-merge report template. Values, not formulas, so Word can read them.",
        "Lists - drop-down values.",
        "",
        "RULES",
        "Priority: any minor NC, major NC or open trail = High; otherwise any OFI, or a clause = Medium; otherwise Low. Manual overrides need a reason.",
        "Frequency: High every year; Medium two years in three; Low once in three years (rotation spreads Medium and Low evenly).",
        "Months: January to September only. Audits that include the overseas entities (A, B, C) never run in July or August. One month per audit, the same in each year.",
        "",
        "Input cells are shaded pale yellow. All other cells are formulas.",
    ]
    for i, t in enumerate(text, 1):
        c = rd.cell(i, 1, t)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if i == 1 or t.isupper():
            c.font = Font(bold=True, size=12 if i == 1 else 11)

    # ------------------------------------------------ Audit Schedule
    asch = wb.create_sheet("Audit Schedule")
    header(asch, 1, ["Audit", "Month", "Reason", "Scope", "Controls", "High controls",
                     "2027 controls due", "2028 controls due", "2029 controls due", "Rule check"],
           [40, 8, 70, 15, 9, 9, 10, 10, 10, 26])
    for i, (a, m, reason, scope) in enumerate(AUDIT_SCHEDULE, 2):
        asch.cell(i, 1, a); asch.cell(i, 2, m).fill = INP
        asch.cell(i, 3, reason).alignment = Alignment(wrap_text=True, vertical="top")
        asch.cell(i, 4, scope)
        asch.cell(i, 5, f"=COUNTIF({CL}!$O$3:$O${LAST},$A{i})")
        asch.cell(i, 6, f'=COUNTIFS({CL}!$O$3:$O${LAST},$A{i},{CL}!$J$3:$J${LAST},"High")')
        for j, col in enumerate("QRS"):
            asch.cell(i, 7 + j, f'=COUNTIFS({CL}!$O$3:$O${LAST},$A{i},{CL}!${col}$3:${col}${LAST},"Y")')
        asch.cell(i, 10, f'=IF($B{i}="","NO MONTH",IF(AND($D{i}<>"HQ only",OR($B{i}="Jul",$B{i}="Aug")),'
                         f'"BREACH: overseas in Jul/Aug",IF(ISNA(MATCH($B{i},Lists!$H$2:$H$10,0)),"BREACH: outside Jan-Sep","OK")))')
    r = NA + 2
    asch.cell(r, 1, "Total controls (expect 116)").font = BOLD
    asch.cell(r, 5, f"=SUM(E2:E{NA})")
    asch.cell(r, 6, f"=SUM(F2:F{NA})")
    for j, col in enumerate("GHI"):
        asch.cell(r, 7 + j, f"=SUM({col}2:{col}{NA})")
    dv(asch, "=Lists!$H$2:$H$10", f"B2:B{NA}")
    flag_bad(asch, f"J2:J{NA}", "J2")
    asch.freeze_panes = "B2"

    # ------------------------------------------------ Control Coverage Plan
    cc = wb.create_sheet("Control Coverage Plan")
    header(cc, 1, ["Control", "Name", "Priority", "Frequency", "Tested in (home audit)",
                   "2027", "2028", "2029", "Times", "Check"], [9, 48, 9, 15, 36, 7, 7, 7, 7, 20])
    for i in range(2, len(CONTROLS) + 2):
        k = i + 1
        cc.cell(i, 1, f"={CL}!B{k}")
        cc.cell(i, 2, f"={CL}!C{k}")
        cc.cell(i, 3, f"={CL}!J{k}")
        cc.cell(i, 4, f'=IF(C{i}="High","Every year",IF(C{i}="Medium","2 in 3 years",IF(C{i}="Low","Once in 3 years","")))')
        cc.cell(i, 5, f"={CL}!O{k}")
        for j, col in enumerate("QRS"):
            cc.cell(i, 6 + j, f'=IF({CL}!{col}{k}="Y",IF({CL}!$U{k}="","NOT SCHEDULED",{CL}!$U{k}),"")')
        cc.cell(i, 9, f'=COUNTIF(F{i}:H{i},"?*")')
        cc.cell(i, 10, f'=IF(COUNTIF(F{i}:H{i},"NOT SCHEDULED")>0,"NOT SCHEDULED",IF(I{i}=0,"NEVER AUDITED",'
                       f'IF(AND(C{i}="High",I{i}<3),"HIGH MISSING A YEAR","OK")))')
    NCC = len(CONTROLS) + 1
    flag_bad(cc, f"F2:H{NCC}", "F2")
    flag_bad(cc, f"J2:J{NCC}", "J2")
    cc.freeze_panes = "C2"
    # summary block in L:Q, one blank column (K) to separate it from the control rows
    cc.column_dimensions["K"].width = 3
    for col, w in zip("LMNOPQ", [36, 12, 9, 10, 10, 14]):
        cc.column_dimensions[col].width = w

    def rng(col):
        return f"{CL}!${col}$3:${col}${LAST}"
    anyY = f'(({rng("Q")}="Y")+({rng("R")}="Y")+({rng("S")}="Y"))'
    cc["L1"] = "Summary"; cc["L1"].font = Font(bold=True, size=12)
    header(cc, 3, ["Year", "Controls audited", "High", "Medium", "Low", "High not audited (expect 0)"], col=12)
    for n, (y, col) in enumerate(zip(YEARS, "QRS")):
        rr = 4 + n
        cc.cell(rr, 12, y).alignment = Alignment(horizontal="left")
        cc.cell(rr, 13, f'=COUNTIF({rng(col)},"Y")')
        for j, p in enumerate(["High", "Medium", "Low"]):
            cc.cell(rr, 14 + j, f'=COUNTIFS({rng("J")},"{p}",{rng(col)},"Y")')
        cc.cell(rr, 17, f'=COUNTIFS({rng("J")},"High",{rng(col)},"<>Y")')
    cc.cell(7, 12, "Total control-audits").font = BOLD
    for j, col in enumerate("MNOPQ"):
        cc.cell(7, 13 + j, f"=SUM({col}4:{col}6)")
    cc.cell(9, 12, "Coverage after 3 years").font = BOLD
    cc.cell(9, 13, f"=SUMPRODUCT(--({anyY}>0))")
    cc.cell(9, 14, f"=COUNTA({rng('B')})")
    cc.cell(9, 15, '=M9&" of "&N9')
    cc.cell(9, 16, '=IF(M9=N9,"OK","GAP")')
    cc.cell(11, 12, "Workload: controls per month").font = BOLD
    header(cc, 12, ["Month", "2027", "2028", "2029", "Audits", "Total 3 years"], col=12)
    for n, m in enumerate(MON):
        rr = 13 + n
        cc.cell(rr, 12, m)
        for j, col in enumerate("QRS"):
            cc.cell(rr, 13 + j, f'=COUNTIFS({rng("U")},$L{rr},{rng(col)},"Y")')
        cc.cell(rr, 16, f"=COUNTIF({AS}!$B$2:$B${NA},$L{rr})")
        cc.cell(rr, 17, f"=SUM(M{rr}:O{rr})")
    cc.cell(22, 12, "Total").font = BOLD
    for j, col in enumerate("MNOPQ"):
        cc.cell(22, 13 + j, f"=SUM({col}13:{col}21)")
    cc.cell(24, 12, "Due but no month (NOT SCHEDULED)").font = BOLD
    cc.cell(24, 13, f'=COUNTIF($F$2:$H${NCC},"NOT SCHEDULED")')
    cc.cell(24, 14).value = ArrayFormula(
        "N24", f'=IFERROR(_xlfn.TEXTJOIN(", ",TRUE,_xlfn._xlws.FILTER($A$2:$A${NCC},$J$2:$J${NCC}="NOT SCHEDULED")),"None")')
    header(cc, 26, ["Verification", "Value", "Status"], col=12)
    ver = [
        ("Due controls with a blank month", f'=SUMPRODUCT(({anyY}>0)*({rng("U")}=""))'),
        ("Controls never audited in 2027-2029", f"=SUMPRODUCT(--({anyY}=0))"),
        ("Overseas-entity audits in Jul/Aug", f'=COUNTIF({AS}!$J$2:$J${NA},"BREACH*")'),
        ("High controls not set in every year", f'=SUMPRODUCT(({rng("J")}="High")*({anyY}<3))'),
        ("Home audits with no row in Audit Schedule",
         f'=SUMPRODUCT(({rng("O")}<>"")*ISNA(MATCH({rng("O")},{AS}!$A$2:$A${NA},0)))'),
        ("Months with fewer than 2 or more than 3 audits", "=SUMPRODUCT((P13:P21<2)+(P13:P21>3))"),
    ]
    for n, (lab, f) in enumerate(ver):
        rr = 27 + n
        cc.cell(rr, 12, lab); cc.cell(rr, 13, f); cc.cell(rr, 14, f'=IF(M{rr}=0,"OK","FAIL")')
    flag_bad(cc, "N27:N32", "N27")
    flag_bad(cc, "P9", "P9")

    # ------------------------------------------------ Control List (working)
    cl = wb.create_sheet("Control List")
    cl["A1"] = ("Control List (working) - one row per clause and Annex A control. Pale yellow = input. "
                "Priority: NC/trail > 0 = High; else OFI > 0 or clause = Medium; else Low.")
    cl["A1"].font = BOLD
    heads = ["#", "Control ID", "Control / clause name", "Theme", "Operation", "NC/Trail count", "OFI count",
             "Suggested priority", "Priority override (input)", "Priority (final)", "Priority reason",
             "Previous audits", "Audit IDs", "Suggested home audit", "Home audit (final, input)", "Rotation",
             "2027", "2028", "2029", "Manual bump reason (input)", "Audit month"]
    header(cl, 2, heads, [4, 9, 44, 13, 9, 8, 7, 10, 10, 10, 30, 36, 28, 30, 30, 8, 6, 6, 6, 34, 9])
    for n, (c, name, theme) in enumerate(CONTROLS, 1):
        k = n + 2
        cl.cell(k, 1, n); cl.cell(k, 2, c); cl.cell(k, 3, name); cl.cell(k, 4, theme)
        cl.cell(k, 5, "Local" if c in LOCAL else "Central").fill = INP
        cl.cell(k, 6, f'=COUNTIFS(ids,B{k},results,"MINNC")+COUNTIFS(ids,B{k},results,"MAJNC")+COUNTIFS(ids,B{k},results,"TRAIL")')
        cl.cell(k, 7, f'=COUNTIFS(ids,B{k},results,"OFI")')
        cl.cell(k, 8, f'=IF(F{k}>0,"High",IF(OR(G{k}>0,D{k}="Clause"),"Medium","Low"))')
        cl.cell(k, 9, OVERRIDES.get(c)).fill = INP
        cl.cell(k, 10, f'=IF(I{k}<>"",I{k},H{k})')
        cl.cell(k, 11, f'=IF(I{k}<>"",IF(T{k}<>"",T{k},"Manual override - add a reason"),IF(F{k}>0,"NC or trail in previous findings",'
                       f'IF(G{k}>0,"OFI in previous findings",IF(D{k}="Clause","Clause - minimum Medium","No NC, trail or OFI"))))')
        cl.cell(k, 12).value = ArrayFormula(f"L{k}", f'=IFERROR(_xlfn.TEXTJOIN(", ",TRUE,_xlfn.UNIQUE(_xlfn._xlws.FILTER(titles,(ids=B{k})*(titles<>""),""))),"")')
        cl.cell(k, 13).value = ArrayFormula(f"M{k}", f'=IFERROR(_xlfn.TEXTJOIN(", ",TRUE,_xlfn.UNIQUE(_xlfn._xlws.FILTER(auditids,(ids=B{k})*(auditids<>""),""))),"")')
        cl.cell(k, 14).value = ArrayFormula(f"N{k}", f'=_xlfn.LET(_xlpm.u,_xlfn.UNIQUE(_xlfn._xlws.FILTER(titles,(ids=B{k})*(titles<>""),"")),'
                                                     f'IFERROR(INDEX(_xlfn.SORTBY(_xlpm.u,COUNTIFS(ids,B{k},titles,_xlpm.u),-1),1),""))')
        cl.cell(k, 15, HOME[c]).fill = INP
        cl.cell(k, 16, f'=IF(J{k}="Medium",MOD(COUNTIF(J$3:J{k},"Medium"),3),IF(J{k}="Low",MOD(COUNTIF(J$3:J{k},"Low"),3),""))')
        cl.cell(k, 17, f'=IF(J{k}="High","Y",IF(J{k}="Medium",IF(OR(P{k}=1,P{k}=0),"Y",""),IF(P{k}=1,"Y","")))')
        cl.cell(k, 18, f'=IF(J{k}="High","Y",IF(J{k}="Medium",IF(OR(P{k}=1,P{k}=2),"Y",""),IF(P{k}=2,"Y","")))')
        cl.cell(k, 19, f'=IF(J{k}="High","Y",IF(J{k}="Medium",IF(OR(P{k}=2,P{k}=0),"Y",""),IF(P{k}=0,"Y","")))')
        cl.cell(k, 20, OVERRIDE_REASON if c in OVERRIDES else None).fill = INP
        cl.cell(k, 21, f'=_xlfn.XLOOKUP(O{k},{AS}!$A$2:$A${NA},{AS}!$B$2:$B${NA},"")&""')
    dv(cl, "=Lists!$D$2:$D$4", f"I3:I{LAST}")
    dv(cl, f"=Lists!$A$2:$A${NA}", f"O3:O{LAST}")
    dv(cl, "=Lists!$I$2:$I$3", f"E3:E{LAST}")
    cl.freeze_panes = "D3"

    # ------------------------------------------------ Previous Findings (working)
    pf = wb.create_sheet("Previous Findings")
    header(pf, 1, ["Audit ID", "Year", "Entity", "Site", "Audit Title", "Control ID", "Result", "In Control List?"],
           [11, 7, 8, 18, 40, 10, 9, 11])
    for i, row in enumerate(findings, 2):
        for j, v in enumerate(row, 1):
            pf.cell(i, j, v if v != "" else None)
    for i in range(2, PFMAX + 1):
        pf.cell(i, 8, f'=IF(F{i}="","",IF(COUNTIF(ControlIDs,F{i})>0,"Y","N"))')
    dv(pf, "=Lists!$E$2:$E$6", f"G2:G{PFMAX}")
    dv(pf, f"=Lists!$A$2:$A${NA}", f"E2:E{PFMAX}")
    dv(pf, "=Lists!$F$2:$F$5", f"C2:C{PFMAX}")
    flag_bad(pf, f"H2:H{PFMAX}", "H2")
    pf.freeze_panes = "A2"

    # ------------------------------------------------ Checks
    ck = wb.create_sheet("Checks")
    header(ck, 1, ["#", "Check", "Value", "Compare with", "Status"], [4, 70, 14, 14, 12])
    checks = [
        ("NC/Trail: Control List total vs MINNC + MAJNC + TRAIL in Previous Findings", f"=SUM({CL}!F3:F{LAST})",
         '=COUNTIF(results,"MINNC")+COUNTIF(results,"MAJNC")+COUNTIF(results,"TRAIL")', "eq"),
        ("OFI: Control List total vs OFI in Previous Findings", f"=SUM({CL}!G3:G{LAST})", '=COUNTIF(results,"OFI")', "eq"),
        ("Previous Findings rows whose control is not in the Control List", f'=COUNTIF({PF}!H2:H{PFMAX},"N")', None, "zero"),
        ("Control List lines (23 clauses + 93 Annex A)", "=COUNTA(ControlIDs)", 116, "eq"),
        ("Home audits not in the Audit Schedule", f"={CC}!M31", None, "zero"),
        ("Due controls with a blank month", f"={CC}!M27", None, "zero"),
        ("Controls never audited in 2027-2029", f"={CC}!M28", None, "zero"),
        ("Overseas-entity audits in Jul/Aug", f"={CC}!M29", None, "zero"),
        ("High controls not set in every year", f"={CC}!M30", None, "zero"),
        ("Months with fewer than 2 or more than 3 audits", f"={CC}!M32", None, "zero"),
        ("Control Coverage Plan rows not OK", f'=COUNTA({CC}!J2:J{NCC})-COUNTIF({CC}!J2:J{NCC},"OK")', None, "zero"),
        ("Coverage after 3 years (controls audited at least once)", f"={CC}!M9", f"={CC}!N9", "eq"),
        ("Info: priority mix (High / Medium / Low)",
         f'=COUNTIF({CL}!J3:J{LAST},"High")&" / "&COUNTIF({CL}!J3:J{LAST},"Medium")&" / "&COUNTIF({CL}!J3:J{LAST},"Low")', None, "info"),
        ("Info: control-audits 2027 / 2028 / 2029", '=COUNTIF(Y2027,"Y")&" / "&COUNTIF(Y2028,"Y")&" / "&COUNTIF(Y2029,"Y")', None, "info"),
    ]
    for n, (lab, val, cmp_, kind) in enumerate(checks, 1):
        k = n + 1
        ck.cell(k, 1, n); ck.cell(k, 2, lab); ck.cell(k, 3, val)
        if cmp_ is not None:
            ck.cell(k, 4, cmp_)
        ck.cell(k, 5, {"eq": f'=IF(C{k}=D{k},"OK","MISMATCH")', "zero": f'=IF(C{k}=0,"OK","FAIL")', "info": '="INFO"'}[kind])
    flag_bad(ck, "E2:E30", "E2")

    # ------------------------------------------------ Mail Merge Source (values, so Word can read them)
    ms = wb.create_sheet("Mail Merge Source")
    header(ms, 1, MERGE_COLS, [10, 6, 12, 34, 26, 30, 40, 10, 48, 14, 9, 9])
    for i, rec in enumerate(merge_rows(rows, findings), 2):
        for j, col in enumerate(MERGE_COLS, 1):
            ms.cell(i, j, rec[col])
    ms.freeze_panes = "A2"
    ms.auto_filter.ref = f"A1:{L(len(MERGE_COLS))}{ms.max_row}"

    # ------------------------------------------------ Lists
    ls = wb.create_sheet("Lists")
    cols = {"A": ("Audit", AUDITS), "B": ("Scope", [SCOPE_OF[a] for a in AUDITS]),
            "D": ("Priority", ["High", "Medium", "Low"]), "E": ("Result code", ["MEETS", "OFI", "MINNC", "TRAIL", "MAJNC"]),
            "F": ("Entity", ENTITIES), "G": ("Site", list(SITES)), "H": ("Month (Jan-Sep)", MON),
            "I": ("Operation", ["Central", "Local"])}
    for col, (h, vals) in cols.items():
        ls[f"{col}1"] = h
        ls[f"{col}1"].font, ls[f"{col}1"].fill = BOLD, HFILL
        for i, v in enumerate(vals, 2):
            ls[f"{col}{i}"] = v
        ls.column_dimensions[col].width = 40 if col == "A" else 16

    names = {"ids": f"{PF}!$F$2:$F${PFMAX}", "titles": f"{PF}!$E$2:$E${PFMAX}",
             "results": f"{PF}!$G$2:$G${PFMAX}", "auditids": f"{PF}!$A$2:$A${PFMAX}",
             "ControlIDs": f"{CL}!$B$3:$B${LAST}", "HomeAudit": f"{CL}!$O$3:$O${LAST}",
             "Y2027": f"{CL}!$Q$3:$Q${LAST}", "Y2028": f"{CL}!$R$3:$R${LAST}", "Y2029": f"{CL}!$S$3:$S${LAST}",
             "AuditMonth": f"{CL}!$U$3:$U${LAST}"}
    for n, ref in names.items():
        wb.defined_names[n] = DefinedName(n, attr_text=ref)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    return OUT


def write_page(rows, findings) -> Path:
    """Render the worked schedule as Markdown. Every line, including links, is generated here."""
    by_aud = {a: [r for r in rows if r["home"] == a] for a in AUDITS}
    yr = [sum(r["years"][i] == "Y" for r in rows) for i in range(3)]
    merge = merge_rows(rows, findings)
    lines = [
        "---", "comments: true",
        "purpose: Show the finished three-year, control-based audit schedule for the fictional Example Org, in the browser.",
        "roles: [auditor, grc, ciso]",
        "inputs: Previous audit results, the Control List priorities and one month per home audit.",
        "outputs: An Audit Schedule, a Control Coverage Plan for all 116 controls, coverage checks and a mail-merge source.",
        "tools: A web browser, or Excel for Microsoft 365 / Excel 2021+ for the workbook.",
        "downloads: [Internal_Audit_Plan_Control_Based_SAMPLE.xlsx]",
        "next: {title: Schedule the year (Excel formulas), url: schedule-formulas.md}",
        "---", "",
        "<!-- Generated by scripts/generate_control_based_workbook.py --page. Edit the generator, not this file. -->", "",
        "# Worked schedule (control-based, 2027–2029)", "",
        "This is the **default sample** for the Internal Audit Planner. The same data, with live formulas, is in the "
        "[control-based workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx). "
        "Each formula is explained in the [formula reference](formula-reference.md); the month-by-month and "
        "one-row-per-control views are built with the [schedule formulas](schedule-formulas.md); and each "
        "control-audit becomes a report through the [audit report template](../run/audit-report-template.md). "
        "The page is one step of the [end-to-end worked example](../start-here/worked-example.md).", "",
        "Each control has one home audit. Each audit has one month, used in 2027, 2028 and 2029. "
        "A control is audited in a year when its priority and rotation make it due that year.", "",
        "## Audit Schedule", "",
        "One row per audit, in month order. Audits that include the overseas entities (A, B and C) run between "
        "January and June or in September.", "",
        "| Audit | Month | Scope | Controls | High | 2027 | 2028 | 2029 | Reason |",
        "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for a, m, reason, scope in AUDIT_SCHEDULE:
        rs = by_aud[a]
        due = [sum(r["years"][i] == "Y" for r in rs) for i in range(3)]
        lines.append(f"| {a} | {m} | {scope.replace('A-C', 'A–C')} | {len(rs)} | {sum(r['fin'] == 'High' for r in rs)} | "
                     f"{due[0]} | {due[1]} | {due[2]} | {reason.replace('Jan-', 'Jan–').replace('Aug-', 'Aug–')} |")
    covered = sum(1 for r in rows if "Y" in r["years"])
    lines += ["", "## Coverage summary", "",
              "| Year | Controls audited | High | Medium | Low |", "| --- | ---: | ---: | ---: | ---: |"]
    for i, y in enumerate(YEARS):
        c = Counter(r["fin"] for r in rows if r["years"][i] == "Y")
        lines.append(f"| {y} | {yr[i]} | {c['High']} | {c['Medium']} | {c['Low']} |")
    lines.append(f"| Total | {sum(yr)} | | | |")
    lines += ["", f"Coverage after three years: **{covered} of {len(rows)}** controls.", "",
              "Controls audited per month:", "",
              "| Month | 2027 | 2028 | 2029 | Audits |", "| --- | ---: | ---: | ---: | ---: |"]
    for m in MON:
        v = [sum(1 for r in rows if r["sched"][i] == m) for i in range(3)]
        lines.append(f"| {m} | {v[0]} | {v[1]} | {v[2]} | {sum(1 for a in AUDITS if MONTH_OF[a] == m)} |")
    intl_summer = sum(1 for a in AUDITS if SCOPE_OF[a] != "HQ only" and MONTH_OF[a] in ("Jul", "Aug"))
    lines += ["", "Checks (all should be zero):", "",
              "| Check | Result |", "| --- | ---: |",
              f"| Due controls with no month | {sum(1 for r in rows for s, y in zip(r['sched'], r['years']) if y == 'Y' and not s)} |",
              f"| Controls never audited in 2027–2029 | {len(rows) - covered} |",
              f"| Overseas-entity audits in July or August | {intl_summer} |",
              f"| High controls not due every year | {sum(1 for r in rows if r['fin'] == 'High' and r['years'] != ['Y', 'Y', 'Y'])} |",
              "", "## Control Coverage Plan", "",
              "One row per clause and Annex A control, in standard order. The year columns show the month in which the "
              "control is audited; a blank cell means it is not due that year.", "",
              '??? note "Full table: 116 controls"', "",
              "    | Control | Name | Priority | Frequency | Tested in | 2027 | 2028 | 2029 | Times |",
              "    | --- | --- | --- | --- | --- | --- | --- | --- | ---: |"]
    freq = {"High": "Every year", "Medium": "2 in 3 years", "Low": "Once in 3 years"}
    for r in rows:
        s = r["sched"]
        lines.append(f"    | {r['id']} | {r['name']} | {r['fin']} | {freq[r['fin']]} | {r['home']} | "
                     f"{s[0]} | {s[1]} | {s[2]} | {sum(1 for x in s if x)} |")
    ex = next(x for x in merge if x["Audit_ID"] == EXAMPLE_ID)
    pri = Counter(r["fin"] for r in rows)
    lines += ["", "## Mail Merge Source", "",
              f"The workbook's **Mail Merge Source** tab has one row per control-audit ({len(merge)} rows, numbered "
              "`YEAR-n` in schedule order). It is the data source for the Word report template. The first rows:", "",
              "| " + " | ".join(MERGE_COLS[:8]) + " |", "| " + " | ".join(["---"] * 8) + " |"]
    for x in merge[:6]:
        lines.append("| " + " | ".join(str(x[c]) for c in MERGE_COLS[:8]) + " |")
    lines += ["", f"The [example report](../downloads/Control_Based_Audit_Template_EXAMPLE_{EXAMPLE_ID}.docx) is row "
              f"`{EXAMPLE_ID}`: {ex['Control_ID']} {ex['Control_Name']}, {ex['Home_Audit']}, {ex['Scheduled_Month']} {ex['Year']}.",
              "", "## The working behind it", "",
              f"- **Previous Findings** holds {len(findings)} fictional results from 2024–2026 (audit IDs EX-24-001 onwards). "
              "Each row is one control tested in one audit, with a result: MEETS, OFI, MINNC, TRAIL or MAJNC "
              "(see [finding codes](../track/finding-codes.md)).",
              f"- **Control List** counts each control's NCs, trails and OFIs and sets the priority: any NC or trail is High; "
              f"otherwise any OFI, or a clause, is Medium; otherwise Low. Three controls have a manual override. "
              f"Result: {pri['High']} High, {pri['Medium']} Medium, {pri['Low']} Low.",
              "- A rotation number (a running count of Medium or Low rows, modulo 3) spreads Medium controls over two of the "
              "three years and Low controls over one, so each year carries a similar load.",
              "- Each control has one **home audit**. The workbook suggests one (the audit that tested it most often) and the "
              "final choice is an input. Clauses go to the ISMS audits; local controls go to audits with no site in the name.",
              "- The **Audit Schedule** gives each audit one month. The **Audit month** on the Control List is an XLOOKUP of "
              "the home audit, and the Control Coverage Plan shows that month in each year the control is due.",
              "- Clause 9.2 sits in **August** in this sample, after most of the year's audits. The [method](method.md#when-to-audit-clause-92) "
              "explains when to hold it in January instead.",
              "- The **Checks** tab in the workbook repeats the checks above with live formulas.", ""]
    PAGE.write_text("\n".join(lines), encoding="utf-8")
    return PAGE


def main() -> None:
    assert [c for c, _, _ in CONTROLS] == REF_ORDER, "control order differs from the reference"
    assert set(HOME) == set(REF_ORDER) and len(HOME) == 116
    findings = synthetic_findings()
    rows = mirror(findings)
    for r in rows:
        assert r["sug"] == suggested(r["id"]), r["id"]
    print("Wrote", build(findings, rows))
    if "--page" in sys.argv:
        print("Wrote", write_page(rows, findings))


if __name__ == "__main__":
    main()
