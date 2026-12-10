---
comments: true
purpose: Help security engineers supply evidence for the technological controls (A.8) efficiently, and turn findings into tickets.
roles: [engineer, auditor, owner]
inputs: The controls due this year and their priority.
outputs: Repeatable evidence exports and findings tracked as backlog items.
tools: Your own platforms (identity, endpoint, vulnerability, logging, cloud, ticketing).
downloads: [Internal_Audit_Plan_Control_Based_SAMPLE.xlsx]
next: {title: Follow-up and closure, url: follow-up-and-closure.md}
---

# Technical evidence guide

Annex A.8 has 34 technological controls. In the default plan, the ones with open NCs or trails are **High** and are audited every year. Check the **Control Coverage Plan** tab of the [plan workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx) (or the [worked schedule](../plan/worked-schedule.md)) for each control's priority, home audit and month. The **Priority reason** column on the Control List says why.

## Evidence that can be automated

Most technical evidence can be produced by a saved query or a scheduled export. Set these up once, and an audit becomes a matter of running them. The table gives ideas for the controls most often sampled.

| Control | Evidence | How to automate |
| --- | --- | --- |
| A.8.2 Privileged access rights | List of privileged accounts, with owner and last review date | Directory or PAM export; quarterly review ticket with the export attached |
| A.8.5 Secure authentication | MFA enforcement settings and exceptions, with expiry dates | Identity-provider policy export; report of users without MFA |
| A.8.7 Protection against malware | Endpoint protection coverage and status | Endpoint console report: devices without an agent or with stale definitions |
| A.8.8 Management of technical vulnerabilities | Open vulnerabilities by severity and age, against your SLA | Scanner report filtered to overdue items; trend over the period |
| A.8.9 Configuration management | Baseline definitions and drift reports | Configuration-management or cloud-posture tool export |
| A.8.13 Information backup | Backup job success rates and a restore test record | Backup console report; restore test ticket with evidence |
| A.8.15 Logging | Log sources onboarded, retention settings | SIEM source list and retention configuration export |
| A.8.16 Monitoring activities | Alerts raised and handled in the period | SIEM or SOC case report, with response times |
| A.8.20–A.8.22 Network security and segregation | Firewall rule reviews, network diagrams with dates | Rule-base review ticket; change records |
| A.8.24 Use of cryptography | Certificate inventory and expiry, encryption settings | Certificate-management export; storage encryption report |
| A.8.25–A.8.29 Secure development and testing | Pipeline security checks, test results, code review records | CI/CD reports: SAST/DAST results, merge-request approvals |
| A.8.32 Change management | Sample of changes with approval and test evidence | Change-ticket query for the period |

Keep each export with its date, the query or report name, and the system it came from: the report's evidence list asks for name, system or repository, and version.

## Turning a finding into a ticket

When a finding is raised against a control you run, create a ticket in your backlog and link it to the tracker row. Use these fields so the two stay in step:

| Ticket field | From the tracker |
| --- | --- |
| Title | `Finding_ID` and `Finding_Title` |
| Description | `Description`, `Root_Cause`, and a link to the report (`Audit_ID`) |
| Priority | `Severity` (Critical, High, Medium, Low) |
| Due date | `Correction_Due` for the immediate fix; `Target_Date` for the corrective action |
| Assignee | `Owner_Name` |
| Labels | `Control_ID`, `Entity`, `Risk_Theme_ID` |
| Done when | The evidence the auditor needs to verify the fix (agree it up front) |

Put the ticket key in the tracker's Description, so the auditor can follow it. Close the ticket when the work is done, but leave the finding open until the auditor has verified it (see [follow-up and closure](follow-up-and-closure.md)).
