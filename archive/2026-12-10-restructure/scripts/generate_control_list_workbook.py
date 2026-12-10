"""Build the Example Org control-list internal audit plan workbook (Excel 365, live formulas).

Everything in the workbook is FICTIONAL example data for a made-up organisation, Example Org.
Run from the repository root:

    pip install -r scripts/requirements.txt
    python3 scripts/generate_control_list_workbook.py

Output: sample-data/internal-audit-planner/Internal_Audit_Plan_Control_List_SAMPLE.xlsx
"""
from __future__ import annotations

import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as L
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.formula import ArrayFormula

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "sample-data" / "internal-audit-planner" / "Internal_Audit_Plan_Control_List_SAMPLE.xlsx"

# ISO/IEC 27001:2022 clauses 4.1-10.2 (23 lines) and Annex A controls (93): id, name, theme
CONTROLS = [
    ('4.1', 'Understanding the organisation and its context', 'Clause'),
    ('4.2', 'Understanding the needs and expectations of interested parties', 'Clause'),
    ('4.3', 'Determining the scope of the ISMS', 'Clause'),
    ('4.4', 'Information security management system', 'Clause'),
    ('5.1', 'Leadership and commitment', 'Clause'),
    ('5.2', 'Policy', 'Clause'),
    ('5.3', 'Organisational roles, responsibilities and authorities', 'Clause'),
    ('6.1', 'Actions to address risks and opportunities', 'Clause'),
    ('6.2', 'Information security objectives and planning to achieve them', 'Clause'),
    ('6.3', 'Planning of changes', 'Clause'),
    ('7.1', 'Resources', 'Clause'),
    ('7.2', 'Competence', 'Clause'),
    ('7.3', 'Awareness', 'Clause'),
    ('7.4', 'Communication', 'Clause'),
    ('7.5', 'Documented information', 'Clause'),
    ('8.1', 'Operational planning and control', 'Clause'),
    ('8.2', 'Information security risk assessment', 'Clause'),
    ('8.3', 'Information security risk treatment', 'Clause'),
    ('9.1', 'Monitoring, measurement, analysis and evaluation', 'Clause'),
    ('9.2', 'Internal audit', 'Clause'),
    ('9.3', 'Management review', 'Clause'),
    ('10.1', 'Continual improvement', 'Clause'),
    ('10.2', 'Nonconformity and corrective action', 'Clause'),
    ('A.5.1', 'Policies for information security', 'Organisational'),
    ('A.5.2', 'Information security roles and responsibilities', 'Organisational'),
    ('A.5.3', 'Segregation of duties', 'Organisational'),
    ('A.5.4', 'Management responsibilities', 'Organisational'),
    ('A.5.5', 'Contact with authorities', 'Organisational'),
    ('A.5.6', 'Contact with special interest groups', 'Organisational'),
    ('A.5.7', 'Threat intelligence', 'Organisational'),
    ('A.5.8', 'Information security in project management', 'Organisational'),
    ('A.5.9', 'Inventory of information and other associated assets', 'Organisational'),
    ('A.5.10', 'Acceptable use of information and other associated assets', 'Organisational'),
    ('A.5.11', 'Return of assets', 'Organisational'),
    ('A.5.12', 'Classification of information', 'Organisational'),
    ('A.5.13', 'Labelling of information', 'Organisational'),
    ('A.5.14', 'Information transfer', 'Organisational'),
    ('A.5.15', 'Access control', 'Organisational'),
    ('A.5.16', 'Identity management', 'Organisational'),
    ('A.5.17', 'Authentication information', 'Organisational'),
    ('A.5.18', 'Access rights', 'Organisational'),
    ('A.5.19', 'Information security in supplier relationships', 'Organisational'),
    ('A.5.20', 'Addressing information security within supplier agreements', 'Organisational'),
    ('A.5.21', 'Managing information security in the ICT supply chain', 'Organisational'),
    ('A.5.22', 'Monitoring, review and change management of supplier services', 'Organisational'),
    ('A.5.23', 'Information security for use of cloud services', 'Organisational'),
    ('A.5.24', 'Information security incident management planning and preparation', 'Organisational'),
    ('A.5.25', 'Assessment and decision on information security events', 'Organisational'),
    ('A.5.26', 'Response to information security incidents', 'Organisational'),
    ('A.5.27', 'Learning from information security incidents', 'Organisational'),
    ('A.5.28', 'Collection of evidence', 'Organisational'),
    ('A.5.29', 'Information security during disruption', 'Organisational'),
    ('A.5.30', 'ICT readiness for business continuity', 'Organisational'),
    ('A.5.31', 'Legal, statutory, regulatory and contractual requirements', 'Organisational'),
    ('A.5.32', 'Intellectual property rights', 'Organisational'),
    ('A.5.33', 'Protection of records', 'Organisational'),
    ('A.5.34', 'Privacy and protection of PII', 'Organisational'),
    ('A.5.35', 'Independent review of information security', 'Organisational'),
    ('A.5.36', 'Compliance with policies, rules and standards for information security', 'Organisational'),
    ('A.5.37', 'Documented operating procedures', 'Organisational'),
    ('A.6.1', 'Screening', 'People'),
    ('A.6.2', 'Terms and conditions of employment', 'People'),
    ('A.6.3', 'Information security awareness, education and training', 'People'),
    ('A.6.4', 'Disciplinary process', 'People'),
    ('A.6.5', 'Responsibilities after termination or change of employment', 'People'),
    ('A.6.6', 'Confidentiality or non-disclosure agreements', 'People'),
    ('A.6.7', 'Remote working', 'People'),
    ('A.6.8', 'Information security event reporting', 'People'),
    ('A.7.1', 'Physical security perimeters', 'Physical'),
    ('A.7.2', 'Physical entry', 'Physical'),
    ('A.7.3', 'Securing offices, rooms and facilities', 'Physical'),
    ('A.7.4', 'Physical security monitoring', 'Physical'),
    ('A.7.5', 'Protecting against physical and environmental threats', 'Physical'),
    ('A.7.6', 'Working in secure areas', 'Physical'),
    ('A.7.7', 'Clear desk and clear screen', 'Physical'),
    ('A.7.8', 'Equipment siting and protection', 'Physical'),
    ('A.7.9', 'Security of assets off-premises', 'Physical'),
    ('A.7.10', 'Storage media', 'Physical'),
    ('A.7.11', 'Supporting utilities', 'Physical'),
    ('A.7.12', 'Cabling security', 'Physical'),
    ('A.7.13', 'Equipment maintenance', 'Physical'),
    ('A.7.14', 'Secure disposal or re-use of equipment', 'Physical'),
    ('A.8.1', 'User endpoint devices', 'Technological'),
    ('A.8.2', 'Privileged access rights', 'Technological'),
    ('A.8.3', 'Information access restriction', 'Technological'),
    ('A.8.4', 'Access to source code', 'Technological'),
    ('A.8.5', 'Secure authentication', 'Technological'),
    ('A.8.6', 'Capacity management', 'Technological'),
    ('A.8.7', 'Protection against malware', 'Technological'),
    ('A.8.8', 'Management of technical vulnerabilities', 'Technological'),
    ('A.8.9', 'Configuration management', 'Technological'),
    ('A.8.10', 'Information deletion', 'Technological'),
    ('A.8.11', 'Data masking', 'Technological'),
    ('A.8.12', 'Data leakage prevention', 'Technological'),
    ('A.8.13', 'Information backup', 'Technological'),
    ('A.8.14', 'Redundancy of information processing facilities', 'Technological'),
    ('A.8.15', 'Logging', 'Technological'),
    ('A.8.16', 'Monitoring activities', 'Technological'),
    ('A.8.17', 'Clock synchronisation', 'Technological'),
    ('A.8.18', 'Use of privileged utility programs', 'Technological'),
    ('A.8.19', 'Installation of software on operational systems', 'Technological'),
    ('A.8.20', 'Networks security', 'Technological'),
    ('A.8.21', 'Security of network services', 'Technological'),
    ('A.8.22', 'Segregation of networks', 'Technological'),
    ('A.8.23', 'Web filtering', 'Technological'),
    ('A.8.24', 'Use of cryptography', 'Technological'),
    ('A.8.25', 'Secure development life cycle', 'Technological'),
    ('A.8.26', 'Application security requirements', 'Technological'),
    ('A.8.27', 'Secure system architecture and engineering principles', 'Technological'),
    ('A.8.28', 'Secure coding', 'Technological'),
    ('A.8.29', 'Security testing in development and acceptance', 'Technological'),
    ('A.8.30', 'Outsourced development', 'Technological'),
    ('A.8.31', 'Separation of development, test and production environments', 'Technological'),
    ('A.8.32', 'Change management', 'Technological'),
    ('A.8.33', 'Test information', 'Technological'),
    ('A.8.34', 'Protection of information systems during audit testing', 'Technological'),
]

MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"]
ENTITIES = ["UK", "FR", "DE", "ES"]
SITES = {  # site -> entity (Example Org)
    "HQ (UK)": "UK", "UK Site A": "UK",
    "Entity FR office": "FR",
    "Entity DE Site 1": "DE", "Entity DE Site 2": "DE",
    "Entity ES office": "ES",
}
# Function-based audit list: title, scope, usual month per site/entity (no FR/DE/ES in Jul/Aug)
AUDITS = [
    ("ISMS Management", "Central", {"HQ (UK)": "Jan"}),
    ("ISMS Performance and Improvement", "Central", {"HQ (UK)": "Feb"}),
    ("Access Control", "Central", {"HQ (UK)": "Mar"}),
    ("IT Operations", "Central", {"HQ (UK)": "Apr"}),
    ("Software Engineering", "Central", {"HQ (UK)": "May"}),
    ("Incident Management", "Central", {"HQ (UK)": "Jun"}),
    ("Business Continuity", "Central", {"HQ (UK)": "Jul"}),
    ("Change Management", "Central", {"HQ (UK)": "Aug"}),
    ("Supplier Management", "Per entity", {"UK": "Mar", "FR": "Apr", "DE": "Jun", "ES": "May"}),
    ("HR Security", "Per entity", {"UK": "Feb", "FR": "Apr", "DE": "Jun", "ES": "May"}),
    ("Data Protection", "Per entity", {"UK": "Jul", "FR": "Apr", "DE": "Jun", "ES": "May"}),
    ("Asset Management", "Per entity", {"UK": "Aug", "FR": "Apr", "DE": "Jun", "ES": "May"}),
    ("Physical Security", "Per site", {"HQ (UK)": "Sep", "UK Site A": "Sep", "Entity FR office": "Apr",
                                        "Entity DE Site 1": "Jun", "Entity DE Site 2": "Jun", "Entity ES office": "May"}),
    ("Local IT", "Per site", {"HQ (UK)": "Sep", "UK Site A": "Sep", "Entity FR office": "Apr",
                               "Entity DE Site 1": "Jun", "Entity DE Site 2": "Jun", "Entity ES office": "May"}),
]
SCOPE = {t: s for t, s, _ in AUDITS}


def num(c: str) -> int:
    return int(c.split(".")[-1])


def natural_home(c: str, theme: str) -> str:
    """Where the control was usually tested in the (fictional) previous cycle."""
    if theme == "Clause":
        return "ISMS Management" if int(c.split(".")[0]) <= 7 else "ISMS Performance and Improvement"
    if theme == "Physical":
        return "Physical Security"
    if theme == "People":
        return "Local IT" if c == "A.6.7" else "HR Security"
    n = num(c)
    if c.startswith("A.5."):
        if n <= 8 or n >= 35: return "ISMS Management"
        if n <= 14: return "Asset Management"
        if n <= 18: return "Access Control"
        if n <= 23: return "Supplier Management"
        if n <= 28: return "Incident Management"
        if n <= 30: return "Business Continuity"
        return "Data Protection"
    if n == 1: return "Local IT"
    if n <= 5: return "Access Control"
    if n == 32: return "Change Management"
    if n <= 24: return "IT Operations"
    return "Software Engineering"


def location(c: str, theme: str) -> str:
    if theme == "Physical" or theme == "People":
        return "Local"
    if c in {"A.5.9", "A.5.10", "A.5.11", "A.5.19", "A.5.20", "A.5.21", "A.5.22", "A.5.31", "A.5.32", "A.5.33", "A.5.34", "A.8.1"}:
        return "Local"
    return "Central"


def synthetic_findings(seed: int = 8):
    """About 200 clearly fictional result rows: audit ID, year, entity, site, audit title, control, result."""
    rnd = random.Random(seed)
    homes = {c: natural_home(c, t) for c, _, t in CONTROLS}
    rows, n = [], 0
    for year in (2024, 2025, 2026):
        for title, scope, months in AUDITS:
            places = list(months)
            # previous cycle: central audits each year at roughly two-in-three, local audits rotate
            if scope == "Central" and rnd.random() < 0.35:
                continue
            if scope != "Central":
                places = rnd.sample(places, k=max(1, len(places) // 2))
            for place in places:
                n += 1
                aid = f"EX-{str(year)[2:]}-{n:03d}"
                ent = place if place in ENTITIES else SITES[place]
                site = "" if place in ENTITIES else place
                ctrls = [c for c, _, _ in CONTROLS if homes[c] == title]
                k = min(len(ctrls), rnd.randint(3, 5))
                for c in rnd.sample(ctrls, k=k):
                    r = rnd.random()
                    res = "MEETS" if r < 0.52 else "OFI" if r < 0.77 else "MINNC" if r < 0.89 else "TRAIL" if r < 0.975 else "MAJNC"
                    rows.append((aid, year, ent, site, title, c, res))
                # occasional cross-audit sample, so the home-audit "vote" has something to decide
                if rnd.random() < 0.25:
                    c = rnd.choice([c for c, _, _ in CONTROLS if homes[c] != title and not c[0].isdigit()])
                    rows.append((aid, year, ent, site, title, c, rnd.choice(["MEETS", "OFI"])))
    return rows


HDR = PatternFill("solid", fgColor="1F3864")
WF = Font(bold=True, color="FFFFFF")
INP = PatternFill("solid", fgColor="FFF2CC")
CODES = {"MEETS": ("70AD47", "000000"), "OFI": ("FFFF00", "000000"), "MINNC": ("FFC000", "000000"),
         "TRAIL": ("7030A0", "FFFFFF"), "MAJNC": ("FF0000", "FFFFFF")}
PRI = {"High": "F4B183", "Medium": "FFE699", "Low": "C6E0B4"}


def fill(c):
    return PatternFill("solid", fgColor=c)


def header(ws, row, heads, widths):
    for i, (h, w) in enumerate(zip(heads, widths), 1):
        c = ws.cell(row, i, h)
        c.font, c.fill = WF, HDR
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[L(i)].width = w


def dv(ws, formula, ref):
    v = DataValidation(type="list", formula1=formula, allow_blank=True, showErrorMessage=True)
    ws.add_data_validation(v)
    v.add(ref)


def build() -> Path:
    wb = Workbook()
    PFMAX, LAST = 400, len(CONTROLS) + 2  # Control List data rows 3..118

    # ---------------- README ----------------
    rd = wb.active
    rd.title = "README"
    rd.column_dimensions["A"].width = 120
    text = [
        "Example Org - control-based internal audit plan 2027-2029 (Control List design)",
        "FICTIONAL EXAMPLE DATA. Example Org, its sites, audit IDs (EX-...) and findings are made up. Do not use as live evidence.",
        "Needs Excel for Microsoft 365 or Excel 2021+ (FILTER, UNIQUE, SORTBY, LET, XLOOKUP, TEXTJOIN). Some formulas are stored as array formulas, so Excel may show them in { } braces; that is expected.",
        "",
        "HOW THE TABS FIT TOGETHER",
        "1. Previous Findings - one row per past audit x control result (MEETS, OFI, MINNC, TRAIL, MAJNC). This is the only data you type in, plus the yellow cells.",
        "2. Control List - one row per clause and Annex A control (116). Counts NC/trails and OFIs, suggests a priority, suggests a home audit (the audit title that tested the control most often), and sets the 2027/2028/2029 years from the priority and a rotation number.",
        "3. Audit Calendar - one row per audit per site or entity per year. The Controls column lists every control whose home audit is that title and which is due that year.",
        "4. Control Coverage Plan - pulls the 2027-2029 flags back per control and flags NOT SCHEDULED and GAP (years covered below the required number).",
        "5. Checks - totals and rule checks. Every line should say OK.",
        "6. Lists - drop-down values, including the standard audit titles.",
        "",
        "RULES",
        "Priority: NC/trail count above 0 = High; otherwise any OFI, or a clause = Medium; otherwise Low. Use 'Priority override' for a manual bump and write the reason.",
        "Frequency in 2027-2029: High every year; Medium twice; Low once. The rotation column spreads Medium and Low controls evenly across the three years.",
        "Calendar: January to September only; no fieldwork at Entity FR, Entity DE or Entity ES in July or August.",
        "",
        "Licence: MIT (same as the repository). See HOW-IT-WAS-BUILT on the documentation site for every formula explained.",
    ]
    for i, t in enumerate(text, 1):
        c = rd.cell(i, 1, t)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if i == 1 or t.isupper():
            c.font = Font(bold=True, size=13 if i == 1 else 11, color="1F3864")
    rd["A2"].font = Font(bold=True, color="C00000")

    # ---------------- Lists ----------------
    ls = wb.create_sheet("Lists")
    cols = {"A": ("Audit Title", [t for t, _, _ in AUDITS]), "B": ("Scope", [s for _, s, _ in AUDITS]),
            "D": ("Priority", ["High", "Medium", "Low"]), "E": ("Result code", list(CODES)),
            "F": ("Entity", ENTITIES), "G": ("Site", list(SITES)), "H": ("Month (Jan-Sep)", MON),
            "I": ("Location", ["Central", "Local"])}
    for col, (h, vals) in cols.items():
        ls[f"{col}1"] = h
        ls[f"{col}1"].font, ls[f"{col}1"].fill = WF, HDR
        for i, v in enumerate(vals, 2):
            ls[f"{col}{i}"] = v
        ls.column_dimensions[col].width = 34 if col == "A" else 16
    NT = len(AUDITS) + 1

    # ---------------- Previous Findings ----------------
    pf = wb.create_sheet("Previous Findings")
    header(pf, 1, ["Audit ID", "Year", "Entity", "Site", "Audit Title", "Control ID", "Result", "In Control List?", "Data flag"],
           [11, 7, 8, 18, 32, 10, 9, 11, 22])
    F = synthetic_findings()
    for i, row in enumerate(F, 2):
        for j, v in enumerate(row, 1):
            pf.cell(i, j, v if v != "" else None)
        pf.cell(i, 9, "Synthetic example")
    for i in range(2, PFMAX + 1):
        pf.cell(i, 8, f'=IF(F{i}="","",IF(COUNTIF(ControlIDs,F{i})>0,"Y","N"))')
    pf.freeze_panes = "A2"
    pf.auto_filter.ref = f"A1:I{PFMAX}"
    dv(pf, "=Lists!$E$2:$E$6", f"G2:G{PFMAX}")
    dv(pf, f"=Lists!$A$2:$A${NT}", f"E2:E{PFMAX}")
    dv(pf, "=Lists!$F$2:$F$5", f"C2:C{PFMAX}")
    for code, (bg, fg) in CODES.items():
        pf.conditional_formatting.add(f"G2:G{PFMAX}", FormulaRule(formula=[f'$G2="{code}"'], fill=fill(bg), font=Font(bold=True, color=fg)))
    pf.conditional_formatting.add(f"H2:H{PFMAX}", FormulaRule(formula=['$H2="N"'], fill=fill("FF7C80")))

    # ---------------- Control List ----------------
    cl = wb.create_sheet("Control List", 1)
    cl["A1"] = "Control List - one row per clause and Annex A control. Yellow cells are inputs; everything else is a formula."
    cl["A1"].font = Font(bold=True)
    heads = ["#", "Control ID", "Control / clause name", "Theme", "Location", "NC/Trail count", "OFI count", "Suggested priority",
             "Priority override (input)", "Priority (final)", "Priority reason", "Previous audits", "Audit IDs", "Suggested home audit",
             "Home audit (final)", "Rotation", "2027", "2028", "2029"]
    header(cl, 2, heads, [4, 9, 44, 13, 9, 8, 7, 10, 10, 10, 34, 40, 30, 28, 28, 8, 6, 6, 6])
    for k, (c, name, theme) in enumerate(CONTROLS, 3):
        cl.cell(k, 1, k - 2); cl.cell(k, 2, c); cl.cell(k, 3, name); cl.cell(k, 4, theme); cl.cell(k, 5, location(c, theme))
        cl.cell(k, 6, f'=COUNTIFS(ids,B{k},results,"MINNC")+COUNTIFS(ids,B{k},results,"MAJNC")+COUNTIFS(ids,B{k},results,"TRAIL")')
        cl.cell(k, 7, f'=COUNTIFS(ids,B{k},results,"OFI")')
        cl.cell(k, 8, f'=IF(F{k}>0,"High",IF(OR(G{k}>0,D{k}="Clause"),"Medium","Low"))')
        cl.cell(k, 10, f'=IF(I{k}<>"",I{k},H{k})')
        cl.cell(k, 11, f'=IF(I{k}<>"","Manual override - write the reason here",IF(F{k}>0,"NC or trail in previous findings",IF(G{k}>0,"OFI in previous findings",IF(D{k}="Clause","Clause - minimum Medium","No NC, trail or OFI"))))')
        cl.cell(k, 12).value = ArrayFormula(f"L{k}", f'=IFERROR(_xlfn.TEXTJOIN(", ",TRUE,_xlfn.UNIQUE(_xlfn._xlws.FILTER(titles,(ids=B{k})*(titles<>""),""))),"")')
        cl.cell(k, 13).value = ArrayFormula(f"M{k}", f'=IFERROR(_xlfn.TEXTJOIN(", ",TRUE,_xlfn.UNIQUE(_xlfn._xlws.FILTER(auditids,(ids=B{k})*(auditids<>""),""))),"")')
        cl.cell(k, 14).value = ArrayFormula(f"N{k}", f'=_xlfn.LET(_xlpm.u,_xlfn.UNIQUE(_xlfn._xlws.FILTER(titles,(ids=B{k})*(titles<>""),"")),IFERROR(INDEX(_xlfn.SORTBY(_xlpm.u,COUNTIFS(ids,B{k},titles,_xlpm.u),-1),1),""))')
        cl.cell(k, 15, natural_home(c, theme))  # final home audit: an input, pre-filled
        cl.cell(k, 16, f'=IF(J{k}="Medium",MOD(COUNTIF(J$3:J{k},"Medium"),3),IF(J{k}="Low",MOD(COUNTIF(J$3:J{k},"Low"),3),""))')
        cl.cell(k, 17, f'=IF(J{k}="High","Y",IF(J{k}="Medium",IF(OR(P{k}=1,P{k}=0),"Y",""),IF(P{k}=1,"Y","")))')
        cl.cell(k, 18, f'=IF(J{k}="High","Y",IF(J{k}="Medium",IF(OR(P{k}=1,P{k}=2),"Y",""),IF(P{k}=2,"Y","")))')
        cl.cell(k, 19, f'=IF(J{k}="High","Y",IF(J{k}="Medium",IF(OR(P{k}=2,P{k}=0),"Y",""),IF(P{k}=0,"Y","")))')
        for col in (9, 15):
            cl.cell(k, col).fill = INP
    cl.freeze_panes = "C3"
    cl.auto_filter.ref = f"A2:S{LAST}"
    dv(cl, "=Lists!$D$2:$D$4", f"I3:I{LAST}")
    dv(cl, f"=Lists!$A$2:$A${NT}", f"O3:O{LAST}")
    dv(cl, "=Lists!$I$2:$I$3", f"E3:E{LAST}")
    for t, c in PRI.items():
        for col in "HJ":
            cl.conditional_formatting.add(f"{col}3:{col}{LAST}", FormulaRule(formula=[f'${col}3="{t}"'], fill=fill(c)))
    cl.conditional_formatting.add(f"Q3:S{LAST}", FormulaRule(formula=['Q3="Y"'], fill=fill("9DC3E6"), font=Font(bold=True)))
    cl.conditional_formatting.add(f"O3:O{LAST}", FormulaRule(formula=['AND(N3<>"",O3<>N3)'], fill=fill("DDEBF7")))

    # ---------------- Audit Calendar ----------------
    ac = wb.create_sheet("Audit Calendar")
    header(ac, 1, ["Year", "Month", "Audit Title", "Site", "Controls", "No. of controls", "International?", "Rule check"],
           [7, 7, 32, 26, 80, 9, 11, 34])
    cal = []
    for y in (2027, 2028, 2029):
        for t, scope, months in AUDITS:
            for place, m in months.items():
                site = f"All {place} sites (remote)" if place in ENTITIES else place
                ent = place if place in ENTITIES else SITES[place]
                cal.append((y, m, t, site, ent))
    cal.sort(key=lambda x: (x[0], MON.index(x[1]), [a[0] for a in AUDITS].index(x[2]), x[3]))
    for i, (y, m, t, site, ent) in enumerate(cal, 2):
        ac.cell(i, 1, y); ac.cell(i, 2, m); ac.cell(i, 3, t); ac.cell(i, 4, site)
        ac.cell(i, 5).value = ArrayFormula(f"E{i}", f'=_xlfn.TEXTJOIN(", ",TRUE,_xlfn._xlws.FILTER(ControlIDs,(HomeAudit=C{i})*(CHOOSE(A{i}-2026,Y2027,Y2028,Y2029)="Y"),""))')
        ac.cell(i, 6, f'=IF(E{i}="",0,LEN(E{i})-LEN(SUBSTITUTE(E{i},",",""))+1)')
        ac.cell(i, 7, "No" if ent == "UK" else "Yes")
        ac.cell(i, 8, f'=IF(AND(G{i}="Yes",OR(B{i}="Jul",B{i}="Aug")),"BREACH: international in Jul/Aug",IF(ISNA(MATCH(B{i},Lists!$H$2:$H$10,0)),"BREACH: outside Jan-Sep",IF(F{i}=0,"INFO: no controls due","OK")))')
    NC = len(cal) + 1
    ac.freeze_panes = "D2"
    ac.auto_filter.ref = f"A1:H{NC}"
    dv(ac, f"=Lists!$A$2:$A${NT}", f"C2:C{NC + 50}")
    dv(ac, "=Lists!$H$2:$H$10", f"B2:B{NC + 50}")
    ac.conditional_formatting.add(f"H2:H{NC}", FormulaRule(formula=['LEFT(H2,6)="BREACH"'], fill=fill("FF0000"), font=Font(bold=True, color="FFFFFF")))
    ac.conditional_formatting.add(f"H2:H{NC}", FormulaRule(formula=['LEFT(H2,4)="INFO"'], fill=fill("D9D9D9")))
    ac.conditional_formatting.add(f"H2:H{NC}", FormulaRule(formula=['H2="OK"'], fill=fill("C6E0B4")))

    # ---------------- Control Coverage Plan ----------------
    cc = wb.create_sheet("Control Coverage Plan")
    header(cc, 1, ["Control ID", "Control / clause name", "Priority (final)", "Home audit", "2027", "2028", "2029",
                   "Scheduled?", "Years covered", "Required years", "Coverage"], [10, 44, 10, 28, 6, 6, 6, 15, 9, 9, 10])
    CL = "'Control List'"
    for i in range(2, len(CONTROLS) + 2):
        k = i + 1
        cc.cell(i, 1, f"={CL}!B{k}"); cc.cell(i, 2, f"={CL}!C{k}")
        cc.cell(i, 3, f'=_xlfn.XLOOKUP(A{i},ControlIDs,{CL}!$J$3:$J${LAST},"")')
        cc.cell(i, 4, f'=_xlfn.XLOOKUP(A{i},ControlIDs,HomeAudit,"")')
        cc.cell(i, 5, f'=_xlfn.XLOOKUP(A{i},ControlIDs,Y2027,"")&""')
        cc.cell(i, 6, f'=_xlfn.XLOOKUP(A{i},ControlIDs,Y2028,"")&""')
        cc.cell(i, 7, f'=_xlfn.XLOOKUP(A{i},ControlIDs,Y2029,"")&""')
        cc.cell(i, 8, f'=IF(COUNTIF(E{i}:G{i},"Y")=0,"NOT SCHEDULED","OK")')
        cc.cell(i, 9, f'=COUNTIF(E{i}:G{i},"Y")')
        cc.cell(i, 10, f'=IF(C{i}="High",3,IF(C{i}="Medium",2,1))')
        cc.cell(i, 11, f'=IF(I{i}<J{i},"GAP","OK")')
    n2 = len(CONTROLS) + 1
    cc.freeze_panes = "C2"
    cc.conditional_formatting.add(f"H2:H{n2}", FormulaRule(formula=['H2="NOT SCHEDULED"'], fill=fill("FF7C80"), font=Font(bold=True)))
    cc.conditional_formatting.add(f"K2:K{n2}", FormulaRule(formula=['K2="GAP"'], fill=fill("FF7C80"), font=Font(bold=True)))
    cc.conditional_formatting.add(f"K2:K{n2}", FormulaRule(formula=['K2="OK"'], fill=fill("C6E0B4")))
    cc.conditional_formatting.add(f"E2:G{n2}", FormulaRule(formula=['E2="Y"'], fill=fill("9DC3E6"), font=Font(bold=True)))
    for t, c in PRI.items():
        cc.conditional_formatting.add(f"C2:C{n2}", FormulaRule(formula=[f'C2="{t}"'], fill=fill(c)))

    # ---------------- Checks ----------------
    ck = wb.create_sheet("Checks", 3)
    header(ck, 1, ["#", "Check", "Value", "Compare with", "Status"], [4, 70, 14, 14, 14])
    PF = "'Previous Findings'"
    AC = "'Audit Calendar'"
    CC = "'Control Coverage Plan'"
    checks = [
        ("NC/Trail: SUM of Control List counts vs COUNTIF of MINNC + MAJNC + TRAIL in Previous Findings", f"=SUM({CL}!F3:F{LAST})",
         f'=COUNTIF(results,"MINNC")+COUNTIF(results,"MAJNC")+COUNTIF(results,"TRAIL")', "eq"),
        ("OFI: SUM of Control List counts vs COUNTIF of OFI in Previous Findings", f"=SUM({CL}!G3:G{LAST})", '=COUNTIF(results,"OFI")', "eq"),
        ("Previous Findings rows whose control is not in the Control List", f'=COUNTIF({PF}!H2:H{PFMAX},"N")', None, "zero"),
        ("Control List lines (expect 116 = 23 clauses + 93 Annex A)", "=COUNTA(ControlIDs)", 116, "eq"),
        ("Home audits not in the Audit Title list", f'=SUMPRODUCT((HomeAudit<>"")*ISNA(MATCH(HomeAudit,Lists!$A$2:$A${NT},0)))', None, "zero"),
        ("Controls due in a year with no calendar row for their home audit",
         f'=SUMPRODUCT((Y2027="Y")*(COUNTIFS({AC}!$A$2:$A${NC},2027,{AC}!$C$2:$C${NC},HomeAudit)=0))'
         f'+SUMPRODUCT((Y2028="Y")*(COUNTIFS({AC}!$A$2:$A${NC},2028,{AC}!$C$2:$C${NC},HomeAudit)=0))'
         f'+SUMPRODUCT((Y2029="Y")*(COUNTIFS({AC}!$A$2:$A${NC},2029,{AC}!$C$2:$C${NC},HomeAudit)=0))', None, "zero"),
        ("Audit Calendar: international fieldwork in July or August", f'=COUNTIF({AC}!H2:H{NC},"BREACH: international*")', None, "zero"),
        ("Audit Calendar: audits outside January-September", f'=COUNTIF({AC}!H2:H{NC},"BREACH: outside*")', None, "zero"),
        ("Control Coverage Plan: NOT SCHEDULED", f'=COUNTIF({CC}!H2:H{n2},"NOT SCHEDULED")', None, "zero"),
        ("Control Coverage Plan: GAP (years covered below required)", f'=COUNTIF({CC}!K2:K{n2},"GAP")', None, "zero"),
        ("Info: calendar rows with no controls due that year", f'=COUNTIF({AC}!H2:H{NC},"INFO*")', None, "info"),
        ("Info: priority mix (High / Medium / Low)", f'=COUNTIF({CL}!J3:J{LAST},"High")&" / "&COUNTIF({CL}!J3:J{LAST},"Medium")&" / "&COUNTIF({CL}!J3:J{LAST},"Low")', None, "info"),
        ("Info: control-audits per year 2027 / 2028 / 2029", '=COUNTIF(Y2027,"Y")&" / "&COUNTIF(Y2028,"Y")&" / "&COUNTIF(Y2029,"Y")', None, "info"),
    ]
    for k, (name, val, cmp_, kind) in enumerate(checks, 2):
        ck.cell(k, 1, k - 1); ck.cell(k, 2, name); ck.cell(k, 3, val)
        if cmp_ is not None:
            ck.cell(k, 4, cmp_)
        ck.cell(k, 5, {"eq": f'=IF(C{k}=D{k},"OK","MISMATCH")', "zero": f'=IF(C{k}=0,"OK","FAIL")', "info": '="INFO"'}[kind])
        ck.cell(k, 2).alignment = Alignment(wrap_text=True, vertical="top")
    ck.conditional_formatting.add("E2:E30", FormulaRule(formula=['E2="OK"'], fill=fill("C6E0B4")))
    ck.conditional_formatting.add("E2:E30", FormulaRule(formula=['OR(E2="MISMATCH",E2="FAIL")'], fill=fill("FF7C80"), font=Font(bold=True)))

    # ---------------- names and order ----------------
    names = {"ids": f"'Previous Findings'!$F$2:$F${PFMAX}", "titles": f"'Previous Findings'!$E$2:$E${PFMAX}",
             "results": f"'Previous Findings'!$G$2:$G${PFMAX}", "auditids": f"'Previous Findings'!$A$2:$A${PFMAX}",
             "ControlIDs": f"'Control List'!$B$3:$B${LAST}", "HomeAudit": f"'Control List'!$O$3:$O${LAST}",
             "Y2027": f"'Control List'!$Q$3:$Q${LAST}", "Y2028": f"'Control List'!$R$3:$R${LAST}", "Y2029": f"'Control List'!$S$3:$S${LAST}"}
    for n, ref in names.items():
        wb.defined_names[n] = DefinedName(n, attr_text=ref)
    wb._sheets = [wb[t] for t in ["README", "Control List", "Previous Findings", "Checks", "Audit Calendar", "Control Coverage Plan", "Lists"]]
    wb.calculation.fullCalcOnLoad = True
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    return OUT


if __name__ == "__main__":
    print(f"Wrote {build()}")
