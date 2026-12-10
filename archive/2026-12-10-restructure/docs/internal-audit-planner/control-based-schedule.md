---
comments: true
---

# Control-based schedule (worked example)

[Audit Schedule 2027-2029 formulas (9 Dec 2026)](audit-schedule-formulas.md#9-december-2026-audit-schedule-2027-2029-one-row-per-control-years-stacked)

[Audit report template (Word + Mail Merge)](audit-report-template.md)

This page shows the worked control-based schedule for the fictional Example Org, as tables you can read in a browser. The same data, with live formulas, is in the [control-based workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx). How each formula works is explained on [How it was built](how-it-was-built.md).

The formulas that build a month-by-month schedule for 2027-2029 from the Control Coverage Plan are on [Audit Schedule (Auto) - Excel formulas](audit-schedule-formulas.md).

Each control has one home audit. Each audit has one month, used in 2027, 2028 and 2029. A control is audited in a year when its priority and rotation make it due that year.

## Audit Schedule

One row per audit, in month order. Audits that include FR, DE or ES sites run between January and June or in September.

| Audit | Month | Scope | Controls | High | 2027 | 2028 | 2029 | Reason |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| ISMS: Context (Clause 4) | Jan | UK only | 6 | 0 | 4 | 3 | 3 | ISMS order: context (clause 4) opens the cycle. |
| Data Protection | Jan | UK + FR/DE/ES | 9 | 4 | 7 | 8 | 7 | 4 High controls, so Jan-Apr. Per entity incl. FR/DE/ES (allowed in Jan). |
| Incident Management | Jan | UK only | 1 | 0 | 0 | 1 | 0 | UK only, 1 control; light add-on to balance Jan. |
| ISMS: Leadership (Clause 5) | Feb | UK only | 4 | 0 | 2 | 3 | 2 | ISMS order: leadership straight after context. |
| ISMS: Planning (Clause 6) | Feb | UK only | 3 | 1 | 2 | 2 | 3 | ISMS order: planning/risk early; 1 High. |
| Asset Management and BYOD | Feb | UK + FR/DE/ES | 8 | 6 | 6 | 7 | 7 | 6 High controls (joint most), so Jan-Apr. Per entity incl. FR/DE/ES. |
| Physical Security | Mar | UK + FR/DE/ES | 15 | 6 | 10 | 12 | 11 | 6 High controls and the largest audit (15 controls), so Jan-Apr with its own month. Site visits incl. FR/DE/ES. |
| Information Classification | Mar | UK only | 1 | 0 | 1 | 0 | 0 | UK only, 1 control; light pairing with Physical Security. |
| Local IT | Apr | UK + FR/DE/ES | 8 | 4 | 8 | 6 | 6 | 4 High controls, so Jan-Apr. Site visits incl. FR/DE/ES; kept apart from Physical Security to spread load. |
| Supplier Management | Apr | UK + FR/DE/ES | 5 | 3 | 4 | 4 | 5 | 3 High controls, so Jan-Apr. Per entity incl. FR/DE/ES. |
| ISMS: Support (Clause 7) | May | UK only | 5 | 0 | 3 | 4 | 3 | ISMS order: support after planning; no Highs, so after the High-heavy Jan-Apr block. |
| ISMS: Operation (Clause 8) | May | UK only | 3 | 1 | 3 | 2 | 2 | ISMS order: operation after support; 1 High (Jan-Apr already full). |
| Disaster Recovery | May | UK only | 1 | 0 | 0 | 1 | 1 | UK only, 1 control; balances May. |
| Problem Management | Jun | UK only | 1 | 0 | 1 | 1 | 0 | UK only, 1 control; balances Jun. |
| Client Onboarding and Access Lockdown | Jun | UK only | 3 | 0 | 0 | 3 | 3 | UK only, no Highs; balances Jun. |
| HR Security | Jun | UK + FR/DE/ES | 7 | 0 | 5 | 3 | 3 | No Highs. Per entity incl. FR/DE/ES, so must be Jan-Jun or Sep; Jun is the last pre-summer slot. |
| Cyber and Cryptography | Jul | UK only | 3 | 1 | 3 | 2 | 1 | UK only, so can run in Jul; 1 High (Jan-Apr already full). |
| Client Services Systems | Jul | UK only | 3 | 1 | 1 | 1 | 3 | UK only, so can run in Jul; 1 High (Jan-Apr already full). |
| IT Operations | Jul | UK only | 6 | 0 | 4 | 3 | 3 | UK only, so can run in Jul; no Highs. |
| ISMS: Performance Evaluation (Clause 9) | Aug | UK only | 3 | 0 | 2 | 2 | 1 | ISMS order: performance evaluation incl. management review (9.3) in Aug-Sep. |
| ISMS: Internal Audit (Clause 9.2) | Aug | UK only | 2 | 0 | 1 | 0 | 2 | ISMS order: internal audit (9.2) in Aug-Sep, once most of the year's audits are done. |
| Software Engineering | Aug | UK only | 8 | 1 | 4 | 3 | 4 | UK only, so can run in Aug; 1 High (Jan-Apr already full). |
| ISMS: Improvement (Clause 10) | Sep | UK only | 2 | 0 | 1 | 1 | 2 | ISMS order: improvement (clause 10) closes the cycle. |
| Project Management | Sep | UK only | 1 | 0 | 0 | 1 | 1 | UK only, 1 control; balances Sep. |
| IT Applications | Sep | UK only | 8 | 1 | 6 | 5 | 4 | UK only; 1 High (Jan-Apr already full); balances Sep. |

## Control Coverage Plan

One row per clause and Annex A control, in standard order. The year columns show the month in which the control is audited; a blank cell means it is not due that year.

| Control | Name | Priority | Frequency | Tested in | 2027 | 2028 | 2029 | Times |
| --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 4.1 | Understanding the organisation and its context | Medium | 2 in 3 years | ISMS: Context (Clause 4) | Jan | Jan |  | 2 |
| 4.2 | Understanding the needs and expectations of interested parties | Medium | 2 in 3 years | ISMS: Context (Clause 4) |  | Jan | Jan | 2 |
| 4.3 | Determining the scope of the ISMS | Medium | 2 in 3 years | ISMS: Context (Clause 4) | Jan |  | Jan | 2 |
| 4.4 | Information security management system | Medium | 2 in 3 years | ISMS: Context (Clause 4) | Jan | Jan |  | 2 |
| 5.1 | Leadership and commitment | Medium | 2 in 3 years | ISMS: Leadership (Clause 5) |  | Feb | Feb | 2 |
| 5.2 | Policy | Medium | 2 in 3 years | ISMS: Leadership (Clause 5) | Feb |  | Feb | 2 |
| 5.3 | Organisational roles, responsibilities and authorities | Medium | 2 in 3 years | ISMS: Leadership (Clause 5) | Feb | Feb |  | 2 |
| 6.1 | Actions to address risks and opportunities | High | Every year | ISMS: Planning (Clause 6) | Feb | Feb | Feb | 3 |
| 6.2 | Information security objectives and planning to achieve them | Medium | 2 in 3 years | ISMS: Planning (Clause 6) |  | Feb | Feb | 2 |
| 6.3 | Planning of changes | Medium | 2 in 3 years | ISMS: Planning (Clause 6) | Feb |  | Feb | 2 |
| 7.1 | Resources | Medium | 2 in 3 years | ISMS: Support (Clause 7) | May | May |  | 2 |
| 7.2 | Competence | Medium | 2 in 3 years | ISMS: Support (Clause 7) |  | May | May | 2 |
| 7.3 | Awareness | Medium | 2 in 3 years | ISMS: Support (Clause 7) | May |  | May | 2 |
| 7.4 | Communication | Medium | 2 in 3 years | ISMS: Support (Clause 7) | May | May |  | 2 |
| 7.5 | Documented information | Medium | 2 in 3 years | ISMS: Support (Clause 7) |  | May | May | 2 |
| 8.1 | Operational planning and control | Medium | 2 in 3 years | ISMS: Operation (Clause 8) | May |  | May | 2 |
| 8.2 | Information security risk assessment | High | Every year | ISMS: Operation (Clause 8) | May | May | May | 3 |
| 8.3 | Information security risk treatment | Medium | 2 in 3 years | ISMS: Operation (Clause 8) | May | May |  | 2 |
| 9.1 | Monitoring, measurement, analysis and evaluation | Medium | 2 in 3 years | ISMS: Performance Evaluation (Clause 9) |  | Aug | Aug | 2 |
| 9.2 | Internal audit | Medium | 2 in 3 years | ISMS: Internal Audit (Clause 9.2) | Aug |  | Aug | 2 |
| 9.3 | Management review | Medium | 2 in 3 years | ISMS: Performance Evaluation (Clause 9) | Aug | Aug |  | 2 |
| 10.1 | Continual improvement | Medium | 2 in 3 years | ISMS: Improvement (Clause 10) |  | Sep | Sep | 2 |
| 10.2 | Nonconformity and corrective action | Medium | 2 in 3 years | ISMS: Improvement (Clause 10) | Sep |  | Sep | 2 |
| A.5.1 | Policies for information security | Low | Once in 3 years | Cyber and Cryptography | Jul |  |  | 1 |
| A.5.2 | Information security roles and responsibilities | Medium | 2 in 3 years | Cyber and Cryptography | Jul | Jul |  | 2 |
| A.5.3 | Segregation of duties | High | Every year | Cyber and Cryptography | Jul | Jul | Jul | 3 |
| A.5.4 | Management responsibilities | Low | Once in 3 years | ISMS: Leadership (Clause 5) |  | Feb |  | 1 |
| A.5.5 | Contact with authorities | Low | Once in 3 years | ISMS: Context (Clause 4) |  |  | Jan | 1 |
| A.5.6 | Contact with special interest groups | Low | Once in 3 years | ISMS: Context (Clause 4) | Jan |  |  | 1 |
| A.5.7 | Threat intelligence | Low | Once in 3 years | Physical Security |  | Mar |  | 1 |
| A.5.8 | Information security in project management | Medium | 2 in 3 years | Project Management |  | Sep | Sep | 2 |
| A.5.9 | Inventory of information and other associated assets | High | Every year | Asset Management and BYOD | Feb | Feb | Feb | 3 |
| A.5.10 | Acceptable use of information and other associated assets | High | Every year | Asset Management and BYOD | Feb | Feb | Feb | 3 |
| A.5.11 | Return of assets | Low | Once in 3 years | Asset Management and BYOD |  |  | Feb | 1 |
| A.5.12 | Classification of information | High | Every year | Data Protection | Jan | Jan | Jan | 3 |
| A.5.13 | Labelling of information | High | Every year | Data Protection | Jan | Jan | Jan | 3 |
| A.5.14 | Information transfer | Low | Once in 3 years | Information Classification | Mar |  |  | 1 |
| A.5.15 | Access control | High | Every year | Local IT | Apr | Apr | Apr | 3 |
| A.5.16 | Identity management | High | Every year | Asset Management and BYOD | Feb | Feb | Feb | 3 |
| A.5.17 | Authentication information | Medium | 2 in 3 years | Local IT | Apr |  | Apr | 2 |
| A.5.18 | Access rights | Medium | 2 in 3 years | Local IT | Apr | Apr |  | 2 |
| A.5.19 | Information security in supplier relationships | Medium | 2 in 3 years | Supplier Management |  | Apr | Apr | 2 |
| A.5.20 | Addressing information security within supplier agreements | High | Every year | Supplier Management | Apr | Apr | Apr | 3 |
| A.5.21 | Managing information security in the ICT supply chain | High | Every year | Supplier Management | Apr | Apr | Apr | 3 |
| A.5.22 | Monitoring, review and change management of supplier services | Medium | 2 in 3 years | Supplier Management | Apr |  | Apr | 2 |
| A.5.23 | Information security for use of cloud services | High | Every year | Supplier Management | Apr | Apr | Apr | 3 |
| A.5.24 | Information security incident management planning and preparation | Medium | 2 in 3 years | Data Protection | Jan | Jan |  | 2 |
| A.5.25 | Assessment and decision on information security events | Medium | 2 in 3 years | Data Protection |  | Jan | Jan | 2 |
| A.5.26 | Response to information security incidents | Medium | 2 in 3 years | Local IT | Apr |  | Apr | 2 |
| A.5.27 | Learning from information security incidents | Medium | 2 in 3 years | Problem Management | Jun | Jun |  | 2 |
| A.5.28 | Collection of evidence | Low | Once in 3 years | Incident Management |  | Jan |  | 1 |
| A.5.29 | Information security during disruption | Medium | 2 in 3 years | Disaster Recovery |  | May | May | 2 |
| A.5.30 | ICT readiness for business continuity | High | Every year | IT Applications | Sep | Sep | Sep | 3 |
| A.5.31 | Legal, statutory, regulatory and contractual requirements | Medium | 2 in 3 years | Data Protection | Jan |  | Jan | 2 |
| A.5.32 | Intellectual property rights | Medium | 2 in 3 years | Data Protection | Jan | Jan |  | 2 |
| A.5.33 | Protection of records | High | Every year | Data Protection | Jan | Jan | Jan | 3 |
| A.5.34 | Privacy and protection of PII | High | Every year | Data Protection | Jan | Jan | Jan | 3 |
| A.5.35 | Independent review of information security | Low | Once in 3 years | ISMS: Internal Audit (Clause 9.2) |  |  | Aug | 1 |
| A.5.36 | Compliance with policies, rules and standards for information security | Low | Once in 3 years | ISMS: Performance Evaluation (Clause 9) | Aug |  |  | 1 |
| A.5.37 | Documented operating procedures | Medium | 2 in 3 years | Client Onboarding and Access Lockdown |  | Jun | Jun | 2 |
| A.6.1 | Screening | Medium | 2 in 3 years | HR Security | Jun |  | Jun | 2 |
| A.6.2 | Terms and conditions of employment | Medium | 2 in 3 years | HR Security | Jun | Jun |  | 2 |
| A.6.3 | Information security awareness, education and training | Medium | 2 in 3 years | Data Protection |  | Jan | Jan | 2 |
| A.6.4 | Disciplinary process | Medium | 2 in 3 years | HR Security | Jun |  | Jun | 2 |
| A.6.5 | Responsibilities after termination or change of employment | Medium | 2 in 3 years | HR Security | Jun | Jun |  | 2 |
| A.6.6 | Confidentiality or non-disclosure agreements | Low | Once in 3 years | HR Security |  | Jun |  | 1 |
| A.6.7 | Remote working | Low | Once in 3 years | HR Security |  |  | Jun | 1 |
| A.6.8 | Information security event reporting | Low | Once in 3 years | HR Security | Jun |  |  | 1 |
| A.7.1 | Physical security perimeters | Medium | 2 in 3 years | Physical Security |  | Mar | Mar | 2 |
| A.7.2 | Physical entry | Medium | 2 in 3 years | Physical Security | Mar |  | Mar | 2 |
| A.7.3 | Securing offices, rooms and facilities | High | Every year | Physical Security | Mar | Mar | Mar | 3 |
| A.7.4 | Physical security monitoring | High | Every year | Physical Security | Mar | Mar | Mar | 3 |
| A.7.5 | Protecting against physical and environmental threats | Medium | 2 in 3 years | Physical Security | Mar | Mar |  | 2 |
| A.7.6 | Working in secure areas | Medium | 2 in 3 years | Physical Security |  | Mar | Mar | 2 |
| A.7.7 | Clear desk and clear screen | High | Every year | Physical Security | Mar | Mar | Mar | 3 |
| A.7.8 | Equipment siting and protection | High | Every year | Physical Security | Mar | Mar | Mar | 3 |
| A.7.9 | Security of assets off-premises | Medium | 2 in 3 years | Physical Security | Mar |  | Mar | 2 |
| A.7.10 | Storage media | High | Every year | Physical Security | Mar | Mar | Mar | 3 |
| A.7.11 | Supporting utilities | Medium | 2 in 3 years | Physical Security | Mar | Mar |  | 2 |
| A.7.12 | Cabling security | Low | Once in 3 years | Physical Security |  | Mar |  | 1 |
| A.7.13 | Equipment maintenance | High | Every year | Physical Security | Mar | Mar | Mar | 3 |
| A.7.14 | Secure disposal or re-use of equipment | Low | Once in 3 years | Physical Security |  |  | Mar | 1 |
| A.8.1 | User endpoint devices | High | Every year | Asset Management and BYOD | Feb | Feb | Feb | 3 |
| A.8.2 | Privileged access rights | Low | Once in 3 years | IT Applications | Sep |  |  | 1 |
| A.8.3 | Information access restriction | Medium | 2 in 3 years | Client Onboarding and Access Lockdown |  | Jun | Jun | 2 |
| A.8.4 | Access to source code | Low | Once in 3 years | Software Engineering |  | Aug |  | 1 |
| A.8.5 | Secure authentication | Low | Once in 3 years | Client Services Systems |  |  | Jul | 1 |
| A.8.6 | Capacity management | Medium | 2 in 3 years | IT Applications | Sep |  | Sep | 2 |
| A.8.7 | Protection against malware | Low | Once in 3 years | IT Operations | Jul |  |  | 1 |
| A.8.8 | Management of technical vulnerabilities | High | Every year | Asset Management and BYOD | Feb | Feb | Feb | 3 |
| A.8.9 | Configuration management | High | Every year | Local IT | Apr | Apr | Apr | 3 |
| A.8.10 | Information deletion | High | Every year | Local IT | Apr | Apr | Apr | 3 |
| A.8.11 | Data masking | Medium | 2 in 3 years | Local IT | Apr | Apr |  | 2 |
| A.8.12 | Data leakage prevention | High | Every year | Asset Management and BYOD | Feb | Feb | Feb | 3 |
| A.8.13 | Information backup | Low | Once in 3 years | Asset Management and BYOD |  | Feb |  | 1 |
| A.8.14 | Redundancy of information processing facilities | Medium | 2 in 3 years | IT Operations |  | Jul | Jul | 2 |
| A.8.15 | Logging | Low | Once in 3 years | Client Services Systems |  |  | Jul | 1 |
| A.8.16 | Monitoring activities | Medium | 2 in 3 years | IT Applications | Sep |  | Sep | 2 |
| A.8.17 | Clock synchronisation | Low | Once in 3 years | IT Operations | Jul |  |  | 1 |
| A.8.18 | Use of privileged utility programs | Low | Once in 3 years | IT Applications |  | Sep |  | 1 |
| A.8.19 | Installation of software on operational systems | Medium | 2 in 3 years | IT Operations | Jul | Jul |  | 2 |
| A.8.20 | Networks security | High | Every year | Local IT | Apr | Apr | Apr | 3 |
| A.8.21 | Security of network services | Medium | 2 in 3 years | IT Operations |  | Jul | Jul | 2 |
| A.8.22 | Segregation of networks | Medium | 2 in 3 years | IT Operations | Jul |  | Jul | 2 |
| A.8.23 | Web filtering | Medium | 2 in 3 years | IT Applications | Sep | Sep |  | 2 |
| A.8.24 | Use of cryptography | High | Every year | Software Engineering | Aug | Aug | Aug | 3 |
| A.8.25 | Secure development life cycle | High | Every year | Client Services Systems | Jul | Jul | Jul | 3 |
| A.8.26 | Application security requirements | Medium | 2 in 3 years | IT Applications |  | Sep | Sep | 2 |
| A.8.27 | Secure system architecture and engineering principles | Low | Once in 3 years | Software Engineering |  |  | Aug | 1 |
| A.8.28 | Secure coding | Medium | 2 in 3 years | Software Engineering | Aug |  | Aug | 2 |
| A.8.29 | Security testing in development and acceptance | Medium | 2 in 3 years | IT Applications | Sep | Sep |  | 2 |
| A.8.30 | Outsourced development | Medium | 2 in 3 years | Client Onboarding and Access Lockdown |  | Jun | Jun | 2 |
| A.8.31 | Separation of development, test and production environments | Low | Once in 3 years | Software Engineering | Aug |  |  | 1 |
| A.8.32 | Change management | Low | Once in 3 years | Software Engineering |  | Aug |  | 1 |
| A.8.33 | Test information | Low | Once in 3 years | Software Engineering |  |  | Aug | 1 |
| A.8.34 | Protection of information systems during audit testing | Low | Once in 3 years | Software Engineering | Aug |  |  | 1 |

## Coverage summary

| Year | Controls audited | High | Medium | Low |
| --- | ---: | ---: | ---: | ---: |
| 2027 | 78 | 29 | 39 | 10 |
| 2028 | 78 | 29 | 40 | 9 |
| 2029 | 77 | 29 | 39 | 9 |
| Total | 233 | | | |

Coverage after three years: **116 of 116** controls.

Controls audited per month:

| Month | 2027 | 2028 | 2029 | Audits |
| --- | ---: | ---: | ---: | ---: |
| Jan | 11 | 12 | 10 | 3 |
| Feb | 10 | 12 | 12 | 3 |
| Mar | 11 | 12 | 11 | 2 |
| Apr | 12 | 10 | 11 | 2 |
| May | 6 | 7 | 6 | 3 |
| Jun | 6 | 7 | 6 | 3 |
| Jul | 8 | 6 | 7 | 3 |
| Aug | 7 | 5 | 7 | 3 |
| Sep | 7 | 7 | 7 | 3 |

Checks (all should be zero):

| Check | Result |
| --- | ---: |
| Due controls with no month | 0 |
| Controls never audited in 2027-2029 | 0 |
| FR/DE/ES audits in July or August | 0 |
| High controls not due every year | 0 |

## The working behind it

- **Previous Findings** holds 255 fictional results from 2024-2026 (audit IDs EX-24-001 onwards). Each row is one control tested in one audit, with a result: MEETS, OFI, MINNC, TRAIL or MAJNC.
- **Control List** counts each control's NCs, trails and OFIs and sets the priority: any NC or trail is High; otherwise any OFI, or a clause, is Medium; otherwise Low. Three controls have a manual override. Result: 29 High, 59 Medium, 28 Low.
- A rotation number (a running count of Medium or Low rows, modulo 3) spreads Medium controls over two of the three years and Low controls over one, so each year carries a similar load.
- Each control has one **home audit**. The workbook suggests one (the audit that tested it most often) and the final choice is an input. Clauses go to the ISMS audits; local controls go to audits with no site in the name.
- The **Audit Schedule** gives each audit one month. The **Audit month** on the Control List is an XLOOKUP of the home audit, and the Control Coverage Plan shows that month in each year the control is due.
- The **Checks** tab in the workbook repeats the checks above with live formulas.
