import sys, os, copy
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

RED = RGBColor(0xC0,0x00,0x00)
BLACK = RGBColor(0,0,0)
import os, sys
OUT = (sys.argv[1] if len(sys.argv)>1 else 'templates/audit-report') + '/'
os.makedirs(OUT, exist_ok=True)
EX = dict(Audit_ID='2027-7', Year='2027', Scheduled_Month='January', Entity_Site='Example Site',
          Previous_Audit_IDs='None', Previous_Audit_Titles='None', Control_ID='A.5.6',
          Control_Name='Contact with special interest groups', Theme='Organisational')

def build(example, path):
    if os.path.exists(path):
        sys.exit('exists: '+path)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    for m in ('left_margin','right_margin'): setattr(sec, m, Cm(2.2))
    sec.top_margin = sec.bottom_margin = Cm(2.0)
    st = doc.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(11)
    st.element.rPr.rFonts.set(qn('w:eastAsia'),'Calibri')
    st.paragraph_format.space_after = Pt(4)
    for h,sz in (('Heading 1',16),('Heading 2',13),('Title',20)):
        s=doc.styles[h]; s.font.name='Calibri'; s.font.size=Pt(sz); s.font.bold=True; s.font.color.rgb=BLACK
        rpr=s.element.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
        if rf is None: rf=OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),'Calibri')
        for a in ('w:asciiTheme','w:hAnsiTheme','w:cstheme','w:eastAsiaTheme'):
            if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
        s.paragraph_format.space_before=Pt(12); s.paragraph_format.space_after=Pt(6)
    # footer page number (generic)
    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run('ISO/IEC 27001:2022 Internal Audit Report – Control-Based  |  Page '); r.font.size=Pt(9)
    fl = OxmlElement('w:fldSimple'); fl.set(qn('w:instr'),'PAGE')
    rr = OxmlElement('w:r'); rp=OxmlElement('w:rPr'); sz=OxmlElement('w:sz'); sz.set(qn('w:val'),'18'); rp.append(sz); rr.append(rp)
    t = OxmlElement('w:t'); t.text='1'; rr.append(t); fl.append(rr); fp._p.append(fl)

    def run(p, text, red=False, bold=False, italic=False, size=None):
        r = p.add_run(text); r.font.color.rgb = RED if red else BLACK
        r.bold=bold; r.italic=italic
        if size: r.font.size=Pt(size)
        return r
    def field(p, name, bold=False):
        if example:
            return run(p, EX[name], bold=bold)
        fs = OxmlElement('w:fldSimple'); fs.set(qn('w:instr'), f' MERGEFIELD {name} ')
        r = OxmlElement('w:r'); rpr = OxmlElement('w:rPr')
        if bold: rpr.append(OxmlElement('w:b'))
        r.append(rpr)
        t = OxmlElement('w:t'); t.text = f'«{name}»'; r.append(t); fs.append(r); p._p.append(fs)
    def rich(p, parts):
        # parts: str (black), ('r',txt) red, ('b',txt) bold, ('f',name) field, ('fb',name)
        for x in parts:
            if isinstance(x,str): run(p,x)
            elif x[0]=='r': run(p,x[1],red=True)
            elif x[0]=='b': run(p,x[1],bold=True)
            elif x[0]=='ri': run(p,x[1],red=True,italic=True)
            elif x[0]=='f': field(p,x[1])
            elif x[0]=='fb': field(p,x[1],bold=True)
    def para(parts, style=None, after=None):
        p = doc.add_paragraph(style=style); rich(p, parts)
        if after is not None: p.paragraph_format.space_after=Pt(after)
        return p
    def bullet(parts):
        p = doc.add_paragraph(style='List Bullet'); rich(p, parts); p.paragraph_format.space_after=Pt(2); return p
    def fix_grid(t, widths):
        tbl=t._tbl; grid=tbl.tblGrid
        for g in list(grid): grid.remove(g)
        for w in widths:
            gc=OxmlElement('w:gridCol'); gc.set(qn('w:w'), str(int(w*567))); grid.append(gc)
        tblPr=tbl.tblPr; lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
    def shade(cell, hexcol):
        tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
        sh.set(qn('w:val'),'clear'); sh.set(qn('w:color'),'auto'); sh.set(qn('w:fill'),hexcol); tcPr.append(sh)
    def cellset(cell, parts, bold_label=False):
        cell.paragraphs[0].text=''
        if not isinstance(parts, list): parts=[parts]
        lines=[[]]
        for x in parts:
            if x=='\n': lines.append([])
            else: lines[-1].append(x)
        for i,ln in enumerate(lines):
            p = cell.paragraphs[0] if i==0 else cell.add_paragraph()
            p.paragraph_format.space_after=Pt(2)
            if bold_label: ln=[('b',x) if isinstance(x,str) else x for x in ln]
            rich(p, ln)
    def table(rows, widths, label_col=True, header=False, keep=True):
        t = doc.add_table(rows=len(rows), cols=len(widths)); t.style='Table Grid'
        t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
        for i,row in enumerate(rows):
            cells = t.rows[i].cells
            if len(row)==1 and len(widths)>1:
                m = cells[0].merge(cells[-1]); cellset(m, row[0], bold_label=header and i==0); continue
            for j,val in enumerate(row):
                cellset(cells[j], val, bold_label=(label_col and j==0) or (header and i==0))
                if header and i==0: shade(cells[j],'D9D9D9')
        fix_grid(t, widths)
        for row in t.rows:
            trPr=row._tr.get_or_add_trPr(); cs=OxmlElement('w:cantSplit'); trPr.append(cs)
            for j,c in enumerate(row.cells):
                if j < len(widths): c.width = Cm(widths[j])
                for p in c.paragraphs:
                    if keep: p.paragraph_format.keep_with_next=True
        doc.add_paragraph().paragraph_format.space_after=Pt(0)
        return t

    # 1 Title
    p = doc.add_paragraph(style='Title'); run(p,'ISO/IEC 27001:2022 Internal Audit Report – Control-Based', bold=True, size=18)
    p.paragraph_format.space_after=Pt(4)
    pPr=p._p.get_or_add_pPr()
    for b in pPr.findall(qn('w:pBdr')): pPr.remove(b)
    p = para([]); run(p,'Anything RED must be updated or deleted before sending to auditees', red=True, bold=True)

    # 2 header table
    NJ = ('r','Name, job title')
    table([
        ['Audit ID', [('f','Audit_ID')]],
        ['Control', [('f','Control_ID'),' ',('f','Control_Name')]],
        ['Theme', [('f','Theme')]],
        ['Entity / Site', [('f','Entity_Site')]],
        ['Planned month', [('f','Scheduled_Month'),' ',('f','Year')]],
        ['Date', [('r','DD/MM/YYYY')]],
        ['Previous audit(s)', [('f','Previous_Audit_IDs'),' – ',('f','Previous_Audit_Titles')]],
        ['Auditors', [NJ,'\n',NJ]],
        ['Auditees', [NJ]],
        ['Other Roles', [('r','Name, job title (delete if not necessary)')]],
    ], [4.5, 12.1])

    # 3 Scope
    doc.add_heading('Audit Scope and Criteria', level=1)
    para(['This audit assessed whether control ',('f','Control_ID'),' ',('f','Control_Name'),
          ' is designed and operating effectively at ',('f','Entity_Site'),', against ISO/IEC 27001:2022.'])
    para([('b','Audit Criteria:')], after=2)
    bullet(['Control ',('f','Control_ID'),' requirement and the policy/procedure that implements it'])
    bullet(['Selected questions asked and evidence requested by the auditors'])
    bullet(['Is the control designed appropriately and operating effectively?'])
    bullet(['Is there evidence of continual improvement?'])
    bullet(['Is the control monitored and measured (KPIs, trend analysis)?'])
    bullet(['Significant changes in place/required since the last audit (',('f','Previous_Audit_IDs'),')'])
    para([], after=0)
    para(['See ',('b','Appendix – Scope of Audit')], after=2)
    para(['See ',('b','Appendix – Evidence reviewed')])
    para([('r','This audit was held over [number] [face-to-face/MS Teams/phone call/other] session(s) [include dates/time periods if completed in multiple sessions]')])

    # 4 Exec summary
    doc.add_heading('Executive Summary', level=1)
    para([('r','High level overview (a paragraph or two) of the audit outcomes, notable areas covered, how many Non-Conformities and Opportunities for improvement were identified and any outstanding audit trails. It should be no longer than a couple of sentences with the intended audience being auditees and Department Heads.')])

    # 5 outcomes
    doc.add_heading('Audit outcomes', level=1)
    para([('b','Outstanding actions from previous audits:')], after=2)
    bullet([('r','Review open findings from '),('f','Previous_Audit_IDs'),('r',' and list any not yet closed')])
    para([], after=0)
    para([('b','There was '),('r','X'),('b',' Minor N/C(s) raised during this audit:')], after=2)
    bullet([('r','[Summary of N/C 1]')])
    para([], after=0)
    para([('b','There was '),('r','X'),('b',' Opportunities for improvement (OFI) raised during this audit:')], after=2)
    bullet([('r','[Summary of OFI 1]')])
    para([], after=0)
    para([('b','Outstanding audit trail(s):')], after=2)
    para([('r',"Any topics/additional controls that were not on plan, you didn't cover in detail or could be a finding for another team/department which should spin off into another audit.")])

    # 6 Findings
    doc.add_heading('Findings', level=1)
    doc.add_heading('Non-conformities', level=2)
    table([
        [[('r','[Minor/Major]'),('b',' N/C 1')], [('r','[Finding title]')]],
        ['Statement of Non-conformance', [('r','[Minor/Major]'),' Non-conformity: ',('r','statement of the NC'),'\n',
            ('b','Major'),' - High risk. A systemic failure in meeting ISO requirements that questions the ability of your organisation to achieve its intended results.','\n',
            ('b','Minor'),' - Low risk. A mistake or partial process fulfilment that does not significantly affect the capability of the management system.']],
        ['Requirement', ['Clause/Control(s): ',('f','Control_ID')]],
        ['Objective Evidence', [('r','Additional detail of NC')]],
        ['Root Cause', [('r','[Root cause]')]],
        ['Correction', [('r','Quick fix if possible/relevant')]],
        ['Corrective Action', [('r','Action to address the root cause')]],
        ['Corrective Action Owner', [NJ]],
        [[('b','Corrective Action Plan by: '),('r','Date within 30 days of report'),'\n',
          ('b','Target Completion: '),'Correction closed within 1 month. Major Corrective Action - close within 3 months. Minor Corrective Action - close within 6 months.']],
    ], [4.5, 12.1])
    para([('ri','Copy the table above for each additional N/C (N/C 2, N/C 3…). Delete if no N/Cs were raised.')])

    doc.add_heading('Opportunities for improvement', level=2)
    table([
        [[('b','OFI 1')], [('r','[Finding title]')]],
        ['Requirement', ['Clause/Control(s): ',('f','Control_ID')]],
        ['Finding Detail', [('r','Brief description of OFI')]],
        ['Correction/Corrective Action', [('r','[Recommended action]')]],
        ['Action Owner', [NJ]],
        [[('b','Target Completion: '),'6 months. If not resolved within 1 year, we need a statement of deadline amendment or agree not to proceed.']],
    ], [4.5, 12.1])
    para([('ri','Copy the table above for each additional OFI (OFI 2, OFI 3…). Delete if no OFIs were raised.')])

    # 7 Appendix scope
    doc.add_page_break()
    doc.add_heading('Appendix – Scope of Audit', level=1)
    para(['The table below shows the ISO controls that were audited and the colours depict the conformity of the control:'])
    key = doc.add_table(rows=1, cols=5); key.style='Table Grid'; key.alignment=WD_TABLE_ALIGNMENT.CENTER; key.autofit=False
    for c,(txt,col) in zip(key.rows[0].cells, [('Control meets the requirements','00B050'),('Observation/OFI identified','FFFF00'),
            ('Minor NC identified','FFC000'),('Major NC identified','FF0000'),('Outstanding audit trail','7030A0')]):
        cellset(c,[('b',txt)]); shade(c,col); c.width=Cm(3.32)
        c.paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
        r=c.paragraphs[0].runs[0]; r.font.size=Pt(9)
        r.font.color.rgb = RGBColor(255,255,255) if col in ('FF0000','7030A0') else BLACK
    fix_grid(key,[3.32]*5)
    doc.add_paragraph().paragraph_format.space_after=Pt(0)
    table([
        ['ISO 27001 Control/Clause','27002:2022 control identifier','Theme','Conformity'],
        [[('f','Control_Name')],[('f','Control_ID')],[('f','Theme')],''],
        ['','','',''],
        ['','','',''],
    ], [6.6,3.6,3.6,2.8], label_col=False, header=True)
    para([('r','Add rows only if this audit samples related controls')])

    # 8 evidence
    doc.add_heading('Appendix – Evidence reviewed', level=1)
    table([['Ref','Evidence','Provided by','Date']]+[['','','','']]*3, [1.6,8.6,3.8,2.6], label_col=False, header=True)

    # 9 how to use box
    if True:
        t = doc.add_table(rows=1, cols=1); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
        c = t.rows[0].cells[0]; c.width=Cm(16.6); shade(c,'FDE9E9')
        tcPr=c._tc.get_or_add_tcPr(); b=OxmlElement('w:tcBorders')
        for side in ('top','left','bottom','right'):
            e=OxmlElement(f'w:{side}'); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'12'); e.set(qn('w:color'),'C00000'); b.append(e)
        tcPr.append(b)
        p=c.paragraphs[0]; run(p,'How to use (delete before sending)',red=True,bold=True)
        steps=['In Word, go to Mailings > Select Recipients > Use an Existing List, choose the plan workbook and select the Audit Schedule tab.',
               'Use Edit Recipient List to filter by Year or Audit ID so only the audits needed are created.',
               'Finish & Merge > Edit Individual Documents creates one draft per Audit ID row (one control each).',
               'Save each draft, then complete or delete all RED text before sending to auditees.']
        for i,s in enumerate(steps,1):
            q=c.add_paragraph(); q.paragraph_format.space_after=Pt(2); run(q,f'{i}. {s}',red=True)
        if example:
            q=c.add_paragraph(); run(q,'(This EXAMPLE copy has fields pre-filled with sample row 2027-7 for preview only.)',red=True,italic=True)
    doc.save(path); print('saved',path)

build(False, OUT+'Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx')
build(True, OUT+'Control_Based_Audit_Template_EXAMPLE_2027-7.docx')
