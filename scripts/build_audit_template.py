#!/usr/bin/env python3
"""Build the control-based Word audit report template (mail-merge DRAFT and pre-filled EXAMPLE).

Writes, by default into sample-data/internal-audit-planner/:
    Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx    (MERGEFIELDs, ready for Word mail merge)
    Control_Based_Audit_Template_EXAMPLE_<Audit_ID>.docx      (same layout, fields filled from one row)

The merge fields match the columns of the "Mail Merge Source" tab in
Internal_Audit_Plan_Control_Based_SAMPLE.xlsx, which is written with values (not formulas)
so that Word can read it. The EXAMPLE copy is filled from that tab.

    python3 scripts/build_audit_template.py [--out DIR] [--example 2027-7] [--force]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "sample-data" / "internal-audit-planner"
WORKBOOK = DEFAULT_OUT / "Internal_Audit_Plan_Control_Based_SAMPLE.xlsx"
MERGE_SHEET = "Mail Merge Source"
DRAFT_NAME = "Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx"

RED = RGBColor(0xC0, 0x00, 0x00)
BLACK = RGBColor(0, 0, 0)


def merge_row(audit_id: str) -> dict[str, str]:
    ws = load_workbook(WORKBOOK, read_only=True)[MERGE_SHEET]
    rows = ws.iter_rows(values_only=True)
    cols = list(next(rows))
    for values in rows:
        rec = dict(zip(cols, values))
        if str(rec["Audit_ID"]) == audit_id:
            return {k: "" if v is None else str(v) for k, v in rec.items()}
    sys.exit(f"Audit_ID {audit_id} not found on the {MERGE_SHEET} tab of {WORKBOOK.name}")


def build(example: dict[str, str] | None, path: Path) -> None:
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.2)
    sec.top_margin = sec.bottom_margin = Cm(2.0)
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    st.paragraph_format.space_after = Pt(4)
    for h, sz in (("Heading 1", 16), ("Heading 2", 13), ("Title", 20)):
        s = doc.styles[h]
        s.font.name, s.font.size, s.font.bold, s.font.color.rgb = "Calibri", Pt(sz), True, BLACK
        rpr = s.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            rpr.append(rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), "Calibri")
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
            if rf.get(qn(a)) is not None:
                del rf.attrib[qn(a)]
        s.paragraph_format.space_before, s.paragraph_format.space_after = Pt(12), Pt(6)

    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.add_run("ISO/IEC 27001:2022 Internal Audit Report – Control-Based  |  Page ").font.size = Pt(9)
    fl = OxmlElement("w:fldSimple")
    fl.set(qn("w:instr"), "PAGE")
    rr, rp, sz = OxmlElement("w:r"), OxmlElement("w:rPr"), OxmlElement("w:sz")
    sz.set(qn("w:val"), "18")
    rp.append(sz)
    rr.append(rp)
    t = OxmlElement("w:t")
    t.text = "1"
    rr.append(t)
    fl.append(rr)
    fp._p.append(fl)

    def run(p, text, red=False, bold=False, italic=False, size=None):
        r = p.add_run(text)
        r.font.color.rgb = RED if red else BLACK
        r.bold, r.italic = bold, italic
        if size:
            r.font.size = Pt(size)
        return r

    def field(p, name, bold=False):
        if example is not None:
            return run(p, example[name], bold=bold)
        fs = OxmlElement("w:fldSimple")
        fs.set(qn("w:instr"), f" MERGEFIELD {name} ")
        r, rpr = OxmlElement("w:r"), OxmlElement("w:rPr")
        if bold:
            rpr.append(OxmlElement("w:b"))
        r.append(rpr)
        t = OxmlElement("w:t")
        t.text = f"«{name}»"
        r.append(t)
        fs.append(r)
        p._p.append(fs)

    def rich(p, parts):
        # str = black; ('r', txt) red; ('b', txt) bold; ('ri', txt) red italic; ('f', name) field; ('fb', name) bold field
        for x in parts:
            if isinstance(x, str):
                run(p, x)
            elif x[0] == "r":
                run(p, x[1], red=True)
            elif x[0] == "b":
                run(p, x[1], bold=True)
            elif x[0] == "ri":
                run(p, x[1], red=True, italic=True)
            elif x[0] == "f":
                field(p, x[1])
            elif x[0] == "fb":
                field(p, x[1], bold=True)

    def para(parts, style=None, after=None):
        p = doc.add_paragraph(style=style)
        rich(p, parts)
        if after is not None:
            p.paragraph_format.space_after = Pt(after)
        return p

    def bullet(parts):
        p = doc.add_paragraph(style="List Bullet")
        rich(p, parts)
        p.paragraph_format.space_after = Pt(2)
        return p

    def fix_grid(t, widths):
        tbl = t._tbl
        grid = tbl.tblGrid
        for g in list(grid):
            grid.remove(g)
        for w in widths:
            gc = OxmlElement("w:gridCol")
            gc.set(qn("w:w"), str(int(w * 567)))
            grid.append(gc)
        lay = OxmlElement("w:tblLayout")
        lay.set(qn("w:type"), "fixed")
        tbl.tblPr.append(lay)

    def shade(cell, hexcol):
        sh = OxmlElement("w:shd")
        sh.set(qn("w:val"), "clear")
        sh.set(qn("w:color"), "auto")
        sh.set(qn("w:fill"), hexcol)
        cell._tc.get_or_add_tcPr().append(sh)

    def cellset(cell, parts, bold_label=False):
        cell.paragraphs[0].text = ""
        if not isinstance(parts, list):
            parts = [parts]
        lines = [[]]
        for x in parts:
            if x == "\n":
                lines.append([])
            else:
                lines[-1].append(x)
        for i, ln in enumerate(lines):
            p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            if bold_label:
                ln = [("b", x) if isinstance(x, str) else x for x in ln]
            rich(p, ln)

    def table(rows, widths, label_col=True, header=False):
        t = doc.add_table(rows=len(rows), cols=len(widths))
        t.style = "Table Grid"
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        for i, row in enumerate(rows):
            cells = t.rows[i].cells
            if len(row) == 1 and len(widths) > 1:
                cellset(cells[0].merge(cells[-1]), row[0], bold_label=header and i == 0)
                continue
            for j, val in enumerate(row):
                cellset(cells[j], val, bold_label=(label_col and j == 0) or (header and i == 0))
                if header and i == 0:
                    shade(cells[j], "D9D9D9")
        fix_grid(t, widths)
        for row in t.rows:
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for j, c in enumerate(row.cells):
                if j < len(widths):
                    c.width = Cm(widths[j])
                for p in c.paragraphs:
                    p.paragraph_format.keep_with_next = True
        doc.add_paragraph().paragraph_format.space_after = Pt(0)
        return t

    NJ = ("r", "Name, job title")

    # Title and header
    p = doc.add_paragraph(style="Title")
    run(p, "ISO/IEC 27001:2022 Internal Audit Report – Control-Based", bold=True, size=18)
    p.paragraph_format.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr()
    for b in pPr.findall(qn("w:pBdr")):
        pPr.remove(b)
    p = para([])
    run(p, "Text in red is guidance or a placeholder. Replace or delete it before you issue the report.", red=True, bold=True)

    table([
        ["Audit ID", [("f", "Audit_ID")]],
        ["Control", [("f", "Control_ID"), " ", ("f", "Control_Name")]],
        ["Theme", [("f", "Theme")]],
        ["Home audit", [("f", "Home_Audit")]],
        ["Entity / site", [("f", "Entity_Site")]],
        ["Planned month", [("f", "Scheduled_Month"), " ", ("f", "Year")]],
        ["Report date", [("r", "DD/MM/YYYY")]],
        ["Previous audit IDs", [("f", "Previous_Audit_IDs")]],
        ["Previous audit titles", [("f", "Previous_Audit_Titles")]],
        ["Auditor(s)", [NJ, "\n", NJ]],
        ["Auditee(s) / control owner", [NJ]],
        ["Other roles", [("r", "Name, job title (delete the row if not needed)")]],
    ], [4.5, 12.1])

    # Scope and criteria
    doc.add_heading("Audit Scope and Criteria", level=1)
    para(["This audit assessed whether control ", ("f", "Control_ID"), " ", ("f", "Control_Name"),
          " is designed and operating effectively at ", ("f", "Entity_Site"), ", against ISO/IEC 27001:2022."])
    para([("b", "Audit criteria:")], after=2)
    bullet(["Control ", ("f", "Control_ID"), " requirement and the policy or procedure that implements it"])
    bullet(["Is the control designed appropriately and operating effectively?"])
    bullet(["Is the control monitored and measured (KPIs, trend analysis)?"])
    bullet(["Is there evidence of continual improvement?"])
    bullet(["Significant changes since the last audit, if any"])
    para([("r", "This audit was held over [number] [face-to-face / video call / phone] session(s) [add dates if it took more than one session].")])

    # Control Test Record
    doc.add_heading("Control Test Record", level=1)
    para([("ri", "Complete before fieldwork (criteria, test, population, sample) and after it (result, evidence).")])
    table([
        ["Audit criteria", [("r", "Requirement, policy or procedure clause tested")]],
        ["Test performed", [("r", "Inquiry / inspection / observation / re-performance, and what was checked")]],
        ["Population", [("r", "What the sample was drawn from, with the period and source system")]],
        ["Sample size and selection", [("r", "Number of items and how they were chosen (random, judgemental, all)")]],
        ["Result code", [("r", "MEETS / OFI / OBS / MINNC / MAJNC / TRAIL")]],
        ["Evidence references", [("r", "Refs from Appendix – Evidence reviewed")]],
    ], [4.5, 12.1])

    # Executive summary
    doc.add_heading("Executive Summary", level=1)
    para([("r", "One or two short paragraphs: what was covered, the result, and the number of nonconformities, "
                "opportunities for improvement and observations raised. Write for the control owner and their line management.")])

    # Outcomes
    doc.add_heading("Audit outcomes", level=1)
    para([("b", "Open actions from previous audits:")], after=2)
    bullet(["Previous audit(s): ", ("f", "Previous_Audit_IDs"), ". ",
            ("r", "List any findings from them that are still open, or write “None”.")])
    para([], after=0)
    para([("b", "Nonconformities raised: "), ("r", "X")], after=2)
    bullet([("r", "[Summary of NC 1]")])
    para([], after=0)
    para([("b", "Opportunities for improvement (OFI) raised: "), ("r", "X")], after=2)
    bullet([("r", "[Summary of OFI 1]")])
    para([], after=0)
    para([("b", "Observations raised: "), ("r", "X")], after=2)
    bullet([("r", "[Summary of observation 1]")])
    para([], after=0)
    para([("b", "Audit trail(s) to follow up:")], after=2)
    para([("r", "Topics or related controls that were out of plan, not covered in depth, or belong to another team. "
                "Each becomes a TRAIL item in the findings tracker and may lead to another audit.")])

    # Findings
    doc.add_heading("Findings", level=1)
    doc.add_heading("Nonconformities", level=2)
    table([
        [[("r", "[Minor/Major]"), ("b", " NC 1")], [("r", "[Finding title]")]],
        ["Result code", [("r", "MINNC (minor) or MAJNC (major)")]],
        ["Statement of nonconformity", [("r", "[Minor/Major]"), " nonconformity: ", ("r", "statement of the NC"), "\n",
            ("b", "Major"), " – a systemic failure, or several related minor NCs, that raises significant doubt about "
            "the ability of the ISMS to achieve its intended outcomes.", "\n",
            ("b", "Minor"), " – a single, isolated failure to meet a requirement that does not significantly affect "
            "the ability of the ISMS to achieve its intended outcomes."]],
        ["Requirement", ["Clause/Control(s): ", ("f", "Control_ID")]],
        ["Objective evidence", [("r", "What was seen, with evidence references")]],
        ["Root cause", [("r", "[Root cause]")]],
        ["Correction", [("r", "Immediate fix, if possible")]],
        ["Corrective action", [("r", "Action that addresses the root cause")]],
        ["Corrective action owner", [NJ]],
        [[("b", "Corrective action plan due: "), ("r", "date within 30 days of the report"), "\n",
          ("b", "Target completion: "), "correction within 1 month; major NC closed within 3 months; "
          "minor NC closed within 6 months."]],
    ], [4.5, 12.1])
    para([("ri", "Copy the table for each additional NC (NC 2, NC 3…). Delete it if no NC was raised.")])

    doc.add_heading("Opportunities for improvement", level=2)
    table([
        [[("b", "OFI 1")], [("r", "[Finding title]")]],
        ["Result code", ["OFI"]],
        ["Requirement", ["Clause/Control(s): ", ("f", "Control_ID")]],
        ["Finding detail", [("r", "Brief description of the OFI")]],
        ["Recommended action", [("r", "[Recommended action]")]],
        ["Action owner", [NJ]],
        [[("b", "Target completion: "), "6 months. If it is not resolved within 1 year, the action owner either agrees "
          "a revised date with the audit lead or records a decision not to proceed, with the reason."]],
    ], [4.5, 12.1])
    para([("ri", "Copy the table for each additional OFI (OFI 2, OFI 3…). Delete it if no OFI was raised.")])

    doc.add_heading("Observations", level=2)
    table([
        [[("b", "OBS 1")], [("r", "[Observation title]")]],
        ["Result code", ["OBS"]],
        ["Requirement", ["Clause/Control(s): ", ("f", "Control_ID")]],
        ["Observation", [("r", "A condition that does not breach a requirement now but could lead to a nonconformity")]],
        ["Owner response", [("r", "Response recorded by the control owner (no formal corrective action required)")]],
        ["Re-check", [("r", "Re-checked at the next audit of this control")]],
    ], [4.5, 12.1])
    para([("ri", "Copy the table for each additional observation. Delete it if none was raised.")])

    # Appendix – scope
    doc.add_page_break()
    doc.add_heading("Appendix – Scope of Audit", level=1)
    para(["The table below shows the controls audited. The colour shows the result:"])
    key = doc.add_table(rows=1, cols=5)
    key.style = "Table Grid"
    key.alignment = WD_TABLE_ALIGNMENT.CENTER
    key.autofit = False
    for c, (txt, col) in zip(key.rows[0].cells, [
        ("Meets the requirement (MEETS)", "00B050"), ("Observation or OFI (OBS / OFI)", "FFFF00"),
        ("Minor NC (MINNC)", "FFC000"), ("Major NC (MAJNC)", "FF0000"), ("Audit trail (TRAIL)", "7030A0"),
    ]):
        cellset(c, [("b", txt)])
        shade(c, col)
        c.width = Cm(3.32)
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = c.paragraphs[0].runs[0]
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(255, 255, 255) if col in ("FF0000", "7030A0") else BLACK
    fix_grid(key, [3.32] * 5)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    table([
        ["ISO/IEC 27001 control / clause", "Control ID", "Theme", "Result"],
        [[("f", "Control_Name")], [("f", "Control_ID")], [("f", "Theme")], ""],
        ["", "", "", ""],
        ["", "", "", ""],
    ], [6.6, 3.6, 3.6, 2.8], label_col=False, header=True)
    para([("r", "Add rows only if this audit sampled related controls.")])

    doc.add_heading("Appendix – Evidence reviewed", level=1)
    table([["Ref", "Evidence (name, system or repository, version)", "Provided by", "Date"]] + [["", "", "", ""]] * 3,
          [1.6, 8.6, 3.8, 2.6], label_col=False, header=True)

    # How to use
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.rows[0].cells[0]
    c.width = Cm(16.6)
    shade(c, "FDE9E9")
    borders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "12")
        e.set(qn("w:color"), "C00000")
        borders.append(e)
    c._tc.get_or_add_tcPr().append(borders)
    run(c.paragraphs[0], "How to use (delete before you issue the report)", red=True, bold=True)
    steps = [
        "In Word, go to Mailings > Select Recipients > Use an Existing List. Choose the plan workbook and select the "
        "“Mail Merge Source” tab (it has an Audit_ID column and holds values, not formulas).",
        "Use Edit Recipient List to filter by Year or Audit_ID so that only the reports you need are created.",
        "Finish & Merge > Edit Individual Documents creates one draft per Audit_ID row (one control each).",
        "Save each draft, then replace or delete all red text before you issue it.",
        "Record each result (MEETS, OFI, OBS, MINNC, MAJNC or TRAIL) in the findings tracker.",
    ]
    for i, s in enumerate(steps, 1):
        q = c.add_paragraph()
        q.paragraph_format.space_after = Pt(2)
        run(q, f"{i}. {s}", red=True)
    if example is not None:
        q = c.add_paragraph()
        run(q, f"(This EXAMPLE copy is pre-filled from Mail Merge Source row {example['Audit_ID']} for preview only.)",
            red=True, italic=True)
    doc.save(path)
    print("Wrote", path)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--example", default="2027-7", help="Audit_ID used for the pre-filled EXAMPLE copy")
    ap.add_argument("--force", action="store_true", help="overwrite existing files")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    targets = [(None, args.out / DRAFT_NAME),
               (merge_row(args.example), args.out / f"Control_Based_Audit_Template_EXAMPLE_{args.example}.docx")]
    for _, path in targets:
        if path.exists() and not args.force:
            sys.exit(f"{path} exists; use --force to overwrite")
    for example, path in targets:
        build(example, path)


if __name__ == "__main__":
    main()
