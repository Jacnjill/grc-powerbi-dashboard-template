#!/usr/bin/env python3
"""Generate the fictional Internal Audit Planner sample workbook, location matrix, CSVs and Word templates.

All rows are flagged "Fictional sample". Nothing in this file is live evidence
or a real organisation. Re-run from the repository root:

    python3 scripts/generate_internal_audit_plan.py
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.properties import CalcProperties
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "sample-data" / "internal-audit-planner"
OUT_XLSX = OUT_DIR / "Internal_Audit_Plan_SAMPLE.xlsx"
OUT_REPORT = OUT_DIR / "Internal_Audit_Report_TEMPLATE.docx"
OUT_PROCESS = OUT_DIR / "Internal_Audit_Process_TEMPLATE.docx"
OUT_MATRIX_XLSX = OUT_DIR / "Clause_Control_Location_Matrix_SAMPLE.xlsx"
OUT_MATRIX_CSV = OUT_DIR / "location_matrix.csv"
MATRIX_PREVIEW = (
    ROOT / "docs" / "internal-audit-planner" / "includes" / "location-matrix-preview.md"
)
DATA_FLAG = "Fictional sample"

NAVY = "1B365D"
NAVY_RGB = RGBColor(0x1B, 0x36, 0x5D)
HEADER_FONT = Font(name="Calibri", bold=True, color="FFFFFF")
HEADER_FILL = PatternFill("solid", fgColor=NAVY)
BODY_FONT = Font(name="Calibri", size=11, color="3D4F61")
THIN = Border(
    left=Side(style="thin", color="D0D5DA"),
    right=Side(style="thin", color="D0D5DA"),
    top=Side(style="thin", color="D0D5DA"),
    bottom=Side(style="thin", color="D0D5DA"),
)
WRAP = Alignment(vertical="center", wrap_text=True)
LEFT = Alignment(vertical="center", horizontal="left", wrap_text=True)
CENTRE = Alignment(vertical="center", horizontal="center")
HIGH_FILL = PatternFill("solid", fgColor="F4C7C3")
MEDIUM_FILL = PatternFill("solid", fgColor="FCE8B2")
STANDARD_FILL = PatternFill("solid", fgColor="C8E6C9")
X_FILL = PatternFill("solid", fgColor="1B365D")
X_FONT = Font(name="Calibri", size=11, color="FFFFFF", bold=True)

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"]
STATUS_PLANNED = "Planned"
STATUS_LATER = "Scheduled in later year"
STATUS_VALUES = "Planned,In progress,Complete,Deferred,Cancelled,Scheduled in later year"

# Operation: Central = tested once at HQ (UK); Local = tested at every entity
# in the same month (remote where possible); Physical = tested on site during
# the planned visit months.
CENTRAL = "Central"
LOCAL = "Local"
PHYSICAL = "Physical"

LOCATIONS = ["HQ (UK)", "Entity FR", "Entity DE", "Entity ES"]
NA_CENTRAL = "N/A – central (HQ)"
NA_FILL = PatternFill("solid", fgColor="E6E8EB")
NA_FONT = Font(name="Calibri", size=9, italic=True, color="5B6770")
MATRIX_FONT = Font(name="Calibri", size=9, color="3D4F61")
MATRIX_HEADER_ALIGN = Alignment(
    textRotation=90, horizontal="center", vertical="bottom", wrap_text=True
)
# Physical fieldwork month by entity in the sample visit calendar.
# High-tier physical controls also have an HQ (UK) follow-up in March.
PHYSICAL_MONTHS_BY_LOCATION = {
    "HQ (UK)": ["Sep"],
    "Entity FR": ["Apr"],
    "Entity ES": ["May"],
    "Entity DE": ["Jun"],
}

# First-year months for Standard-tier rows that are not in 2027. Later years
# reuse the 2027 month where one exists. Local work stays out of July and August.
STANDARD_LATER_MONTH = {
    "A.5.1": "Jul",
    "A.5.3": "Jul",
    "A.5.5": "Aug",
    "A.5.6": "Jul",
    "A.5.28": "Aug",
    "A.6.1": "Sep",
    "A.6.6": "Sep",
    "A.8.17": "Aug",
    "A.8.18": "Jul",
    "A.8.23": "Aug",
    "A.8.27": "Jul",
    "A.8.30": "Aug",
    "A.8.31": "Aug",
    "A.8.33": "Jul",
    "A.8.34": "Aug",
}

# Original planning summaries for the Full header. These are concise paraphrases
# written for this template; they are not extracts from ISO/IEC 27001 and are
# not a substitute for the standard.
HEADER_SUMMARIES: dict[str, str] = {
    '4.1': 'Identify the internal and external issues that shape the ISMS and can affect whether it achieves its aims.',
    '4.2': 'Identify interested parties and the information-security needs or expectations they place on the organisation.',
    '4.3': 'Set and document the boundaries of the ISMS, so it is clear what is in scope and what is not.',
    '4.4': 'Establish, run, maintain and improve an information security management system, including the processes it needs.',
    '5.1': 'Top management must lead the ISMS, stand behind its direction, and make sure duties and resources are in place.',
    '5.2': 'Issue an information-security policy that fits the organisation’s purpose and sets direction for its objectives.',
    '5.3': 'Assign and communicate ISMS roles, responsibilities and authorities, including who reports on how the system is performing.',
    '6.1': 'Assess information-security risks and opportunities, and plan the treatments and other actions needed to address them.',
    '6.2': 'Set measurable information-security objectives and plan how they will be delivered, measured and resourced.',
    '6.3': 'Plan changes to the ISMS so that they are introduced in a controlled way.',
    '7.1': 'Provide the people, tools and other resources needed to establish, run, maintain and improve the ISMS.',
    '7.2': 'Make sure anyone doing ISMS work is competent for the role, and keep evidence of that competence.',
    '7.3': 'Make people aware of the policy, their part in the ISMS, and what happens if requirements are not met.',
    '7.4': 'Decide what will be communicated about the ISMS, to whom, when and how, and carry that out.',
    '7.5': 'Control the documented information the ISMS requires, including how it is created, updated, stored and protected.',
    '8.1': 'Plan, implement and control the operational processes needed to meet ISMS requirements and the actions already planned.',
    '8.2': 'Re-run information-security risk assessments at planned intervals and whenever significant change occurs.',
    '8.3': 'Put the risk-treatment plan into practice and keep a current statement of which Annex A controls apply.',
    '9.1': 'Monitor, measure, analyse and evaluate how the ISMS and its controls are performing.',
    '9.2': 'Plan and carry out internal audits to check that the ISMS meets both the standard and the organisation’s own rules, and that it is working in practice.',
    '9.3': 'Top management periodically reviews the ISMS to confirm it still fits the organisation and is working as intended.',
    '10.1': 'Use performance results, audits and reviews to keep improving the ISMS.',
    '10.2': 'When something does not conform, contain it, correct it, deal with the effects, and act to reduce the chance it happens again.',
    'A.5.1': 'Write, approve and circulate information-security policies, and review them when the organisation or its risks change.',
    'A.5.2': 'Define and allocate information-security roles and responsibilities, and keep that allocation current and understood.',
    'A.5.3': 'Separate conflicting duties and areas of responsibility so that fraud or error is harder to conceal.',
    'A.5.4': 'Require managers to hold their teams to the organisation’s information-security policies and procedures.',
    'A.5.5': 'Maintain suitable contacts with relevant authorities, such as regulators or law-enforcement bodies.',
    'A.5.6': 'Maintain contacts with specialist security groups or professional forums that can offer advice and early warning.',
    'A.5.7': 'Collect and analyse information about threats, and use it to guide defences and risk decisions.',
    'A.5.8': 'Build information-security requirements into projects from the outset, and keep them in view through delivery.',
    'A.5.9': 'Keep an inventory of information and related assets, and assign an owner to each.',
    'A.5.10': 'Set and communicate acceptable-use rules for information and the assets used to process it.',
    'A.5.11': 'Make sure personnel and other parties return or transfer assets when a role, contract or agreement ends.',
    'A.5.12': 'Classify information according to its sensitivity and value, using the organisation’s classification scheme.',
    'A.5.13': 'Label information so that anyone handling it can see how it has been classified.',
    'A.5.14': 'Protect information when it is transferred inside the organisation or to an outside party.',
    'A.5.15': 'Set and apply rules for who may access information and other assets, covering logical and physical access.',
    'A.5.16': 'Manage identities through their life cycle, including when they are created, changed and removed.',
    'A.5.17': 'Control how authentication secrets — such as passwords, tokens or keys — are issued, stored and changed.',
    'A.5.18': 'Provision, review, adjust and remove access rights so they stay aligned with people’s current roles.',
    'A.5.19': 'Identify and manage information-security risks that arise from relationships with suppliers.',
    'A.5.20': 'Include the relevant information-security requirements in agreements with suppliers.',
    'A.5.21': 'Manage information-security risk in the ICT supply chain, including suppliers of those suppliers where this matters.',
    'A.5.22': 'Monitor, review and manage changes to supplier services so that agreed security levels are maintained.',
    'A.5.23': 'Set security requirements for the use of cloud services, and manage those services throughout the relationship.',
    'A.5.24': 'Plan and prepare for information-security incidents, including roles, processes and communications.',
    'A.5.25': 'Assess security-relevant events and decide which of them should be treated as incidents.',
    'A.5.26': 'Respond to confirmed information-security incidents according to documented procedures.',
    'A.5.27': 'Take lessons from incidents and use them to strengthen controls and reduce the chance of a repeat.',
    'A.5.28': 'Identify, collect and preserve evidence that may be needed after an incident or for an investigation.',
    'A.5.29': 'Keep information security at an agreed level during disruption, as part of wider continuity arrangements.',
    'A.5.30': 'Make sure ICT can be recovered to the level the business needs, and test that this readiness works.',
    'A.5.31': 'Identify and meet legal, regulatory and contractual obligations that apply to information security.',
    'A.5.32': 'Protect the organisation’s intellectual property and respect the intellectual-property rights of others.',
    'A.5.33': 'Protect records from loss, falsification, unauthorised access and unauthorised release for as long as they are needed.',
    'A.5.34': 'Protect personally identifiable information in line with privacy law and the organisation’s own commitments.',
    'A.5.35': 'Have information security independently reviewed at planned intervals, or after a significant change.',
    'A.5.36': 'Check regularly that information-security policies, rules and standards are being followed in practice.',
    'A.5.37': 'Document operating procedures for activities that need to be carried out in a consistent, secure way.',
    'A.6.1': 'Screen people before they are given access, to a depth that matches the role and the associated risk.',
    'A.6.2': 'Include information-security responsibilities in terms and conditions of employment or engagement.',
    'A.6.3': 'Provide awareness, education and training so that people can fulfil their information-security duties.',
    'A.6.4': 'Apply a disciplinary process to information-security breaches, and make people aware that it exists.',
    'A.6.5': 'When someone leaves or changes role, withdraw access and make any remaining duties clear.',
    'A.6.6': 'Use confidentiality or non-disclosure agreements where people have access to sensitive information.',
    'A.6.7': 'Set and apply security measures for remote working, including the environments people work from.',
    'A.6.8': 'Provide a way for people to report information-security events, and make sure they know how to use it.',
    'A.7.1': 'Use physical perimeters to protect areas that contain information and related assets.',
    'A.7.2': 'Control entry to sites and secure areas so that only authorised people and escorted visitors are admitted.',
    'A.7.3': 'Secure offices, rooms and facilities in line with the sensitivity of the information and assets they hold.',
    'A.7.4': 'Monitor physical security — for example with alarms, patrols or cameras — so unauthorised access can be detected.',
    'A.7.5': 'Protect premises and equipment against physical and environmental hazards such as fire, flood and extreme weather.',
    'A.7.6': 'Set rules for working in secure areas so that people and activities there do not put information at risk.',
    'A.7.7': 'Require a clear desk and a clear screen so that information is not left visible or unattended.',
    'A.7.8': 'Place and protect equipment so it is not easy to tamper with, steal, or expose to environmental harm.',
    'A.7.9': 'Protect assets that are used or taken off-site, including during travel and remote work.',
    'A.7.10': 'Manage storage media through its life cycle, including use, transport, reuse and disposal.',
    'A.7.11': 'Protect supporting utilities such as power, cooling and telecommunications against failure or tampering.',
    'A.7.12': 'Protect power and network cabling from interception, interference or damage.',
    'A.7.13': 'Maintain equipment so it remains available and in a secure state, using authorised maintenance arrangements.',
    'A.7.14': 'Sanitize or securely destroy equipment and storage before reuse or disposal, so information cannot be recovered.',
    'A.8.1': 'Protect user endpoint devices — such as laptops and mobiles — and the information they hold or access.',
    'A.8.2': 'Restrict and review privileged access rights so that powerful accounts are limited and accountable.',
    'A.8.3': 'Restrict access to information and other assets in line with the organisation’s access policy.',
    'A.8.4': 'Control access to source code and related development tools, and record who has it.',
    'A.8.5': 'Authenticate users and other entities securely, adding further factors where the risk justifies it.',
    'A.8.6': 'Monitor and manage capacity so that shortages do not undermine performance or security.',
    'A.8.7': 'Prevent, detect and recover from malware, and keep those measures up to date.',
    'A.8.8': 'Identify, evaluate and treat technical vulnerabilities in a timely way.',
    'A.8.9': 'Establish, record, apply and monitor security configurations for hardware, software and services.',
    'A.8.10': 'Delete information when it is no longer required, using a method that prevents recovery where needed.',
    'A.8.11': 'Use masking or similar techniques to limit exposure of sensitive data, especially outside production use.',
    'A.8.12': 'Detect and prevent unauthorised disclosure or extraction of information across systems and channels.',
    'A.8.13': 'Take backups of information, software and systems, and test that they can be restored.',
    'A.8.14': 'Build enough redundancy into processing facilities to meet the organisation’s availability needs.',
    'A.8.15': 'Produce, protect and review logs of activities, exceptions, faults and other relevant events.',
    'A.8.16': 'Monitor networks, systems and applications for unusual or unauthorised activity, and respond to what is found.',
    'A.8.17': 'Keep clocks on relevant systems in sync so that logs and other records can be correlated.',
    'A.8.18': 'Restrict and control utility programs that can override ordinary system or application controls.',
    'A.8.19': 'Control the installation of software on operational systems, and limit who is allowed to do it.',
    'A.8.20': 'Protect networks and network devices, and safeguard information as it travels across them.',
    'A.8.21': 'Set and apply security mechanisms and service levels for network services, whether run in-house or by a supplier.',
    'A.8.22': 'Segregate groups of services, users and systems on the network where doing so reduces risk.',
    'A.8.23': 'Manage access to external websites — for example by filtering — to reduce exposure to harmful content.',
    'A.8.24': 'Use cryptography to protect confidentiality, integrity or authenticity, with agreed arrangements for managing keys.',
    'A.8.25': 'Apply a secure development life cycle, so security activities are built into each stage of development.',
    'A.8.26': 'Specify security requirements when applications are developed or acquired, and check that those requirements are met.',
    'A.8.27': 'Establish and apply principles for secure architecture and system engineering, and use them in design decisions.',
    'A.8.28': 'Apply secure coding practices, and check that they are followed.',
    'A.8.29': 'Test security during development and before acceptance, and keep a record of the results.',
    'A.8.30': 'Direct, monitor and review information security when development work is outsourced to a supplier.',
    'A.8.31': 'Separate development, test and production environments, and control how changes and data move between them.',
    'A.8.32': 'Manage changes to information-processing facilities and systems in a controlled, recorded way.',
    'A.8.33': 'Select, protect and control test information so that production data is not exposed inappropriately.',
    'A.8.34': 'Plan and protect audit testing so that operational systems and the evidence gathered are not compromised.',
}


def short_header(row: dict) -> str:
    return f"{row['Control ID']} {row['Control / clause name']}"


def full_description(row: dict) -> str:
    cid = row["Control ID"]
    if cid not in HEADER_SUMMARIES:
        raise SystemExit(f"Missing HEADER_SUMMARIES entry for {cid}")
    return f"{HEADER_SUMMARIES[cid]} ({row['Theme']}; {row['Operation']}.)"


def full_header(row: dict) -> str:
    return f"{row['Control ID']} — {full_description(row)}"


# ISO/IEC 27001:2022 clauses (4.1-10.2) and Annex A controls (A.5.1-A.8.34).
# operation is a planning assumption for the sample, not a live Statement of Applicability.
CATALOGUE: list[tuple[str, str, str, str]] = [
    ("4.1", "Understanding the organisation and its context", "Clause", CENTRAL),
    ("4.2", "Understanding the needs and expectations of interested parties", "Clause", CENTRAL),
    ("4.3", "Determining the scope of the ISMS", "Clause", CENTRAL),
    ("4.4", "Information security management system", "Clause", CENTRAL),
    ("5.1", "Leadership and commitment", "Clause", CENTRAL),
    ("5.2", "Policy", "Clause", CENTRAL),
    ("5.3", "Organisational roles, responsibilities and authorities", "Clause", CENTRAL),
    ("6.1", "Actions to address risks and opportunities", "Clause", CENTRAL),
    ("6.2", "Information security objectives and planning to achieve them", "Clause", CENTRAL),
    ("6.3", "Planning of changes", "Clause", CENTRAL),
    ("7.1", "Resources", "Clause", CENTRAL),
    ("7.2", "Competence", "Clause", CENTRAL),
    ("7.3", "Awareness", "Clause", CENTRAL),
    ("7.4", "Communication", "Clause", CENTRAL),
    ("7.5", "Documented information", "Clause", CENTRAL),
    ("8.1", "Operational planning and control", "Clause", CENTRAL),
    ("8.2", "Information security risk assessment", "Clause", CENTRAL),
    ("8.3", "Information security risk treatment", "Clause", CENTRAL),
    ("9.1", "Monitoring, measurement, analysis and evaluation", "Clause", CENTRAL),
    ("9.2", "Internal audit", "Clause", CENTRAL),
    ("9.3", "Management review", "Clause", CENTRAL),
    ("10.1", "Continual improvement", "Clause", CENTRAL),
    ("10.2", "Nonconformity and corrective action", "Clause", CENTRAL),
    ("A.5.1", "Policies for information security", "Organisational", CENTRAL),
    ("A.5.2", "Information security roles and responsibilities", "Organisational", CENTRAL),
    ("A.5.3", "Segregation of duties", "Organisational", CENTRAL),
    ("A.5.4", "Management responsibilities", "Organisational", CENTRAL),
    ("A.5.5", "Contact with authorities", "Organisational", CENTRAL),
    ("A.5.6", "Contact with special interest groups", "Organisational", CENTRAL),
    ("A.5.7", "Threat intelligence", "Organisational", CENTRAL),
    ("A.5.8", "Information security in project management", "Organisational", CENTRAL),
    ("A.5.9", "Inventory of information and other associated assets", "Organisational", LOCAL),
    ("A.5.10", "Acceptable use of information and other associated assets", "Organisational", LOCAL),
    ("A.5.11", "Return of assets", "Organisational", LOCAL),
    ("A.5.12", "Classification of information", "Organisational", LOCAL),
    ("A.5.13", "Labelling of information", "Organisational", LOCAL),
    ("A.5.14", "Information transfer", "Organisational", CENTRAL),
    ("A.5.15", "Access control", "Organisational", LOCAL),
    ("A.5.16", "Identity management", "Organisational", LOCAL),
    ("A.5.17", "Authentication information", "Organisational", LOCAL),
    ("A.5.18", "Access rights", "Organisational", LOCAL),
    ("A.5.19", "Information security in supplier relationships", "Organisational", LOCAL),
    ("A.5.20", "Addressing information security within supplier agreements", "Organisational", LOCAL),
    ("A.5.21", "Managing information security in the ICT supply chain", "Organisational", LOCAL),
    ("A.5.22", "Monitoring, review and change management of supplier services", "Organisational", LOCAL),
    ("A.5.23", "Information security for use of cloud services", "Organisational", CENTRAL),
    ("A.5.24", "Information security incident management planning and preparation", "Organisational", LOCAL),
    ("A.5.25", "Assessment and decision on information security events", "Organisational", CENTRAL),
    ("A.5.26", "Response to information security incidents", "Organisational", LOCAL),
    ("A.5.27", "Learning from information security incidents", "Organisational", CENTRAL),
    ("A.5.28", "Collection of evidence", "Organisational", CENTRAL),
    ("A.5.29", "Information security during disruption", "Organisational", CENTRAL),
    ("A.5.30", "ICT readiness for business continuity", "Organisational", CENTRAL),
    ("A.5.31", "Legal, statutory, regulatory and contractual requirements", "Organisational", LOCAL),
    ("A.5.32", "Intellectual property rights", "Organisational", LOCAL),
    ("A.5.33", "Protection of records", "Organisational", LOCAL),
    ("A.5.34", "Privacy and protection of PII", "Organisational", LOCAL),
    ("A.5.35", "Independent review of information security", "Organisational", CENTRAL),
    ("A.5.36", "Compliance with policies, rules and standards for information security", "Organisational", CENTRAL),
    ("A.5.37", "Documented operating procedures", "Organisational", CENTRAL),
    ("A.6.1", "Screening", "People", LOCAL),
    ("A.6.2", "Terms and conditions of employment", "People", LOCAL),
    ("A.6.3", "Information security awareness, education and training", "People", LOCAL),
    ("A.6.4", "Disciplinary process", "People", LOCAL),
    ("A.6.5", "Responsibilities after termination or change of employment", "People", LOCAL),
    ("A.6.6", "Confidentiality or non-disclosure agreements", "People", LOCAL),
    ("A.6.7", "Remote working", "People", LOCAL),
    ("A.6.8", "Information security event reporting", "People", LOCAL),
    ("A.7.1", "Physical security perimeters", "Physical", PHYSICAL),
    ("A.7.2", "Physical entry", "Physical", PHYSICAL),
    ("A.7.3", "Securing offices, rooms and facilities", "Physical", PHYSICAL),
    ("A.7.4", "Physical security monitoring", "Physical", PHYSICAL),
    ("A.7.5", "Protecting against physical and environmental threats", "Physical", PHYSICAL),
    ("A.7.6", "Working in secure areas", "Physical", PHYSICAL),
    ("A.7.7", "Clear desk and clear screen", "Physical", PHYSICAL),
    ("A.7.8", "Equipment siting and protection", "Physical", PHYSICAL),
    ("A.7.9", "Security of assets off-premises", "Physical", PHYSICAL),
    ("A.7.10", "Storage media", "Physical", PHYSICAL),
    ("A.7.11", "Supporting utilities", "Physical", PHYSICAL),
    ("A.7.12", "Cabling security", "Physical", PHYSICAL),
    ("A.7.13", "Equipment maintenance", "Physical", PHYSICAL),
    ("A.7.14", "Secure disposal or re-use of equipment", "Physical", PHYSICAL),
    ("A.8.1", "User endpoint devices", "Technological", LOCAL),
    ("A.8.2", "Privileged access rights", "Technological", CENTRAL),
    ("A.8.3", "Information access restriction", "Technological", CENTRAL),
    ("A.8.4", "Access to source code", "Technological", CENTRAL),
    ("A.8.5", "Secure authentication", "Technological", CENTRAL),
    ("A.8.6", "Capacity management", "Technological", CENTRAL),
    ("A.8.7", "Protection against malware", "Technological", CENTRAL),
    ("A.8.8", "Management of technical vulnerabilities", "Technological", CENTRAL),
    ("A.8.9", "Configuration management", "Technological", LOCAL),
    ("A.8.10", "Information deletion", "Technological", LOCAL),
    ("A.8.11", "Data masking", "Technological", LOCAL),
    ("A.8.12", "Data leakage prevention", "Technological", LOCAL),
    ("A.8.13", "Information backup", "Technological", CENTRAL),
    ("A.8.14", "Redundancy of information processing facilities", "Technological", CENTRAL),
    ("A.8.15", "Logging", "Technological", CENTRAL),
    ("A.8.16", "Monitoring activities", "Technological", CENTRAL),
    ("A.8.17", "Clock synchronisation", "Technological", CENTRAL),
    ("A.8.18", "Use of privileged utility programs", "Technological", CENTRAL),
    ("A.8.19", "Installation of software on operational systems", "Technological", CENTRAL),
    ("A.8.20", "Networks security", "Technological", LOCAL),
    ("A.8.21", "Security of network services", "Technological", CENTRAL),
    ("A.8.22", "Segregation of networks", "Technological", CENTRAL),
    ("A.8.23", "Web filtering", "Technological", CENTRAL),
    ("A.8.24", "Use of cryptography", "Technological", CENTRAL),
    ("A.8.25", "Secure development life cycle", "Technological", CENTRAL),
    ("A.8.26", "Application security requirements", "Technological", CENTRAL),
    ("A.8.27", "Secure system architecture and engineering principles", "Technological", CENTRAL),
    ("A.8.28", "Secure coding", "Technological", CENTRAL),
    ("A.8.29", "Security testing in development and acceptance", "Technological", CENTRAL),
    ("A.8.30", "Outsourced development", "Technological", CENTRAL),
    ("A.8.31", "Separation of development, test and production environments", "Technological", CENTRAL),
    ("A.8.32", "Change management", "Technological", CENTRAL),
    ("A.8.33", "Test information", "Technological", CENTRAL),
    ("A.8.34", "Protection of information systems during audit testing", "Technological", CENTRAL),
]

# Fictional sample drivers for Example Org. Codes such as F-001 are sample
# finding identifiers, not live references. The highest tier on a control wins.
DRIVERS: dict[str, list[tuple[str, str]]] = {
    "5.3": [("high", "Open minor NC F-018: role matrix not updated after a reorganisation.")],
    "6.1": [("high", "2025 planning audit report was never issued (sample gap F-006).")],
    "6.2": [("high", "Covered by the unissued 2025 planning report (F-006); objectives not re-tested.")],
    "6.3": [("high", "Covered by the unissued 2025 planning report (F-006); change-planning not re-tested.")],
    "7.3": [("high", "Awareness audit scheduled in 2026 was deferred and not re-booked (F-011).")],
    "9.2": [("high", "Previous internal audit of the programme ran late; place 9.2 first in the year.")],
    "10.1": [("high", "Several findings (F-025, F-028) were closed pending re-test next cycle.")],
    "10.2": [("high", "Open CAPA ageing: two minor NCs already past their six-month target (F-018, F-021).")],
    "A.5.9": [("high", "Asset inventory audit deferred in 2026 during a platform migration (F-004).")],
    "A.5.10": [("high", "Linked to the deferred asset inventory audit (F-004); acceptable-use exceptions unreviewed.")],
    "A.5.11": [("high", "Linked to the deferred asset inventory audit (F-004); leaver return-of-asset checks incomplete.")],
    "A.5.12": [("high", "Open minor NC F-014: classification not applied to a shared workspace in Entity ES.")],
    "A.5.13": [("high", "Outstanding audit trail F-017: labelling standard not rolled out in Entity FR.")],
    "A.5.15": [("high", "Outstanding audit trail F-030: joiner access profiles still provisioned from a legacy list.")],
    "A.5.16": [("high", "Outstanding audit trail F-030: identity records for contractors not complete.")],
    "A.5.18": [("high", "Open minor NC F-032: access for a leaver in Entity DE remained active for 11 days.")],
    "A.5.19": [("high", "Finding F-025 closed pending re-test: supplier due-diligence questionnaire not applied consistently.")],
    "A.5.20": [("high", "Outstanding audit trail F-002: two Entity FR contracts missing a right-to-audit clause.")],
    "A.5.23": [("high", "Repeat OFIs F-022 and F-023, and sample maturity rated 2 (Documented).")],
    "A.5.30": [("high", "Outstanding audit trail F-007: annual recovery test overdue since the previous cycle.")],
    "A.5.31": [("high", "Persistent OFI F-027 open more than 90 days: register of applicable requirements incomplete.")],
    "A.5.33": [("high", "Outstanding audit trail F-011: records retention not evidenced for a legal hold store.")],
    "A.5.34": [("high", "Open minor NC F-012: retention schedule not applied to a shared mailbox containing PII.")],
    "A.5.36": [("high", "Never audited in the previous cycle; no SoA exclusion recorded in the sample.")],
    "A.6.3": [("high", "Awareness audit deferred with clause 7.3 (F-011); completion rates uneven across entities.")],
    "A.7.2": [("high", "Open minor NC F-003: visitor log incomplete for two days at Entity DE.")],
    "A.7.3": [("high", "Open observation cluster F-035: secure-room door closer failed twice at HQ (UK).")],
    "A.7.4": [("high", "Open minor NC F-009: CCTV retention at HQ (UK) shorter than the stated period.")],
    "A.7.5": [("high", "Open minor NC F-036: flood sensor in an HQ comms room not included in the maintenance plan.")],
    "A.7.8": [("high", "Repeat observations F-037: cabinets left unlocked during a previous HQ walk-round.")],
    "A.7.13": [("high", "Outstanding audit trail F-016: maintenance records missing for a UPS at Entity ES.")],
    "A.8.1": [("high", "Linked to deferred asset work (F-004); endpoint inventory out of date in Entity FR.")],
    "A.8.2": [("high", "Open minor NC F-001: standing privileged accounts not reviewed in the last quarter.")],
    "A.8.8": [("high", "Open minor NC F-033: patch SLA breached for 14 high-severity items.")],
    "A.8.9": [("high", "Open minor NC F-019: configuration baselines not applied to a newly built server class.")],
    "A.8.10": [("high", "Outstanding audit trail F-011: deletion process not evidenced for a retired file share.")],
    "A.8.11": [("high", "Finding F-028 closed pending re-test: data-masking rule not applied in a lower environment.")],
    "A.8.12": [("high", "Sample maturity rated 2, with open OFI F-029 on egress monitoring coverage.")],
    "A.8.13": [("high", "Outstanding audit trail F-015: restore test evidence not retained for one critical system.")],
    "A.8.15": [("high", "Open minor NC F-021: SIEM coverage gap for a business application in Entity ES.")],
    "A.8.20": [("high", "Open observation F-034: guest wireless segmentation not verified at Entity FR.")],
    "A.8.24": [("high", "Sample maturity rated 2; OFI F-026 on key-rotation records.")],
    "4.1": [("medium", "Last tested two years ago; context register has been updated since.")],
    "4.2": [("medium", "Observation F-040: interested-party list missing one regulator contact.")],
    "4.3": [("medium", "Scope statement last tested two years ago; confirm all four entities remain in scope.")],
    "4.4": [("medium", "ISMS process map last tested two years ago.")],
    "5.1": [("medium", "Leadership evidence last sampled two years ago at HQ; local entities only partly covered.")],
    "5.2": [("medium", "Observation F-013: policy review slipped by one quarter, since completed.")],
    "7.1": [("medium", "Resourcing of the ISMS last tested two years ago.")],
    "7.2": [("medium", "Observation F-041: competence records incomplete for two new internal auditors.")],
    "7.4": [("medium", "Internal communication process last tested two years ago.")],
    "7.5": [("medium", "Repeat observations F-042 and F-043 on document version control.")],
    "8.1": [("medium", "Operational planning last tested only once in the previous cycle.")],
    "8.2": [("medium", "Risk assessment method last tested only once; treat as a core clause (annual recommended).")],
    "8.3": [("medium", "Risk treatment plan last tested only once; treat as a core clause (annual recommended).")],
    "9.1": [("medium", "Monitoring measures last tested only once; treat as a core clause (annual recommended).")],
    "9.3": [("medium", "Management review last tested only once; treat as a core clause (annual recommended).")],
    "A.5.2": [("medium", "OFI F-044: role descriptions do not yet mention the new AI acceptable-use rule.")],
    "A.5.4": [("medium", "Management responsibilities last tested only once, and only at HQ.")],
    "A.5.7": [("medium", "Threat-intelligence feed last tested only once.")],
    "A.5.8": [("medium", "OFI F-045: project security checkpoint skipped on one small change.")],
    "A.5.14": [("medium", "Information transfer last tested only once.")],
    "A.5.17": [("medium", "Observation F-046: authenticator reset process documented but not recently sampled at Entity FR.")],
    "A.5.21": [("medium", "ICT supply-chain monitoring last tested only once, at HQ.")],
    "A.5.22": [("medium", "Repeat OFIs F-047 and F-048 on supplier service-review minutes.")],
    "A.5.24": [("medium", "Incident plan last tested only once; Entity DE playbook is a year older than HQ.")],
    "A.5.25": [("medium", "Event decision log last tested only once.")],
    "A.5.26": [("medium", "Incident response last tested only once across the four entities.")],
    "A.5.27": [("medium", "Lessons-learned register last tested only once.")],
    "A.5.29": [("medium", "Security during disruption last tested only once.")],
    "A.5.32": [("medium", "IP guidance last tested only once, and only at HQ.")],
    "A.5.35": [("medium", "Independent review arrangements last tested only once.")],
    "A.5.37": [("medium", "OFI F-049: two operating procedures past their review date.")],
    "A.6.2": [("medium", "Employment terms last tested only at HQ and Entity FR.")],
    "A.6.4": [("medium", "Disciplinary process last tested only once.")],
    "A.6.5": [("medium", "Leaver responsibilities last tested only once; sample alongside access rights.")],
    "A.6.7": [("medium", "Remote-working standard last tested only once, at HQ.")],
    "A.6.8": [("medium", "Event-reporting channel last tested only once.")],
    "A.7.1": [("medium", "Perimeter controls last tested only once in the previous cycle.")],
    "A.7.6": [("medium", "Secure-area working rules last tested only once.")],
    "A.7.7": [("medium", "Clear-desk results from monthly checks to be sampled at each site visit.")],
    "A.7.9": [("medium", "Off-premises asset rules last tested only once.")],
    "A.7.10": [("medium", "Storage-media handling last tested only once.")],
    "A.7.11": [("medium", "Supporting utilities last tested only once.")],
    "A.7.14": [("medium", "Disposal records last tested only once.")],
    "A.8.3": [("medium", "Access restriction last tested only once.")],
    "A.8.4": [("medium", "Source-code access last tested only once.")],
    "A.8.5": [("medium", "OFI F-050: MFA bypass exceptions not reviewed in the last quarter.")],
    "A.8.6": [("medium", "Capacity management last tested only once.")],
    "A.8.7": [("medium", "Malware controls last tested only once.")],
    "A.8.14": [("medium", "Redundancy arrangements last tested only once.")],
    "A.8.16": [("medium", "Monitoring use-cases last tested only once.")],
    "A.8.19": [("medium", "Software installation control last tested only once.")],
    "A.8.21": [("medium", "Network service security last tested only once.")],
    "A.8.22": [("medium", "Network segregation last tested only once.")],
    "A.8.25": [("medium", "Observation F-051: secure SDLC checkpoint missed on one low-risk change.")],
    "A.8.26": [("medium", "Application security requirements last tested only once.")],
    "A.8.28": [("medium", "Secure-coding standard last tested only once.")],
    "A.8.29": [("medium", "Security testing last tested only once.")],
    "A.8.32": [("medium", "OFI F-052: emergency change records missing a post-implementation review.")],
}

# Sample maturity (1 Informal to 5 Continuously improving). Low maturity (<=2)
# is itself a High-tier driver. "Not rated" is left on some rows so the column
# is obviously a placeholder the user can overwrite.
MATURITY: dict[str, str] = {
    "5.3": "3", "6.1": "3", "6.2": "3", "6.3": "3", "7.3": "3", "9.2": "3",
    "10.1": "3", "10.2": "3", "A.5.9": "3", "A.5.10": "3", "A.5.11": "3",
    "A.5.12": "3", "A.5.13": "3", "A.5.15": "3", "A.5.16": "3", "A.5.18": "3",
    "A.5.19": "3", "A.5.20": "3", "A.5.23": "2", "A.5.30": "3", "A.5.31": "3",
    "A.5.33": "3", "A.5.34": "3", "A.5.36": "2", "A.6.3": "3", "A.7.2": "3",
    "A.7.3": "3", "A.7.4": "3", "A.7.5": "3", "A.7.8": "3", "A.7.13": "3",
    "A.8.1": "3", "A.8.2": "3", "A.8.8": "3", "A.8.9": "3", "A.8.10": "3",
    "A.8.11": "3", "A.8.12": "2", "A.8.13": "3", "A.8.15": "3", "A.8.20": "3",
    "A.8.24": "2", "4.2": "4", "5.2": "4", "7.2": "4", "7.5": "4", "A.5.2": "4",
    "A.5.8": "4", "A.5.17": "4", "A.5.22": "4", "A.5.37": "4", "A.8.5": "4",
    "A.8.25": "4", "A.8.32": "4",
}

# Forced month for non-physical 2027 work. Physical months are derived.
FORCE_MONTH: dict[str, str] = {
    "4.1": "Jan", "4.2": "Jan", "4.3": "Jan", "4.4": "Jan",
    "5.1": "Jan", "5.2": "Jan", "5.3": "Jan", "9.2": "Jan",
    "A.5.12": "Jan", "A.5.13": "Jan", "A.5.23": "Jan", "A.5.30": "Jan",
    "A.5.36": "Jan", "A.8.2": "Jan", "A.8.8": "Jan", "A.8.24": "Jan",
    "6.1": "Feb", "6.2": "Feb", "6.3": "Feb",
    "7.1": "Feb", "7.2": "Feb", "7.3": "Feb", "7.4": "Feb", "7.5": "Feb",
    "A.5.9": "Feb", "A.5.10": "Feb", "A.5.11": "Feb", "A.6.3": "Feb",
    "A.8.1": "Feb", "A.8.10": "Feb",
    "10.1": "Mar", "10.2": "Mar",
    "A.5.15": "Mar", "A.5.16": "Mar", "A.5.17": "Mar", "A.5.18": "Mar",
    "A.5.31": "Mar", "A.5.33": "Mar", "A.5.34": "Mar",
    "A.8.15": "Mar", "A.8.20": "Mar",
    "A.8.9": "Apr", "A.8.11": "Apr", "A.8.12": "Apr",
    "A.5.19": "May", "A.5.20": "May", "A.5.21": "May", "A.5.22": "May",
    "A.6.2": "Feb", "A.6.4": "Feb", "A.6.5": "Feb", "A.6.7": "Sep",
    "A.5.24": "Jun", "A.5.26": "Jun", "A.8.13": "Jun",
    "8.1": "Jul", "8.2": "Jul", "8.3": "Jul",
    "9.1": "Aug", "9.3": "Aug",
    "A.6.8": "Sep",
}

# Further 2027 placements. July and August accept Central work only.
PREFERRED_FILL_ORDER = [
    ("A.8.3", "Jul"), ("A.8.4", "Jul"), ("A.8.5", "Jul"), ("A.8.6", "Jul"),
    ("A.8.7", "Jul"), ("A.8.14", "Jul"), ("A.8.16", "Jul"), ("A.8.19", "Jul"),
    ("A.8.21", "Jul"), ("A.8.22", "Jul"),
    ("A.5.7", "Aug"), ("A.5.8", "Aug"), ("A.5.14", "Aug"), ("A.5.25", "Aug"),
    ("A.5.27", "Aug"), ("A.5.29", "Aug"), ("A.5.35", "Aug"),
    ("A.8.25", "Aug"), ("A.8.26", "Aug"), ("A.8.28", "Aug"),
    ("A.8.29", "Aug"), ("A.8.32", "Aug"),
    ("A.5.2", "Jul"), ("A.5.4", "Jul"), ("A.5.32", "Jun"), ("A.5.37", "Apr"),
]

AUDITEE_BY_PREFIX = {
    "4.": "ISMS owner",
    "5.": "ISMS owner / Leadership",
    "6.": "ISMS owner / Risk",
    "7.": "ISMS owner / Human Resources",
    "8.": "ISMS owner / Risk",
    "9.": "ISMS owner",
    "10.": "ISMS owner",
}


def auditee_for(cid: str, theme: str) -> str:
    if cid.startswith("A.6"):
        return "Human Resources (all entities)"
    if cid.startswith("A.7"):
        return "Facilities (all entities)"
    if cid in {"A.5.31", "A.5.32", "A.5.33", "A.5.34"}:
        return "Legal / Privacy (all entities)"
    if cid in {"A.5.19", "A.5.20", "A.5.21", "A.5.22"}:
        return "Procurement / Information Security"
    if cid in {"A.5.24", "A.5.25", "A.5.26", "A.5.27", "A.5.28"}:
        return "Incident management lead"
    if cid in {"A.5.29", "A.5.30"}:
        return "Business continuity lead"
    if cid.startswith("A.5.9") or cid in {"A.5.10", "A.5.11"}:
        return "IT Operations / Information Security"
    if cid.startswith("A.8"):
        if cid in {"A.8.25", "A.8.26", "A.8.27", "A.8.28", "A.8.29", "A.8.30", "A.8.31", "A.8.33"}:
            return "Software delivery lead"
        return "IT Operations / IT Security"
    for prefix, role in AUDITEE_BY_PREFIX.items():
        if cid.startswith(prefix):
            return role
    if theme == "People":
        return "Human Resources (all entities)"
    return "Information Security"


def entities_for(operation: str) -> str:
    if operation == CENTRAL:
        return "HQ (UK) (central)"
    if operation == LOCAL:
        return "HQ (UK), Entity FR, Entity DE, Entity ES"
    return "HQ (UK); Entity FR; Entity DE; Entity ES (on-site)"


def fieldwork_for(operation: str, months: list[str]) -> str:
    if operation == PHYSICAL:
        bits = []
        if "Mar" in months:
            bits.append("Mar: HQ (UK) follow-up")
        if "Apr" in months:
            bits.append("Apr: Entity FR on-site")
        if "May" in months:
            bits.append("May: Entity ES on-site")
        if "Jun" in months:
            bits.append("Jun: Entity DE on-site")
        if "Sep" in months:
            bits.append("Sep: HQ (UK) walk-rounds")
        return "; ".join(bits) if bits else "On-site at each entity"
    if operation == LOCAL:
        return "All entities, remote where possible"
    return "HQ (UK), desk-based / remote"


def planned_month_label(operation: str, months: list[str]) -> str:
    if not months:
        return "Not in 2027 (see cycle flags)"
    if operation == PHYSICAL:
        return fieldwork_for(operation, months)
    return months[0]


def tier_of(cid: str, theme: str) -> tuple[str, str, str]:
    """Return (priority label, rationale, coverage note)."""
    drivers = DRIVERS.get(cid, [])
    reasons = [r for _, r in drivers]
    maturity = MATURITY.get(cid, "")
    if maturity and maturity.isdigit() and int(maturity) <= 2:
        if not any("maturity rated 2" in r.lower() for r in reasons):
            reasons.append(f"Sample CIP maturity rated {maturity} (Documented or below).")
        level = "high"
    elif drivers:
        level = "high" if any(t == "high" for t, _ in drivers) else "medium"
    else:
        level = "standard"
        reasons.append("Sample prior cycle: conformed, no open trail, no re-test flag.")

    if level == "high":
        label = "1 - High"
    elif level == "medium":
        label = "2 - Medium"
    else:
        label = "3 - Standard"

    rationale = " ".join(reasons)
    if level == "standard":
        coverage = "Sample prior cycle: requirements met; no open finding or trail."
    elif level == "high":
        coverage = "Sample prior cycle: flagged for annual re-test (see rationale)."
    else:
        coverage = "Sample prior cycle: thin coverage or open OFI/observation (see rationale)."
    return label, rationale, coverage


def cycle_flags(cid: str, theme: str, priority: str) -> tuple[str, str]:
    """Return (2028, 2029) flags."""
    if priority.startswith("1"):
        return "Y", "Y"
    if priority.startswith("2"):
        if cid in {"8.2", "8.3", "9.1", "9.3"}:
            return "Y", "Y"
        if theme in {"Clause", "Organisational"}:
            return "", "Y"
        return "Y", ""
    digits = "".join(ch for ch in cid if ch.isdigit())
    n = int(digits) if digits else 0
    if n % 2 == 0:
        return "Y", ""
    return "", "Y"


def months_for(cid: str, operation: str, priority: str, force: dict[str, str]) -> list[str]:
    if priority.startswith("3") and cid not in force:
        return []
    if operation == PHYSICAL:
        months = ["Apr", "May", "Jun", "Sep"]
        if priority.startswith("1"):
            months = ["Mar"] + months
        return months
    month = force.get(cid)
    return [month] if month else []


def build_rows() -> list[dict]:
    force = dict(FORCE_MONTH)
    force.update({cid: month for cid, month in PREFERRED_FILL_ORDER})

    rows = []
    for cid, name, theme, operation in CATALOGUE:
        priority, rationale, coverage = tier_of(cid, theme)
        months = months_for(cid, operation, priority, force)
        in_2027 = bool(months)
        y2028, y2029 = cycle_flags(cid, theme, priority)
        maturity = MATURITY.get(cid, "Not rated")
        status = STATUS_PLANNED if in_2027 else STATUS_LATER
        row = {
            "Control ID": cid,
            "Control / clause name": name,
            "Theme": theme,
            "Operation": operation,
            "Entities in scope": entities_for(operation),
            "Priority": priority,
            "Priority rationale (sample)": rationale,
            "Sample prior coverage": coverage,
            "CIP maturity rating (sample)": maturity,
            "Planned month(s) 2027": planned_month_label(operation, months),
            "2027": "Y" if in_2027 else "",
            "2028 cycle": y2028,
            "2029 cycle": y2029,
            "Auditor": "",
            "Auditee": auditee_for(cid, theme),
            "Status": status,
            "Data flag": DATA_FLAG,
            "_months": months,
        }
        for m in MONTHS:
            row[m] = "X" if m in months else ""
        rows.append(row)

    for row in rows:
        if not (row["2027"] or row["2028 cycle"] or row["2029 cycle"]):
            raise SystemExit(f"{row['Control ID']} has no year in the cycle")
    return rows


PLAN_COLS = [
    "Control ID", "Control / clause name", "Theme", "Operation",
    "Entities in scope", "Priority", "Priority rationale (sample)",
    "Sample prior coverage", "CIP maturity rating (sample)",
    "Planned month(s) 2027", "2027", *MONTHS, "2028 cycle", "2029 cycle",
    "Auditor", "Auditee", "Status", "Data flag",
]

CAL_COLS = [
    "Month", "Control ID", "Control / clause name", "Theme", "Priority",
    "Entities / fieldwork", "Planned month(s) 2027 (all)", "Why now (short)",
    "Data flag",
]


def calendar_rows(plan: list[dict]) -> list[dict]:
    out = []
    for m in MONTHS:
        for row in plan:
            if row[m] == "X":
                field = fieldwork_for(
                    row["Operation"],
                    [m] if row["Operation"] != PHYSICAL else row["_months"],
                )
                if row["Operation"] == PHYSICAL:
                    field = fieldwork_for(PHYSICAL, [m])
                out.append({
                    "Month": f"{m} 2027",
                    "Control ID": row["Control ID"],
                    "Control / clause name": row["Control / clause name"],
                    "Theme": row["Theme"],
                    "Priority": row["Priority"],
                    "Entities / fieldwork": field,
                    "Planned month(s) 2027 (all)": row["Planned month(s) 2027"],
                    "Why now (short)": row["Priority rationale (sample)"],
                    "Data flag": DATA_FLAG,
                })
    return out


def load_summary(plan: list[dict]) -> list[list]:
    header = [
        "Month", "No. of controls", "of which High", "of which Medium",
        "Clauses", "Annex A", "International entities in scope?",
        "Site visits / mode",
    ]
    mode = {
        "Jan": ("Yes (remote)", "Remote / HQ (UK) desk-based"),
        "Feb": ("Yes (remote)", "Remote / HQ (UK) desk-based"),
        "Mar": ("Yes (remote)", "HQ (UK) physical follow-up; other work remote"),
        "Apr": ("Yes", "Entity FR on-site (physical); other work remote"),
        "May": ("Yes", "Entity ES on-site (physical); other work remote"),
        "Jun": ("Yes", "Entity DE on-site (physical); other work remote"),
        "Jul": ("No (HQ only)", "Remote / HQ (UK) desk-based"),
        "Aug": ("No (HQ only)", "Remote / HQ (UK) desk-based"),
        "Sep": ("No (HQ only)", "HQ (UK) walk-rounds; remaining local work remote"),
    }
    rows = [header]
    for m in MONTHS:
        items = [r for r in plan if r[m] == "X"]
        if m in {"Jul", "Aug"}:
            if any(r["Operation"] in {LOCAL, PHYSICAL} for r in items):
                raise SystemExit(f"{m} contains international or physical work")
            intl_label, site = mode[m]
        elif m == "Sep":
            intl = any(r["Operation"] == LOCAL for r in items)
            if intl:
                intl_label, site = ("Yes (remote)", "HQ (UK) walk-rounds; local controls remote")
            else:
                intl_label, site = mode[m]
        else:
            intl = any(r["Operation"] in {LOCAL, PHYSICAL} for r in items)
            default_label, site = mode[m]
            if m in {"Apr", "May", "Jun"}:
                intl_label = "Yes" if intl else "No (HQ only)"
            else:
                intl_label = "Yes (remote)" if intl else "No (HQ only)"
        rows.append([
            f"{m} 2027",
            len(items),
            sum(1 for r in items if r["Priority"].startswith("1")),
            sum(1 for r in items if r["Priority"].startswith("2")),
            sum(1 for r in items if r["Theme"] == "Clause"),
            sum(1 for r in items if r["Theme"] != "Clause"),
            intl_label,
            site,
        ])
    return rows


def _style_header_row(ws, cols: list[str], row: int = 1) -> None:
    for col_idx, name in enumerate(cols, start=1):
        cell = ws.cell(row, col_idx, name)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
        cell.border = THIN
    ws.row_dimensions[row].height = 28


def _style_body(ws, cols: list[str], n_rows: int, start_row: int = 2, wrap_cols: set[str] | None = None) -> None:
    wrap_cols = wrap_cols or set()
    for r in range(start_row, start_row + n_rows):
        ws.row_dimensions[r].height = 32
        for c, name in enumerate(cols, start=1):
            cell = ws.cell(r, c)
            cell.font = BODY_FONT
            cell.border = THIN
            if name in MONTHS or name in {"2027", "2028 cycle", "2029 cycle"}:
                cell.alignment = CENTRE
                if cell.value == "X":
                    cell.fill = X_FILL
                    cell.font = X_FONT
            elif name in wrap_cols:
                cell.alignment = WRAP
            else:
                cell.alignment = LEFT


def _widths(ws, cols: list[str], mapping: dict[str, float], default: float = 14) -> None:
    for col_idx, name in enumerate(cols, start=1):
        ws.column_dimensions[get_column_letter(col_idx)].width = mapping.get(name, default)


def _priority_cf(ws, col_letter: str, first: int, last: int) -> None:
    rng = f"{col_letter}{first}:{col_letter}{last}"
    rules = [
        ('"1 - High"', HIGH_FILL, Font(name="Calibri", color="9C2B27", bold=True)),
        ('"2 - Medium"', MEDIUM_FILL, Font(name="Calibri", color="8A5A00", bold=True)),
        ('"3 - Standard"', STANDARD_FILL, Font(name="Calibri", color="1E6B3A", bold=True)),
    ]
    for formula, fill, font in rules:
        rule = FormulaRule(formula=[f"{col_letter}{first}={formula}"], fill=fill, font=font)
        ws.conditional_formatting.add(rng, rule)


def write_key_sheet(ws) -> None:
    ws.sheet_properties.tabColor = NAVY
    title = ws.cell(1, 1, "Internal Audit Plan 2027-2029 — fictional sample (Example Org)")
    title.font = Font(name="Calibri", bold=True, size=16, color=NAVY)
    ws.merge_cells("A1:B1")
    subtitle = ws.cell(2, 1, "FICTIONAL SAMPLE DATA — not live evidence. Every row is flagged \"Fictional sample\".")
    subtitle.font = Font(name="Calibri", italic=True, size=11, color="9C2B27")
    ws.merge_cells("A2:B2")

    sections = [
        (
            "What this workbook is",
            [
                "A reusable template for a control-based ISO/IEC 27001:2022 internal audit plan.",
                "Example Org is a fictional four-entity organisation: HQ (UK), Entity FR, Entity DE and Entity ES.",
                "The Plan tab has one row for every clause (4.1-10.2, 23 lines) and every Annex A control (A.5.1-A.8.34, 93 lines), 116 lines in total.",
                "Priorities, findings (F-001 onwards), maturity ratings and prior-coverage notes are invented to show the method. Replace them with your own Continual Improvement Plan, findings register and Statement of Applicability.",
                "Auditor names are left blank so you can assign them under ISO/IEC 27001:2022 clause 9.2.2 (auditors do not audit their own work).",
            ],
        ),
        (
            "What \"control-based\" means",
            [
                "Every clause and every applicable Annex A control is scheduled independently, on its own line, within a three-year cycle.",
                "Department, process or site is where a control is tested, not the unit of the plan. Fieldwork can still be combined (for example one Entity FR visit tests every physical control due that month), but each control is concluded separately so coverage is provable.",
                "A department-based plan can miss a control that does not sit neatly in a team audit, and it cannot set frequency from the risk of each control.",
            ],
        ),
        (
            "Priority tiers and frequency",
            [
                "1 - High — audited every year 2027, 2028 and 2029. Used when the sample has an open nonconformity, an outstanding audit trail, a missed or deferred audit, a control never audited, an unissued report, a finding closed pending re-test, or CIP maturity of 2 or below.",
                "2 - Medium — audited in 2027 and once more in the cycle (People, Physical and Technological in 2028; Clauses and Organisational in 2029). Used for repeated OFIs or observations, or thin prior coverage. Core clauses 8.2, 8.3, 9.1 and 9.3 are treated as annual even at Medium.",
                "3 - Standard — audited once in the cycle, in 2028 or 2029, not in 2027. Used where the sample prior cycle met requirements with no open trail.",
                "All 23 clauses are audited in 2027 in this sample, with 9.2 in January, so the audit programme itself is tested first.",
                "When you plug in live maturity data, any control rated 2 or below should move up one tier if it is not already High. Re-score after each audit and at the annual plan review.",
            ],
        ),
        (
            "Scheduling constraints in the sample",
            [
                "Window: January to September 2027.",
                "No international (Entity FR, Entity DE, Entity ES) fieldwork in July or August. Those months are HQ (UK) only.",
                "Physical controls follow site visits: Entity FR in April, Entity ES in May, Entity DE in June, HQ (UK) walk-rounds in September. High-priority physical controls also have an HQ follow-up in March.",
                "Centrally operated controls are tested once, at HQ (UK). Locally operated non-physical controls are tested at all four entities in the same month, remotely where possible.",
                "Monthly load is balanced at about 13-17 controls. The Calendar tab counts each control-month (a physical control due in four months counts four times).",
            ],
        ),
        (
            "Colour key",
            [
                "Priority 1 - High — rose. Priority 2 - Medium — amber. Priority 3 - Standard — green.",
                "A month cell marked X (navy) means the control is planned in that month.",
                "Suggested 3-year overview colours, if you keep a heatmap: green = conforms; yellow = observation / OFI / gap; orange = minor NC; red = major NC; purple = outstanding audit trail.",
            ],
        ),
        (
            "How to replace the sample data",
            [
                "1. Confirm which controls are Central, Local or Physical against your Statement of Applicability and operating model.",
                "2. Overwrite the rationale, prior coverage and maturity columns from your findings register and Continual Improvement Plan.",
                "3. Re-apply the priority rules (or move a row up one tier where maturity is 2 or below).",
                "4. Adjust months to your certification timetable, then check the Calendar load and the July/August constraint.",
                "5. Assign auditors and auditees. Keep Status within the drop-down list.",
                "Status values: Planned; In progress; Complete; Deferred; Cancelled; Scheduled in later year.",
            ],
        ),
    ]

    r = 4
    for heading, bullets in sections:
        cell = ws.cell(r, 1, heading)
        cell.font = Font(name="Calibri", bold=True, size=13, color="FFFFFF")
        cell.fill = HEADER_FILL
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
        r += 1
        for bullet in bullets:
            ws.cell(r, 1, "•").font = BODY_FONT
            body = ws.cell(r, 2, bullet)
            body.font = BODY_FONT
            body.alignment = WRAP
            ws.row_dimensions[r].height = 36
            r += 1
        r += 1

    swatch_row = r
    ws.cell(swatch_row, 1, "Swatches").font = Font(name="Calibri", bold=True, color="FFFFFF")
    ws.cell(swatch_row, 1).fill = HEADER_FILL
    for col, label, fill, font_color in (
        (2, "1 - High", HIGH_FILL, "9C2B27"),
        (3, "2 - Medium", MEDIUM_FILL, "8A5A00"),
        (4, "3 - Standard", STANDARD_FILL, "1E6B3A"),
        (5, "X = planned", X_FILL, "FFFFFF"),
    ):
        cell = ws.cell(swatch_row, col, label)
        cell.fill = fill
        cell.font = Font(name="Calibri", bold=True, color=font_color)
        cell.alignment = CENTRE
        cell.border = THIN

    ws.column_dimensions["A"].width = 18
    ws.column_dimensions["B"].width = 110
    for col in "CDEF":
        ws.column_dimensions[col].width = 16
    ws.freeze_panes = "A4"
    ws.oddHeader.left.text = "FICTIONAL SAMPLE DATA — not live evidence"
    ws.oddFooter.left.text = "GRC Power BI dashboard template — Internal Audit Planner"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_view.showGridLines = False


def write_workbook(plan: list[dict], cal: list[dict], summary: list[list]) -> None:
    wb = Workbook()
    wb.properties.title = "Internal Audit Plan 2027-2029 — fictional sample"
    wb.properties.subject = "FICTIONAL SAMPLE DATA — do not use as live evidence"
    wb.properties.creator = "GRC Power BI dashboard template"
    wb.properties.description = (
        "Fictional sample control-based internal audit plan for Example Org. "
        "Every row is flagged 'Fictional sample'. It is not a real organisation."
    )
    wb.calculation = CalcProperties(calcMode="auto")

    ws = wb.active
    ws.title = "Plan"
    ws.sheet_properties.tabColor = NAVY
    _style_header_row(ws, PLAN_COLS)
    for r, row in enumerate(plan, start=2):
        for c, name in enumerate(PLAN_COLS, start=1):
            ws.cell(r, c, row.get(name, ""))
    _style_body(
        ws, PLAN_COLS, len(plan),
        wrap_cols={
            "Control / clause name", "Entities in scope",
            "Priority rationale (sample)", "Sample prior coverage",
            "Planned month(s) 2027", "Auditee",
        },
    )
    last = len(plan) + 1
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(PLAN_COLS))}{last}"
    _priority_cf(ws, "F", 2, last)
    dv = DataValidation(type="list", formula1=f'"{STATUS_VALUES}"', allow_blank=False)
    status_col = get_column_letter(PLAN_COLS.index("Status") + 1)
    dv.add(f"{status_col}2:{status_col}{last}")
    dv.error = "Choose a status from the list."
    dv.errorTitle = "Invalid status"
    dv.prompt = "Select a status"
    dv.promptTitle = "Status"
    ws.add_data_validation(dv)
    _widths(ws, PLAN_COLS, {
        "Control ID": 12, "Control / clause name": 56, "Theme": 16,
        "Operation": 12, "Entities in scope": 46, "Priority": 14,
        "Priority rationale (sample)": 64, "Sample prior coverage": 44,
        "CIP maturity rating (sample)": 16, "Planned month(s) 2027": 44,
        "2027": 8, "2028 cycle": 12, "2029 cycle": 12, "Auditor": 16,
        "Auditee": 36, "Status": 24, "Data flag": 18,
        **{m: 6 for m in MONTHS},
    })
    ws.oddHeader.left.text = "FICTIONAL SAMPLE DATA — not live evidence"
    ws.oddFooter.left.text = "GRC Power BI dashboard template — Internal Audit Planner"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_view.zoomScale = 90

    ws2 = wb.create_sheet("Calendar")
    ws2.sheet_properties.tabColor = NAVY
    _style_header_row(ws2, CAL_COLS)
    for r, row in enumerate(cal, start=2):
        for c, name in enumerate(CAL_COLS, start=1):
            ws2.cell(r, c, row.get(name, ""))
    _style_body(
        ws2, CAL_COLS, len(cal),
        wrap_cols={
            "Control / clause name", "Entities / fieldwork",
            "Planned month(s) 2027 (all)", "Why now (short)",
        },
    )
    last_cal = len(cal) + 1
    ws2.freeze_panes = "A2"
    ws2.auto_filter.ref = f"A1:{get_column_letter(len(CAL_COLS))}{last_cal}"
    _priority_cf(ws2, "E", 2, last_cal)
    _widths(ws2, CAL_COLS, {
        "Month": 12, "Control ID": 12, "Control / clause name": 56,
        "Theme": 16, "Priority": 14, "Entities / fieldwork": 52,
        "Planned month(s) 2027 (all)": 44, "Why now (short)": 64,
        "Data flag": 18,
    })

    sum_start_col = len(CAL_COLS) + 2
    for r, rec in enumerate(summary, start=1):
        for c, val in enumerate(rec, start=sum_start_col):
            cell = ws2.cell(r, c, val)
            cell.border = THIN
            if r == 1:
                cell.font = HEADER_FONT
                cell.fill = HEADER_FILL
                cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
            else:
                cell.font = BODY_FONT
                cell.alignment = WRAP if c >= sum_start_col + 6 else CENTRE
    for i, width in enumerate((14, 16, 16, 16, 12, 12, 28, 52), start=sum_start_col):
        ws2.column_dimensions[get_column_letter(i)].width = width
    ws2.oddHeader.left.text = "FICTIONAL SAMPLE DATA — not live evidence"
    ws2.oddFooter.left.text = "GRC Power BI dashboard template — Internal Audit Planner"
    ws2.page_setup.orientation = "landscape"
    ws2.page_setup.fitToPage = True
    ws2.page_setup.fitToWidth = 1
    ws2.page_setup.fitToHeight = 0
    ws2.sheet_view.zoomScale = 90

    ws3 = wb.create_sheet("Key")
    write_key_sheet(ws3)

    OUT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_XLSX)


def _write_csv(path: Path, cols: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({col: row.get(col, "") for col in cols})


def _shade_header(cell, colour: str = "1B365D") -> None:
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), colour)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)
    for p in cell.paragraphs:
        for run in p.runs:
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            run.font.bold = True
            run.font.size = Pt(10)
            run.font.name = "Calibri"


def _set_run(run, text=None, *, size=11, bold=False, colour=None, italic=False) -> None:
    if text is not None:
        run.text = text
    run.font.name = "Calibri"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if colour is not None:
        run.font.color.rgb = colour


def _add_heading(doc: Document, text: str, level: int = 1) -> None:
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = NAVY_RGB
        run.font.name = "Calibri"


def _p(doc: Document, text: str, *, italic=False, bold=False, size=11) -> None:
    para = doc.add_paragraph()
    run = para.add_run(text)
    _set_run(run, text, size=size, bold=bold, italic=italic)
    para.paragraph_format.space_after = Pt(8)


def _placeholder_table(doc: Document, rows: list[tuple[str, str]]) -> None:
    table = doc.add_table(rows=len(rows), cols=2)
    table.style = "Table Grid"
    for i, (label, value) in enumerate(rows):
        table.cell(i, 0).text = label
        table.cell(i, 1).text = value
        _shade_header(table.cell(i, 0))
        for para in table.cell(i, 1).paragraphs:
            for run in para.runs:
                run.font.name = "Calibri"
                run.font.size = Pt(11)
                run.font.color.rgb = RGBColor(0x3D, 0x4F, 0x61)
    for cell in table.columns[0].cells:
        cell.width = Cm(5.5)
    for cell in table.columns[1].cells:
        cell.width = Cm(11.5)


def _set_cell(cell, text, *, header=False) -> None:
    cell.text = text
    if header:
        _shade_header(cell)
    else:
        for para in cell.paragraphs:
            for run in para.runs:
                run.font.name = "Calibri"
                run.font.size = Pt(10)
                run.font.color.rgb = RGBColor(0x3D, 0x4F, 0x61)


def write_report_template() -> None:
    doc = Document()
    section = doc.sections[0]
    section.left_margin = Cm(2)
    section.right_margin = Cm(2)
    section.top_margin = Cm(1.8)
    section.bottom_margin = Cm(1.8)
    header = section.header.paragraphs[0]
    _set_run(
        header.add_run(
            "Internal Audit Report template — ISO/IEC 27001:2022  |  Replace all [placeholders] before issue"
        ),
        size=9, italic=True, colour=RGBColor(0x9C, 0x2B, 0x27),
    )
    footer = section.footer.paragraphs[0]
    _set_run(
        footer.add_run("Template only. Not live evidence. Not a report of any real organisation."),
        size=8, italic=True, colour=RGBColor(0x3D, 0x4F, 0x61),
    )

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    _set_run(title.add_run("Internal Audit Report – ISO/IEC 27001:2022"), size=20, bold=True, colour=NAVY_RGB)

    _p(
        doc,
        "Anything in square brackets [like this] must be updated or deleted before the report is issued to auditees. This is a generic template for a control-based audit. It is not a completed report.",
        italic=True,
    )

    _placeholder_table(doc, [
        ("Functions / areas", "[Clause(s) / Annex A control(s) audited — ID and title, e.g. A.5.12 Classification of information]"),
        ("Entity / site(s)", "[HQ (UK) / Entity FR / Entity DE / Entity ES] — [site(s)] or “Central — all entities”"),
        ("Ref", "[Entity code][three-digit number], e.g. HQ018, FR018"),
        ("Auditors", "[Name(s)]  — must not audit their own work (ISO/IEC 27001:2022 clause 9.2.2)"),
        ("Date of audit", "[Date or date range]"),
        ("Auditees", "[Name(s) and role(s)]"),
        ("Other roles (delete if not needed)", "[Name(s)]"),
        ("Period covered", "[Start date] to [end date]"),
    ])

    _add_heading(doc, "1. Audit scope and criteria", 1)
    _p(
        doc,
        "This audit assessed the design and operating effectiveness of the following ISO/IEC 27001:2022 clause(s) / Annex A control(s): [IDs and titles], as applied at [entity / site(s)], for the period [dates]. Each clause or control is concluded individually in the Control Test Record (Section 5). Where the control is operated by more than one team, the teams sampled are: [teams].",
    )
    _p(doc, "Audit criteria", bold=True)
    for item in [
        "The ISO/IEC 27001:2022 clauses and Annex A controls in scope (see Appendix A).",
        "The organisation’s documented policies, procedures and Statement of Applicability.",
        "The test, population and sample defined for each control before fieldwork (Control Test Record).",
        "The status of findings, observations and audit trails raised against the same control(s) in previous audits (Continual Improvement Plan / findings register).",
        "Evidence of operation, continual improvement, and measures or trend analysis where these exist.",
        "See Appendix B – Evidence reviewed for the list of evidence.",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    _add_heading(doc, "2. Sessions", 1)
    sess = doc.add_table(rows=4, cols=3)
    sess.style = "Table Grid"
    for i, h in enumerate(("Date", "Attendees", "Topic")):
        _set_cell(sess.cell(0, i), h, header=True)
    for r in range(1, 4):
        for c in range(3):
            _set_cell(sess.cell(r, c), "[ ]")

    _add_heading(doc, "3. Executive summary", 1)
    _p(doc, "[Short narrative: what was tested, overall conclusion, notable strengths, and the issues that need leadership attention.]")

    _add_heading(doc, "4. Audit outcomes", 1)
    out = doc.add_table(rows=6, cols=2)
    out.style = "Table Grid"
    _set_cell(out.cell(0, 0), "Outcome", header=True)
    _set_cell(out.cell(0, 1), "Count", header=True)
    for i, label in enumerate(
        (
            "Major nonconformity",
            "Minor nonconformity",
            "Opportunity for improvement (OFI)",
            "Observation",
            "Outstanding audit trail(s)",
        ),
        start=1,
    ):
        _set_cell(out.cell(i, 0), label)
        _set_cell(out.cell(i, 1), "[n]")

    _p(doc, "Outstanding actions from previous audits: [summary, or “None open”. Each open point is either closed in this report or carried to Section 7.]")

    _add_heading(doc, "5. Control Test Record", 1)
    _p(
        doc,
        "One line per clause or control in scope. Each line gives a conclusion so that the three-year overview and the Continual Improvement Plan maturity rating can be updated control by control. Complete the test, population and sample before fieldwork.",
    )
    rec = doc.add_table(rows=4, cols=7)
    rec.style = "Table Grid"
    headers = [
        "Clause / control",
        "Entity / site",
        "Test performed",
        "Sample (population / size)",
        "Evidence (name, system / reference and version)",
        "Conclusion (Conforms / Observation / OFI / Minor NC / Major NC)",
        "Finding / trail ref",
    ]
    for i, h in enumerate(headers):
        _set_cell(rec.cell(0, i), h, header=True)
    for r in range(1, 4):
        for c in range(7):
            _set_cell(rec.cell(r, c), "[e.g. A.5.12]" if r == 1 and c == 0 else "[ ]")

    _add_heading(doc, "6. Findings", 1)
    _add_heading(doc, "6.1 Nonconformity (Major or Minor)", 2)
    _p(doc, "Major NC: a situation that raises significant doubt about the ability of the ISMS to achieve its intended outcomes, a systemic failure, or multiple related minor nonconformities.")
    _p(doc, "Minor NC: a single, isolated failure to meet a requirement that does not significantly affect the ability of the ISMS to achieve its intended outcomes.")
    for label in (
        "Classification: [Major / Minor] NC",
        "Statement: [ ]",
        "Requirement (clause / control): [ ]",
        "Objective evidence: [ ]",
        "Root cause: [ ]",
        "Correction (close within 1 month): [ ]",
        "Corrective action: [ ]",
        "Owner: [role]",
        "Plan by (within 30 days of the report): [date]",
        "Target: Major — close within 3 months. Minor — close within 6 months.",
    ):
        doc.add_paragraph(label, style="List Bullet")

    _add_heading(doc, "6.2 Opportunity for improvement", 2)
    for label in (
        "Statement: [ ]",
        "Owner: [role]",
        "Target: 6 months. If not resolved within 1 year, record a deadline amendment or an agreed decision not to proceed.",
    ):
        doc.add_paragraph(label, style="List Bullet")

    _add_heading(doc, "6.3 Observation", 2)
    _p(
        doc,
        "Observation: a condition that does not currently breach a requirement but could lead to nonconformity if not addressed. No formal corrective action is required; the owner records a response, and the point is re-checked at the next audit of the control.",
    )
    for label in (
        "Statement: [ ]",
        "Clause / control: [ ]",
        "Owner response: [ ]",
    ):
        doc.add_paragraph(label, style="List Bullet")

    _add_heading(doc, "7. Outstanding audit trail(s)", 1)
    _p(doc, "An audit trail is closed only when the auditor has verified the evidence. Record every open point below.")
    trail = doc.add_table(rows=3, cols=6)
    trail.style = "Table Grid"
    for i, h in enumerate((
        "Description", "Clause / control", "Owner", "Target date",
        "Logged in (CIP / plan comments)", "Re-test planned in (month / year)",
    )):
        _set_cell(trail.cell(0, i), h, header=True)
    for r in range(1, 3):
        for c in range(6):
            _set_cell(trail.cell(r, c), "[ ]")

    _add_heading(doc, "Appendix A – Scope of audit", 1)
    _p(doc, "Key: green = conforms; yellow = observation / OFI / gap; orange = minor NC; red = major NC; purple = outstanding audit trail.")
    _p(doc, "List every clause and Annex A control in scope, including 6.3 Planning of changes where clause 6 is tested. Mark the conclusion for each.")
    scope = doc.add_table(rows=3, cols=3)
    scope.style = "Table Grid"
    for i, h in enumerate(("ISO/IEC 27001 clause / control", "Title", "Conclusion")):
        _set_cell(scope.cell(0, i), h, header=True)
    _set_cell(scope.cell(1, 0), "[e.g. 6.3]")
    _set_cell(scope.cell(1, 1), "[Planning of changes]")
    _set_cell(scope.cell(1, 2), "[ ]")
    _set_cell(scope.cell(2, 0), "[e.g. A.5.12]")
    _set_cell(scope.cell(2, 1), "[Classification of information]")
    _set_cell(scope.cell(2, 2), "[ ]")

    _add_heading(doc, "Appendix B – Evidence reviewed", 1)
    _p(doc, "List each item of evidence: name, system or repository reference and version (or screenshot reference), and the control(s) it supports.")
    ev = doc.add_table(rows=3, cols=4)
    ev.style = "Table Grid"
    for i, h in enumerate(("Name", "System / reference and version", "Control(s)", "Notes")):
        _set_cell(ev.cell(0, i), h, header=True)
    for r in range(1, 3):
        for c in range(4):
            _set_cell(ev.cell(r, c), "[ ]")

    doc.save(OUT_REPORT)


def write_process_template() -> None:
    doc = Document()
    section = doc.sections[0]
    section.left_margin = Cm(2)
    section.right_margin = Cm(2)
    section.top_margin = Cm(1.8)
    section.bottom_margin = Cm(1.8)
    header = section.header.paragraphs[0]
    _set_run(
        header.add_run("Internal Audit Process template — ISO/IEC 27001:2022  |  Replace all [placeholders]"),
        size=9, italic=True, colour=RGBColor(0x9C, 0x2B, 0x27),
    )
    footer = section.footer.paragraphs[0]
    _set_run(
        footer.add_run("Template only. Not a live process of any real organisation."),
        size=8, italic=True, colour=RGBColor(0x3D, 0x4F, 0x61),
    )

    title = doc.add_paragraph()
    _set_run(title.add_run("Internal Audit Process"), size=20, bold=True, colour=NAVY_RGB)
    _p(
        doc,
        "A generic process for a control-based ISO/IEC 27001:2022 internal audit programme. Square brackets mark fields to complete for your organisation.",
        italic=True,
    )

    _add_heading(doc, "1. Purpose", 1)
    _p(
        doc,
        "The purpose of this process is to assess and evaluate the effectiveness of [Organisation]’s information security management system (ISMS) and to identify nonconformity, observation or opportunity for improvement. The process supports ISO/IEC 27001:2022 clause 9.2.",
    )

    _add_heading(doc, "2. Scope", 1)
    _p(
        doc,
        "This process applies to all entities within the ISMS scope, as defined in the Statement of Applicability and the ISMS scope statement. In this template the example entities are HQ (UK), Entity FR, Entity DE and Entity ES. Replace these with your own entities.",
    )

    _add_heading(doc, "3. Audit process", 1)
    _p(doc, "Planning → Audit and evidence → Reporting → Follow-up → Closure")

    _add_heading(doc, "3.1 Step 1 – Planning", 2)
    _p(
        doc,
        "1.1 The Information Security team maintains a control-based Internal Audit Plan in which every ISO/IEC 27001:2022 clause (4–10) and every applicable Annex A control is scheduled independently, on its own line, within a three-year cycle.",
    )
    _p(
        doc,
        "Audit frequency is set by risk: controls with open nonconformities, outstanding audit trails, audits that did not take place or were put on hold, findings closed pending re-test, or low maturity in the Continual Improvement Plan are audited annually; controls with repeated observations or OFIs at least twice in the cycle; all other applicable controls and clauses at least once in the cycle. The plan remains flexible, but any audit moved or put on hold is re-scheduled in the same cycle and the reason is recorded in the plan.",
    )
    _p(
        doc,
        "For each control the plan records the entities or sites in scope. Centrally operated controls are tested once; locally operated controls are tested at each entity. International (non-headquarters) fieldwork is not scheduled in July or August; physical controls are tested during planned site visits.",
    )
    _p(doc, "1.2 The plan is then sent to the [Information Security Board / governance forum] for review and approval.")
    _p(
        doc,
        "1.3 Auditor selection. Auditors are selected to ensure objectivity and impartiality of the audit process and do not audit their own work or area of responsibility (ISO/IEC 27001:2022 clause 9.2.2). Auditor competence and training are recorded in the [Internal Auditor Tracking] sheet.",
    )

    _add_heading(doc, "3.2 Step 2 – Audit and evidence", 2)
    _p(
        doc,
        "Before fieldwork, the auditor records for each clause or control the audit criteria, the test to be performed, the population and the sample, in the Control Test Record of the audit template.",
    )
    _p(doc, "Evidence may be gathered by: (a) interview; (b) research; (c) email or collaboration tools with the auditee; (d) questionnaires; (e) compliance testing; (f) observation.")

    _add_heading(doc, "3.3 Step 3 – Reporting", 2)
    _p(
        doc,
        "3.1 Use the audit template. Name the report “[reference no.] - [audit title] - [date]”, where the reference is the entity code and a sequential number (for example HQ018, FR018). The report is issued to the auditee(s) within [20] working days of the last fieldwork session.",
    )
    _p(
        doc,
        "Include the finding type, the ISO/IEC 27001 clause(s) or control(s), owner and target date; the root cause; and evidence referenced by name, system or repository reference, and version. Open points are recorded under Outstanding audit trail(s) with an owner and a target date.",
    )
    _p(doc, "3.2 Finding classification", bold=True)
    for item in [
        "Major NC: a situation that raises significant doubt about the ability of the ISMS to achieve its intended outcomes, a systemic failure, or multiple related minor nonconformities.",
        "Minor NC: a single, isolated failure to meet a requirement that does not significantly affect the ability of the ISMS to achieve its intended outcomes.",
        "OFI: an improvement that would strengthen a control that already meets the requirement.",
        "Observation: a condition that does not currently breach a requirement but could lead to nonconformity if not addressed. No formal corrective action is required; the owner records a response, and the point is re-checked at the next audit of the control.",
    ]:
        doc.add_paragraph(item, style="List Bullet")
    _p(
        doc,
        "Response timescales (aligned with the audit template): correction within 1 month; corrective action plan within 30 days of the report; Major NC closed within 3 months; Minor NC and OFI within 6 months; OFIs not resolved within 1 year require a deadline amendment or an agreed decision not to proceed.",
    )
    _p(doc, "3.3 The report is delivered back to the auditee(s) and the agreed actions are logged.")

    _add_heading(doc, "3.4 Step 4 – Logging, follow-up and closure", 2)
    _p(
        doc,
        "4.1 Findings are logged in the Continual Improvement Plan (or findings register); maturity is recorded under the controls maturity analysis; the three-year overview is updated for each clause or control tested, using its individual conclusion; audit trails are recorded in the plan with a named owner and target date, and the control’s next scheduled audit re-tests them.",
    )
    _p(doc, "4.2 Follow up and verify implementation; record status in the Continual Improvement Plan; agree new dates where needed.")
    _p(
        doc,
        "4.3 Formally close the finding and update maturity. A finding is closed only after the auditor has verified effectiveness. Findings closed partially (“to a degree”) or administratively (for example because the auditee has left the organisation) are flagged in the Continual Improvement Plan and re-tested at the next scheduled audit of the control.",
    )

    _add_heading(doc, "4. Recurring operational checks", 1)
    _p(
        doc,
        "If the organisation runs a monthly clear-desk / clear-screen (or similar) check, treat it as a separate operational process whose results feed the scheduled audit of the related control (for example A.7.7). Record the check procedure and its report location in [your document register], not as a substitute for the planned control audit.",
    )

    _add_heading(doc, "5. Records", 1)
    for item in [
        "Approved Internal Audit Plan (control-based, three-year cycle).",
        "Internal auditor competence and independence records.",
        "Completed audit reports, Control Test Records and evidence lists.",
        "Continual Improvement Plan / findings register, including audit trails and re-test flags.",
        "Three-year control overview (or equivalent coverage record).",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    doc.save(OUT_PROCESS)



def months_in_year(row: dict, year: int) -> list[str]:
    """Return planned months for a control in a given year of the sample cycle."""
    if year == 2027:
        return list(row["_months"])
    flag = row["2028 cycle"] if year == 2028 else row["2029 cycle"]
    if flag != "Y":
        return []
    if row["_months"]:
        return list(row["_months"])
    if row["Operation"] == PHYSICAL:
        months = ["Apr", "May", "Jun", "Sep"]
        if row["Priority"].startswith("1"):
            months = ["Mar"] + months
        return months
    month = STANDARD_LATER_MONTH.get(row["Control ID"])
    return [month] if month else []


def months_at_location(row: dict, location: str, year: int) -> list[str] | None:
    """Return months at a location, or None when the control is only tested at HQ.

    A None return means the cell should be marked N/A – central (HQ). An empty
    list means the control is in scope at that location but not scheduled in
    that year.
    """
    if row["Operation"] == CENTRAL and location != "HQ (UK)":
        return None
    months = months_in_year(row, year)
    if row["Operation"] != PHYSICAL:
        return months
    allowed = list(PHYSICAL_MONTHS_BY_LOCATION[location])
    if location == "HQ (UK)" and "Mar" in months:
        allowed = ["Mar"] + allowed
    return [m for m in months if m in allowed]


def format_months(months: list[str] | None, year: int | None = None) -> str:
    if months is None:
        return NA_CENTRAL
    if year is None:
        return "; ".join(months)
    return "; ".join(f"{m} {year}" for m in months)


def matrix_cell(row: dict, location: str, year: int | None) -> str:
    years = [2027, 2028, 2029] if year is None else [year]
    if row["Operation"] == CENTRAL and location != "HQ (UK)":
        return NA_CENTRAL
    parts: list[str] = []
    for y in years:
        months = months_at_location(row, location, y)
        if months:
            parts.extend(f"{m} {y}" for m in months)
    return "; ".join(parts)


def header_label(cid: str, name: str) -> str:
    return f"{cid} {name}"


def matrix_long_rows(plan: list[dict]) -> list[dict]:
    out = []
    for location in LOCATIONS:
        for row in plan:
            rec = {
                "Location": location,
                "Control ID": row["Control ID"],
                "Control / clause name": row["Control / clause name"],
                "Full description": full_description(row),
                "Theme": row["Theme"],
                "Operation": row["Operation"],
                "Priority": row["Priority"],
                "2027": matrix_cell(row, location, 2027),
                "2028": matrix_cell(row, location, 2028),
                "2029": matrix_cell(row, location, 2029),
                "All years": matrix_cell(row, location, None),
                "Data flag": DATA_FLAG,
            }
            out.append(rec)
    return out


MATRIX_LONG_COLS = [
    "Location", "Control ID", "Control / clause name", "Full description",
    "Theme", "Operation", "Priority", "2027", "2028", "2029", "All years",
    "Data flag",
]

HEADER_STYLE_VALUES = "Short,Full"
HEADER_STYLE_CELL = "B2"
SELECTOR_FILL = PatternFill("solid", fgColor="FFF3CD")
SOURCE_HEADER_FILL = PatternFill("solid", fgColor="2E6B8A")
HEADER_TEXT_COLS = [
    "Control ID", "Short header", "Full description", "Theme", "Operation",
    "Data flag",
]


def _priority_fill(priority: str) -> tuple[PatternFill, Font]:
    if priority.startswith("1"):
        return HIGH_FILL, Font(name="Calibri", size=9, color="9C2B27", bold=True)
    if priority.startswith("2"):
        return MEDIUM_FILL, Font(name="Calibri", size=9, color="8A5A00", bold=True)
    return STANDARD_FILL, Font(name="Calibri", size=9, color="1E6B3A", bold=True)


def _style_matrix_header_cell(cell, fill: PatternFill, font: Font | None = None) -> None:
    cell.font = font or HEADER_FONT
    cell.fill = fill
    cell.alignment = MATRIX_HEADER_ALIGN
    cell.border = THIN


def _write_matrix_sheet(ws, plan: list[dict], year: int | None, title: str) -> None:
    """Write one year sheet with a selectable Short / Full header.

    Layout:
      Row 1 — title
      Row 2 — Header style dropdown in B2, disclaimer from C2
      Row 3 — Short source headers (grouped, hidden by default)
      Row 4 — Full source headers (grouped, hidden by default)
      Row 5 — Display header (formula: Short or Full, according to B2)
      Rows 6-9 — locations
    Freeze panes at B6 so the title, selector and display header stay visible.
    The outline +/- on row 5 expands the two source header rows. The B2
    dropdown is the switch that works in Excel, Google Sheets and LibreOffice.
    """
    ws.sheet_properties.tabColor = NAVY
    last_col = 1 + len(plan)
    last_letter = get_column_letter(last_col)

    title_cell = ws.cell(1, 1, title)
    title_cell.font = Font(name="Calibri", bold=True, size=14, color=NAVY)
    title_cell.alignment = Alignment(vertical="center", wrap_text=True)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=last_col)
    ws.row_dimensions[1].height = 22

    style_label = ws.cell(2, 1, "Header style")
    style_label.font = HEADER_FONT
    style_label.fill = HEADER_FILL
    style_label.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
    style_label.border = THIN

    style_cell = ws.cell(2, 2, "Short")
    style_cell.font = Font(name="Calibri", bold=True, size=12, color="5C4800")
    style_cell.fill = SELECTOR_FILL
    style_cell.alignment = CENTRE
    style_cell.border = Border(
        left=Side(style="medium", color=NAVY),
        right=Side(style="medium", color=NAVY),
        top=Side(style="medium", color=NAVY),
        bottom=Side(style="medium", color=NAVY),
    )
    dv = DataValidation(
        type="list",
        formula1=f'"{HEADER_STYLE_VALUES}"',
        allow_blank=False,
        showDropDown=False,
        showErrorMessage=True,
        showInputMessage=True,
    )
    dv.promptTitle = "Header style"
    dv.prompt = "Short = ID and short title. Full = ID and a planning summary of what the requirement covers."
    dv.errorTitle = "Invalid header style"
    dv.error = "Choose Short or Full."
    dv.add("B2")
    ws.add_data_validation(dv)

    disclaimer = ws.cell(
        2, 3,
        "FICTIONAL SAMPLE DATA — not live evidence. Example Org only. "
        "Choose Short or Full in B2 to switch the header row below. "
        "Or use the outline +/- at the left of row 5 to show both source headers. "
        "Full text is an original planning summary, not an extract from ISO/IEC 27001. "
        f'"{NA_CENTRAL}" means the control is tested once at HQ and relied on by the other entities.',
    )
    disclaimer.font = Font(name="Calibri", italic=True, size=10, color="9C2B27")
    disclaimer.alignment = WRAP
    ws.merge_cells(start_row=2, start_column=3, end_row=2, end_column=last_col)
    ws.row_dimensions[2].height = 40

    # Row 3 short source, row 4 full source, row 5 formula display.
    for r, label, fill in (
        (3, "Short header", SOURCE_HEADER_FILL),
        (4, "Full header", SOURCE_HEADER_FILL),
        (5, "Location", HEADER_FILL),
    ):
        cell = ws.cell(r, 1, label)
        cell.font = HEADER_FONT
        cell.fill = fill
        cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
        cell.border = THIN

    for c, row in enumerate(plan, start=2):
        short_cell = ws.cell(3, c, short_header(row))
        _style_matrix_header_cell(short_cell, SOURCE_HEADER_FILL)
        full_cell = ws.cell(4, c, full_header(row))
        _style_matrix_header_cell(full_cell, SOURCE_HEADER_FILL)
        col = get_column_letter(c)
        display = ws.cell(5, c, f'=IF($B$2="Full",{col}4,{col}3)')
        _style_matrix_header_cell(display, HEADER_FILL)
        ws.column_dimensions[col].width = 8

    ws.row_dimensions[3].height = 150
    ws.row_dimensions[4].height = 180
    ws.row_dimensions[5].height = 160
    ws.column_dimensions["A"].width = 16

    # Group the two source header rows and collapse them. summaryBelow (default)
    # puts the +/- control on row 5, beside the display header.
    ws.row_dimensions.group(3, 4, hidden=True)
    if ws.sheet_properties.outlinePr is None:
        from openpyxl.worksheet.properties import Outline
        ws.sheet_properties.outlinePr = Outline()
    ws.sheet_properties.outlinePr.summaryBelow = True
    ws.sheet_properties.outlinePr.showOutlineSymbols = True

    for r, location in enumerate(LOCATIONS, start=6):
        loc_cell = ws.cell(r, 1, location)
        loc_cell.font = Font(name="Calibri", size=11, bold=True, color="3D4F61")
        loc_cell.fill = PatternFill("solid", fgColor="EEF2F5")
        loc_cell.alignment = Alignment(vertical="center", horizontal="left", wrap_text=True)
        loc_cell.border = THIN
        ws.row_dimensions[r].height = 36
        for c, row in enumerate(plan, start=2):
            value = matrix_cell(row, location, year)
            cell = ws.cell(r, c, value)
            cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
            cell.border = THIN
            if value == NA_CENTRAL:
                cell.fill = NA_FILL
                cell.font = NA_FONT
            elif value:
                fill, font = _priority_fill(row["Priority"])
                cell.fill = fill
                cell.font = font
            else:
                cell.font = MATRIX_FONT

    clause_n = sum(1 for row in plan if not row["Control ID"].startswith("A."))
    annex_start = 2 + clause_n
    ws.column_dimensions.group("B", get_column_letter(1 + clause_n), hidden=False)
    ws.column_dimensions.group(
        get_column_letter(annex_start), get_column_letter(last_col), hidden=False
    )

    ws.freeze_panes = "B6"
    ws.auto_filter.ref = f"A5:{last_letter}9"
    ws.oddHeader.left.text = "FICTIONAL SAMPLE DATA — not live evidence"
    ws.oddFooter.left.text = "GRC Power BI dashboard template — Internal Audit Planner — location matrix"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A3
    ws.page_setup.fitToPage = False
    ws.print_title_rows = "1:5"
    ws.print_title_cols = "A:A"
    ws.sheet_view.zoomScale = 80
    ws.sheet_view.showGridLines = False


def write_header_text_sheet(ws, plan: list[dict]) -> None:
    """Readable list of Short and Full headers; original summaries, not ISO extracts."""
    ws.sheet_properties.tabColor = NAVY
    title = ws.cell(1, 1, "Header text — short title and full planning summary (fictional sample)")
    title.font = Font(name="Calibri", bold=True, size=14, color=NAVY)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(HEADER_TEXT_COLS))
    note = ws.cell(
        2, 1,
        "FICTIONAL SAMPLE DATA — not live evidence. The Full description column is an original "
        "planning summary of what each requirement covers, plus its theme and whether it is "
        "tested as Central, Local or Physical. It is not copied from ISO/IEC 27001 and is not "
        "a substitute for the standard. Year sheets switch between Short and Full using the "
        "Header style dropdown in B2.",
    )
    note.font = Font(name="Calibri", italic=True, size=10, color="9C2B27")
    note.alignment = WRAP
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=len(HEADER_TEXT_COLS))
    ws.row_dimensions[1].height = 22
    ws.row_dimensions[2].height = 48

    for c, name in enumerate(HEADER_TEXT_COLS, start=1):
        cell = ws.cell(3, c, name)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
        cell.border = THIN
    ws.row_dimensions[3].height = 22

    for r, row in enumerate(plan, start=4):
        values = {
            "Control ID": row["Control ID"],
            "Short header": short_header(row),
            "Full description": full_description(row),
            "Theme": row["Theme"],
            "Operation": row["Operation"],
            "Data flag": DATA_FLAG,
        }
        for c, name in enumerate(HEADER_TEXT_COLS, start=1):
            cell = ws.cell(r, c, values[name])
            cell.font = BODY_FONT
            cell.border = THIN
            cell.alignment = WRAP if name in {"Short header", "Full description"} else LEFT
        ws.row_dimensions[r].height = 36

    last = 3 + len(plan)
    ws.freeze_panes = "A4"
    ws.auto_filter.ref = f"A3:{get_column_letter(len(HEADER_TEXT_COLS))}{last}"
    _widths(ws, HEADER_TEXT_COLS, {
        "Control ID": 12, "Short header": 56, "Full description": 90,
        "Theme": 16, "Operation": 12, "Data flag": 18,
    })
    ws.oddHeader.left.text = "FICTIONAL SAMPLE DATA — not live evidence"
    ws.oddFooter.left.text = "GRC Power BI dashboard template — Internal Audit Planner — header text"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_view.zoomScale = 110
    ws.sheet_view.showGridLines = False


def write_matrix_key_sheet(ws) -> None:
    ws.sheet_properties.tabColor = NAVY
    title = ws.cell(1, 1, "Clause and Annex A location matrix — fictional sample (Example Org)")
    title.font = Font(name="Calibri", bold=True, size=16, color=NAVY)
    ws.merge_cells("A1:B1")
    subtitle = ws.cell(2, 1, "FICTIONAL SAMPLE DATA — not live evidence. Every cell is derived from the sample plan.")
    subtitle.font = Font(name="Calibri", italic=True, size=11, color="9C2B27")
    ws.merge_cells("A2:B2")

    sections = [
        (
            "What this workbook is",
            [
                "A location-by-control view of the fictional Example Org internal audit plan for 2027-2029.",
                "Each column is one ISO/IEC 27001:2022 requirement: 23 clauses (4.1-10.2) and 93 Annex A controls (A.5.1-A.8.34), 116 columns in total.",
                "Each row is a location where testing is performed: HQ (UK), Entity FR, Entity DE and Entity ES.",
                "The All years sheet lists every planned month in the cycle. The 2027, 2028 and 2029 sheets show that year only. The Header text sheet lists every Short and Full header in a readable table.",
                "This matrix is generated from the same sample plan as Internal_Audit_Plan_SAMPLE.xlsx. It is not live evidence and is not from a real organisation.",
            ],
        ),
        (
            "How to switch the header (Short or Full)",
            [
                "Each year sheet has two headers for every column, and you can choose which one is shown.",
                "Short header (default): the control ID and short title, for example \"A.5.1 Policies for information security\".",
                "Full header: the control ID plus an original planning summary of what the requirement covers, and a tag for its theme (Clause, Organisational, People, Physical or Technological) and how it is tested (Central, Local or Physical). These summaries are written for this template. They are not copied from ISO/IEC 27001 and they are not a substitute for the standard.",
                "Recommended switch (Excel, Google Sheets and LibreOffice): on any year sheet, go to cell B2 — Header style — and choose Short or Full from the drop-down. The display header in row 5 updates immediately. Each year sheet has its own B2, so set it on each sheet you are using.",
                "Optional extra in Excel and LibreOffice: the Short and Full source rows (rows 3 and 4) are grouped and hidden. Click the outline + / − control at the left of row 5 to show or hide both source headers at once. If the outline symbols are not visible, unhide rows 3 and 4, or look at the Header text sheet. Google Sheets always honours the B2 drop-down; outline buttons may not appear after an import, but you can still unhide the two source rows.",
                "The first column and rows 1-5 stay frozen as you scroll, so the selector and the display header remain in view.",
            ],
        ),
        (
            "How to read a cell",
            [
                "A coloured cell lists the month(s) and year(s) when that control is planned at that location, for example \"Mar 2027; Mar 2029\".",
                f"\"{NA_CENTRAL}\" (grey, italic) means the control is operated once for the group and is tested only at HQ (UK). The other entities rely on that test.",
                "A blank cell means the control is in scope at that location but is not scheduled in the year (or years) shown on the sheet.",
                "Colour follows the sample priority tier of the control: High (rose), Medium (amber), Standard (green).",
            ],
        ),
        (
            "Where a test is performed",
            [
                "Central controls are tested once, at HQ (UK), desk-based or remotely.",
                "Local controls are tested at all four entities in the same month, remotely where possible.",
                "Physical controls follow the sample visit calendar: Entity FR in April, Entity ES in May, Entity DE in June, and HQ (UK) walk-rounds in September. High-tier physical controls also have an HQ follow-up in March.",
                "There is no Entity FR, Entity DE or Entity ES fieldwork in July or August.",
            ],
        ),
        (
            "Later-year months",
            [
                "Where a control already has a 2027 month, 2028 and 2029 reuse that same month pattern, including the March HQ follow-up for High-tier physical controls.",
                "Standard-tier controls are not in 2027. They are given a later-year month as follows (still inside January-September, with no international work in July or August):",
                "HQ-only (Central): A.5.1, A.5.3, A.5.6, A.8.18, A.8.27, A.8.33 in July; A.5.5, A.5.28, A.8.17, A.8.23, A.8.30, A.8.31, A.8.34 in August.",
                "All entities (Local): A.6.1 and A.6.6 in September.",
                "On-site (Physical): A.7.12 follows the visit calendar in 2028 (April, May, June, September).",
            ],
        ),
        (
            "How to replace the sample data",
            [
                "Start from the Plan tab in Internal_Audit_Plan_SAMPLE.xlsx (or plan.csv), or edit the generator and re-run it. Do not treat these months as live bookings.",
                "Confirm Central, Local and Physical against your Statement of Applicability, then overwrite findings, maturity and dates with your own programme. If you rewrite the Full summaries, keep them in your own words rather than pasting text from the standard.",
                "pip install -r scripts/requirements.txt && python3 scripts/generate_internal_audit_plan.py",
            ],
        ),
    ]

    r = 4
    for heading, bullets in sections:
        cell = ws.cell(r, 1, heading)
        cell.font = Font(name="Calibri", bold=True, size=13, color="FFFFFF")
        cell.fill = HEADER_FILL
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
        r += 1
        for bullet in bullets:
            ws.cell(r, 1, "•").font = BODY_FONT
            body = ws.cell(r, 2, bullet)
            body.font = BODY_FONT
            body.alignment = WRAP
            ws.row_dimensions[r].height = 48 if heading.startswith("How to switch") else 36
            r += 1
        r += 1

    swatch_row = r
    ws.cell(swatch_row, 1, "Swatches").font = Font(name="Calibri", bold=True, color="FFFFFF")
    ws.cell(swatch_row, 1).fill = HEADER_FILL
    for col, label, fill, font_color in (
        (2, "1 - High", HIGH_FILL, "9C2B27"),
        (3, "2 - Medium", MEDIUM_FILL, "8A5A00"),
        (4, "3 - Standard", STANDARD_FILL, "1E6B3A"),
        (5, NA_CENTRAL, NA_FILL, "5B6770"),
        (6, "Header style (B2)", SELECTOR_FILL, "5C4800"),
    ):
        cell = ws.cell(swatch_row, col, label)
        cell.fill = fill
        cell.font = Font(
            name="Calibri",
            bold=True,
            italic=(col == 5),
            color=font_color,
            size=9 if col in {5, 6} else 11,
        )
        cell.alignment = CENTRE
        cell.border = THIN
        ws.column_dimensions[get_column_letter(col)].width = 28 if col in {5, 6} else 16

    ws.column_dimensions["A"].width = 18
    ws.column_dimensions["B"].width = 110
    ws.freeze_panes = "A4"
    ws.oddHeader.left.text = "FICTIONAL SAMPLE DATA — not live evidence"
    ws.oddFooter.left.text = "GRC Power BI dashboard template — Internal Audit Planner — location matrix"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_view.showGridLines = False


def write_matrix_workbook(plan: list[dict]) -> None:
    wb = Workbook()
    wb.properties.title = "Clause and Annex A location matrix 2027-2029 — fictional sample"
    wb.properties.subject = "FICTIONAL SAMPLE DATA — do not use as live evidence"
    wb.properties.creator = "GRC Power BI dashboard template"
    wb.properties.description = (
        "Fictional sample location-by-control internal audit matrix for Example Org. "
        "Every cell is flagged as sample data. It is not a real organisation. "
        "Full headers are original planning summaries, not extracts from ISO/IEC 27001."
    )
    wb.calculation = CalcProperties(calcMode="auto")
    wb.calculation.fullCalcOnLoad = True

    sheets = [
        ("All years", None, "Location matrix — all years 2027-2029 — fictional sample (Example Org)"),
        ("2027", 2027, "Location matrix — 2027 — fictional sample (Example Org)"),
        ("2028", 2028, "Location matrix — 2028 — fictional sample (Example Org)"),
        ("2029", 2029, "Location matrix — 2029 — fictional sample (Example Org)"),
    ]
    first = True
    for name, year, title in sheets:
        if first:
            ws = wb.active
            ws.title = name
            first = False
        else:
            ws = wb.create_sheet(name)
        _write_matrix_sheet(ws, plan, year, title)

    write_header_text_sheet(wb.create_sheet("Header text"), plan)
    write_matrix_key_sheet(wb.create_sheet("Key"))
    OUT_MATRIX_XLSX.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_MATRIX_XLSX)


def _html_escape(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _priority_class(priority: str) -> str:
    if priority.startswith("1"):
        return "matrix-high"
    if priority.startswith("2"):
        return "matrix-medium"
    return "matrix-standard"


def _preview_table(plan: list[dict], year: int | None) -> str:
    lines = [
        '<div class="matrix-scroll">',
        '<table class="matrix-preview">',
        "<thead>",
        "<tr>",
        "<th>Control</th>",
        "<th>Name</th>",
        '<th class="matrix-full-desc">Summary</th>',
        "<th>Priority</th>",
        "<th>Operation</th>",
    ]
    for location in LOCATIONS:
        lines.append(f"<th>{_html_escape(location)}</th>")
    lines.append("</tr>")
    lines.append("</thead>")
    lines.append("<tbody>")
    for row in plan:
        summary = full_description(row)
        title = _html_escape(summary)
        lines.append("<tr>")
        lines.append(
            f'<th scope="row" title="{title}">{_html_escape(row["Control ID"])}</th>'
        )
        lines.append(
            f'<td class="matrix-name" title="{title}">{_html_escape(row["Control / clause name"])}</td>'
        )
        lines.append(f'<td class="matrix-full-desc">{_html_escape(summary)}</td>')
        pri = row["Priority"]
        lines.append(f'<td class="{_priority_class(pri)}">{_html_escape(pri)}</td>')
        lines.append(f'<td>{_html_escape(row["Operation"])}</td>')
        for location in LOCATIONS:
            value = matrix_cell(row, location, year)
            css = ""
            if value == NA_CENTRAL:
                css = ' class="matrix-na"'
            elif value:
                css = f' class="{_priority_class(row["Priority"])}"'
            shown = _html_escape(value).replace("; ", "<br>") if value else ""
            lines.append(f"<td{css}>{shown}</td>")
        lines.append("</tr>")
    lines.append("</tbody>")
    lines.append("</table>")
    lines.append("</div>")
    return "\n".join(lines)


def write_matrix_preview(plan: list[dict]) -> None:
    tabs = [
        ("All years", None),
        ("2027", 2027),
        ("2028", 2028),
        ("2029", 2029),
    ]
    chunks = [
        "<!-- Generated by scripts/generate_internal_audit_plan.py. Do not edit by hand. -->",
        "",
        "The tables below are a transposed view of the workbook: each row is a clause or Annex A control, and each column is a location. Download the Excel file for the wide layout (one column per requirement).",
        "",
        '<div class="matrix-toolbar" markdown="0">',
        '<input type="checkbox" id="matrix-show-full">',
        '<label for="matrix-show-full">Show full descriptions</label>',
        '<span class="matrix-toolbar-hint">Short names are shown by default. Tick the box to add a Summary column, or hover a control name to read the same text. These are original planning summaries, not extracts from ISO/IEC 27001.</span>',
        "</div>",
        "",
    ]
    for label, year in tabs:
        chunks.append(f'=== "{label}"')
        chunks.append("")
        for line in _preview_table(plan, year).splitlines():
            chunks.append(f"    {line}")
        chunks.append("")
    MATRIX_PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    MATRIX_PREVIEW.write_text("\n".join(chunks) + "\n", encoding="utf-8")


def summarise(plan: list[dict], cal: list[dict]) -> None:
    pri = Counter(r["Priority"] for r in plan)
    in_2027 = [r for r in plan if r["2027"] == "Y"]
    print(f"Controls / clauses: {len(plan)}")
    print(f"  Priorities: {dict(pri)}")
    print(f"  In 2027: {len(in_2027)}")
    print(f"  2028 flags: {sum(1 for r in plan if r['2028 cycle'] == 'Y')}")
    print(f"  2029 flags: {sum(1 for r in plan if r['2029 cycle'] == 'Y')}")
    print("  Monthly load:")
    for m in MONTHS:
        items = [r for r in plan if r[m] == "X"]
        print(f"    {m}: {len(items)}")
        if not (13 <= len(items) <= 17):
            print(f"    WARNING: {m} load {len(items)} is outside 13-17")
        if m in {"Jul", "Aug"}:
            bad = [r["Control ID"] for r in items if r["Operation"] in {LOCAL, PHYSICAL}]
            if bad:
                raise SystemExit(f"{m} has international rows: {bad}")
    print(f"  Calendar rows (control-months): {len(cal)}")


def main() -> None:
    if len(CATALOGUE) != 116:
        raise SystemExit(f"Expected 116 rows, got {len(CATALOGUE)}")
    clause_n = sum(1 for cid, *_ in CATALOGUE if not cid.startswith("A."))
    annex_n = sum(1 for cid, *_ in CATALOGUE if cid.startswith("A."))
    if clause_n != 23 or annex_n != 93:
        raise SystemExit(f"Expected 23 clauses and 93 Annex A, got {clause_n} and {annex_n}")
    missing = [cid for cid, *_ in CATALOGUE if cid not in HEADER_SUMMARIES]
    extra = [cid for cid in HEADER_SUMMARIES if cid not in {c for c, *_ in CATALOGUE}]
    if missing or extra:
        raise SystemExit(f"HEADER_SUMMARIES mismatch. Missing: {missing}. Extra: {extra}")

    plan = build_rows()
    cal = calendar_rows(plan)
    summary = load_summary(plan)
    write_workbook(plan, cal, summary)
    _write_csv(OUT_DIR / "plan.csv", PLAN_COLS, plan)
    _write_csv(OUT_DIR / "calendar.csv", CAL_COLS, cal)
    write_matrix_workbook(plan)
    long_rows = matrix_long_rows(plan)
    _write_csv(OUT_MATRIX_CSV, MATRIX_LONG_COLS, long_rows)
    write_matrix_preview(plan)
    write_report_template()
    write_process_template()
    summarise(plan, cal)
    print(f"Wrote {OUT_XLSX}")
    print(f"Wrote {OUT_DIR / 'plan.csv'} and {OUT_DIR / 'calendar.csv'}")
    print(f"Wrote {OUT_MATRIX_XLSX}")
    print(f"Wrote {OUT_MATRIX_CSV}")
    print(f"Wrote {MATRIX_PREVIEW}")
    print(f"Wrote {OUT_REPORT}")
    print(f"Wrote {OUT_PROCESS}")


if __name__ == "__main__":
    main()
