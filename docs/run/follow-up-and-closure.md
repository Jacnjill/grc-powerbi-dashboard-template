---
comments: true
purpose: Follow up findings and audit trails, verify fixes and close them properly.
roles: [auditor, grc, owner]
inputs: The issued report and the findings tracker.
outputs: Verified, closed findings; followed-up trails; an updated plan.
tools: Excel (the findings tracker).
downloads: [Findings_Tracker_TEMPLATE.xlsx]
next: {title: Timescales, url: timescales.md}
---

# Follow-up and closure

A finding is closed when the auditor has seen evidence that the fix works, not when the owner says it is done. This page is the procedure. The dates come from [timescales](timescales.md); the records go in the [findings tracker](../track/findings-tracker.md).

## Procedure

1. **Log.** Within a week of issuing the report, add each NC, OFI and observation to the tracker's **Internal Audit Findings** tab with its `Audit_ID` and `Result_Code`. Add each `TRAIL` to the **Audit Trails** tab. Fill `Report_Issued` and `Overall_Result` on the **Audit Log**.
2. **Agree the response.** The owner sends a correction (NCs, 1 month) and a corrective action plan with root cause (NCs, 30 days). For an OFI the owner gives a plan or a reasoned decision not to proceed; for an observation, a short response.
3. **Track.** Set `Status` to *In Progress* once work starts. Review open and overdue findings monthly (the dashboard's Ownership page lists them by owner and line manager).
4. **Verify.** When the owner reports the fix complete, the auditor checks the evidence: the fix exists, it addresses the root cause, and it has operated for long enough to show it works (for example, one full review cycle). Record `Verified_By` and `Verified_Date`.
5. **Close.** Set `Status` to *Closed* and fill `Closed_Date`. Close only when step 4 is done.
6. **Re-test.** The next audit of the control (`Retest_Month`) re-tests it. If the problem has returned, raise a new finding that references the old one.

## Audit trails

An audit trail is a point the auditor could not finish, often a related control (for example, a supplier's incident response times seen during an incident-management audit).

The Audit Trails tab records the trail ID, the Audit ID it came from, the control and related control, the entity, the topic, where it will be followed up (`Follow_Up_In`, usually the related control's home audit) and the status (*Open*, *Scheduled*, *Closed*).

- Every trail has a named owner and a follow-up audit.
- A trail raises the control's priority in the next plan (it counts with NCs in the planner).
- Close a trail only when the follow-up audit has covered it. If the follow-up finds a problem, it becomes a finding in that audit.

## What not to do

- Do not close a finding "to a degree". Either the fix is verified or the finding stays open, perhaps with a revised date.
- Do not close a finding administratively because the owner has left. Re-assign it.
- Do not close a finding because a risk has been raised for it. The risk and the finding are tracked separately (see [risk-candidate rules](../track/risk-candidate-rules.md#promoting-a-candidate-governance)).

If any of these happen anyway, flag the row in the Description and re-test the control at its next audit.

## Feeding the next plan

At the annual plan review, copy the year's results into the plan's **Previous Findings** tab: one row per control tested, with its result code. Open NCs and trails make the control High next year; OFIs make it at least Medium.
