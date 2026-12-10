---
comments: true
purpose: Run each control-audit the same way, from plan approval to verified closure.
roles: [auditor, grc, owner]
inputs: The approved audit plan, the report template and the findings tracker.
outputs: Issued reports, logged findings and trails, and closure records.
tools: Word, Excel.
downloads: [Internal_Audit_Process_TEMPLATE.docx, Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx]
next: {title: Audit report template, url: audit-report-template.md}
---

# Audit process

The [process template](../downloads/Internal_Audit_Process_TEMPLATE.docx) is a generic, control-based internal audit procedure in Word. Square brackets mark fields to complete for your organisation. It matches the [audit report template](audit-report-template.md), the [findings tracker](../track/findings-tracker.md) and the [timescales](timescales.md).

This is a template, not certification advice. Keep your own document control, legal review and management approval.

## The five steps

The process runs plan → audit and evidence → report → follow-up → closure.

| Step | What happens | Records |
| --- | --- | --- |
| 1. Planning | Every clause and every applicable Annex A control is scheduled on its own line in a three-year cycle, by the [method](../plan/method.md). The plan is approved by the governance forum. Any audit that is moved or put on hold is re-booked in the same cycle, with the reason recorded. Auditors are chosen for objectivity (see below). | Approved plan; auditor matrix |
| 2. Audit and evidence | Before fieldwork the auditor fills in the Control Test Record: criteria, test, population and sample. Evidence comes from interview, document review, system inspection, observation or re-performance. The [auditee guide](auditee-guide.md) tells control owners what to prepare. | Control Test Record; evidence list |
| 3. Reporting | One report per control-audit, named `[reference] - [audit title] - [date]`, where the reference is the entity code and a sequential number (for example `HQ018` or `EA018`). Each control gets one result code. The report is issued within an agreed number of working days of the last fieldwork session (the template suggests 20). | Issued report |
| 4. Logging and follow-up | Findings go into the findings tracker with their `Audit_ID` and result code. Audit trails go on its Audit Trails tab with an owner and a follow-up audit. The Audit Log records that the report was issued. | Tracker rows |
| 5. Closure | A finding is closed only after the auditor has verified that the fix works. See [follow-up and closure](follow-up-and-closure.md). | Verified_By, Verified_Date |

## Finding classification

The report, the process and the tracker use the same definitions. They are in the [glossary](../start-here/glossary.md); the codes and their dashboard mapping are on [finding codes and mapping](../track/finding-codes.md).

- **Major NC**: a situation that raises significant doubt about the ISMS's ability to achieve its intended outcomes, a systemic failure, or several related minor NCs.
- **Minor NC**: a single, isolated failure to meet a requirement that does not significantly affect that ability.
- **OFI**: an improvement that would strengthen a control that already meets the requirement.
- **Observation**: a condition that does not breach a requirement yet but could lead to an NC. No formal corrective action; the owner records a response and the point is re-checked at the next audit.

## Auditor competence and independence

Clause 9.2.2 requires auditors who are objective and impartial and who do not audit their own work. Keep a simple matrix: one row per auditor, one column per audit, and mark who may audit what. The example below is fictional.

| Auditor | Competence (training, experience) | Own areas (may not audit) | ISMS clause audits | Technical audits (A.8) | Physical and local | Data Protection |
| --- | --- | --- | --- | --- | --- | --- |
| Auditor 1 (audit lead) | Lead auditor course; 5 years | The audit programme (9.2) | Yes, except 9.2 | Yes | Yes | Yes |
| Auditor 2 | Internal auditor course; cloud certification | IT Operations, IT Applications | Yes | Yes, except IT Operations and IT Applications | Yes | No (training due) |
| Auditor 3 | Internal auditor course; privacy qualification | Data Protection | Yes | No | Yes | No (own area) |
| External reviewer | Independent consultant | None | 9.2 only | — | — | — |

Rules of thumb:

- The auditor of **clause 9.2** must not be the person who runs the audit programme.
- Record the matrix check in the plan (an "Auditor" column per audit), and re-check it when people change role.
- Record training and observed audits, and review competence once a year.

## Three-year overview colours

If you keep a heat map or three-year overview alongside the plan, use the report's colour key so both read the same. Always show the code as text as well as the colour.

| Colour | Meaning |
| --- | --- |
| Green | `MEETS` |
| Yellow | `OBS` or `OFI` |
| Orange | `MINNC` |
| Red | `MAJNC` |
| Purple | `TRAIL` (outstanding audit trail) |

## Recurring operational checks

A monthly clear-desk or clear-screen check (or similar) is an operational process, not an audit. Its results feed the planned audit of the related control (for example A.7.7), but they do not replace it.

## Decisions to make for your organisation

- The report issue timescale (20 working days is a proposal).
- Whether Observation is a formal finding type, or stays a narrative note.
- Who owns an audit trail after the report is issued (auditor, auditee or the information security function). Someone named must own it.
- Whether the first cycle covers all three years, or only the first year as a trial, with 2028 and 2029 held as a forecast.
