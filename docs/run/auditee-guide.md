---
comments: true
purpose: Tell control owners what an internal audit involves, what to prepare and how to respond to findings.
roles: [owner, engineer, smb]
inputs: The audit notice, with the controls and month.
outputs: A short audit, with evidence ready and responses on time.
tools: None.
next: {title: Technical evidence guide, url: technical-evidence-guide.md}
---

# Auditee guide

You have been told that one of your controls will be audited. This page explains what happens and how to make it quick. Share it with anyone who will be interviewed.

An internal audit checks that a control is designed sensibly and works in practice. It is not a test of you personally, and finding a problem now is far better than the certification body finding it later.

## Before the audit

You will normally hear about the audit a few weeks ahead. The [location matrix](../plan/location-matrix.md) and the plan show which controls are tested at your location and when.

1. **Read the control.** Know what your control is meant to achieve and which policy or procedure describes it.
2. **Gather evidence.** The auditor will usually ask for the items below. Have them ready, with names and dates.
3. **Say who else is involved.** If part of the control is run by another team or a supplier, tell the auditor early.
4. **Check last time's findings.** Open findings or trails on the same control will be followed up.

## Evidence by Annex A theme

The table lists typical evidence. The auditor will pick a sample, so you do not need everything for the whole year, but you do need to be able to produce it.

| Theme | Typical evidence |
| --- | --- |
| Organisational (A.5) | The policy or procedure (with version and approval), registers (assets, suppliers, legal requirements), meeting minutes, review records, supplier contracts and assessments, incident records and post-incident reviews. |
| People (A.6) | Screening records for a sample of joiners, signed terms and confidentiality agreements, awareness training records, disciplinary process, leaver checklists, remote-working approvals. |
| Physical (A.7) | Visitor logs, access-badge lists and reviews, CCTV and alarm maintenance records, clear-desk check results, equipment disposal certificates, maintenance logs. The auditor will also walk the site. |
| Technological (A.8) | System exports and screenshots: user and privileged access lists with review evidence, MFA configuration, patch and vulnerability reports, backup and restore test results, logging and monitoring configuration, change records. See the [technical evidence guide](technical-evidence-guide.md). |

Good evidence is **dated**, **complete** (the whole population, not a hand-picked few) and **traceable** (the system or repository it came from, and its version).

## During the audit

- The auditor will interview you, look at records, and may watch the control operate or re-perform it.
- Answer what is asked; it is fine to say "I don't know, I'll find out".
- If the auditor raises a concern, ask them to explain the requirement. You will see the draft findings before the report is issued.

## After the audit

The report has one result per control: meets the requirement, observation, opportunity for improvement (OFI), minor or major nonconformity (NC), or an audit trail to follow up. The [glossary](../start-here/glossary.md) defines each.

| If you get | You need to send | By |
| --- | --- | --- |
| A nonconformity | A **correction** (the immediate fix) and a **corrective action plan** (root cause, actions, owner, date) | Correction 1 month; plan 30 days; closure 3 months (major) or 6 months (minor) |
| An OFI | A plan, or a reasoned decision not to proceed | Closure 6 months |
| An observation | A short response | With your plan |

Full details are on the [timescales](timescales.md) page. When your fix is in place, send the evidence to the auditor; the finding closes only after they have checked it (see [follow-up and closure](follow-up-and-closure.md)).

## Root cause in one paragraph

Ask "why" until you reach something you can change: a missing step in a procedure, an unclear owner, a tool that does not enforce the rule. "Human error" is rarely the root cause; ask why the error was possible. The corrective action should fix that cause, so the problem cannot come back.
