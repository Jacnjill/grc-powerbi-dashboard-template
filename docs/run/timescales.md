---
comments: true
purpose: Every response and closure deadline in one place, for auditors, auditees and the tracker.
roles: [owner, auditor, grc, engineer]
inputs: The report date.
outputs: Due dates for corrections, corrective action plans and closure.
tools: None; the findings tracker calculates the dates.
downloads: [Findings_Tracker_TEMPLATE.xlsx]
next: {title: Follow-up and closure, url: follow-up-and-closure.md}
---

# Timescales

These are the kit's default timescales. The audit report template, the process template and the [findings tracker](../track/findings-tracker.md) all use them. If you change one, change it in all three (in the tracker, edit the **Code Map** tab).

All dates run from the **report date** unless stated.

| What | Applies to | Due | Tracker column |
| --- | --- | --- | --- |
| Report issued | Every control-audit | Within 20 working days of the last fieldwork session (a proposal; set your own) | Audit Log: `Report_Issued` |
| Correction (fix the symptom) | Major and minor NCs | 1 month | `Correction_Due` |
| Corrective action plan (CAP: root cause and actions) | Major and minor NCs | 30 days | `CAP_Due` |
| Closure of a major NC | `MAJNC` | 3 months | `Target_Date` |
| Closure of a minor NC | `MINNC` | 6 months | `Target_Date` |
| Closure of an OFI | `OFI` | 6 months | `Target_Date` |
| OFI still open after 1 year | `OFI` | A revised deadline, or a recorded decision not to proceed | `Target_Date`, Description |
| Owner response to an observation | `OBS` | With the CAP for the same report (no closure date) | — |
| Re-check of an observation or trail | `OBS`, `TRAIL` | At the next audit of the control | `Retest_Month`; Audit Trails: `Follow_Up_In` |
| Verification of effectiveness | NCs and OFIs | Before the finding is closed, and at the latest at the next audit of the control | `Verified_By`, `Verified_Date` |

The tracker calculates `Correction_Due`, `CAP_Due` and `Target_Date` for you. For example, a minor NC in a report dated 29 January 2027 has a correction and CAP due on 28 February 2027 and a target date of 29 July 2027.

## Extending a deadline

A deadline can move once, for a reason, with the agreement of the auditor (or the information security function, if you prefer). Record the new date in `Target_Date`, and keep the reason and the original date in the Description. The dashboard measures *% closed on time* against the current target date, so frequent extensions hide slow change: review them at the management review.

## Where the numbers come from

ISO/IEC 27001 does not set timescales; clause 10.2 requires that nonconformities are dealt with and corrective action is effective. Certification bodies commonly expect major NCs to be resolved within about three months; the rest are a reasonable default for an internal programme. Agree your own and write them into the process.
