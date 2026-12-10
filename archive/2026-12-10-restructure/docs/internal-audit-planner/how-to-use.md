---
comments: true
---

# How to use the template

Work from a copy of the [sample workbook](downloads.md) or the [location matrix](location-matrix.md). Keep the original as a reference. Every sample row is flagged *Fictional sample* and should be replaced before the plan is used in anger.

The seven steps are: confirm the control list and operating model; plug in findings, trails and missed audits; plug in maturity; re-apply the priority rules; schedule the first year; assign people and set status; agree the plan and keep it current.

## Confirm the control list and operating model

Start with your Statement of Applicability and ISMS scope.

- Keep all 23 clauses (4.1–10.2). Add or remove Annex A rows only to match what is applicable.
- Set **Operation** to Central, Local or Physical for each row, and update **Entities in scope**.
- If a control is excluded, either remove the row and record the exclusion, or keep the row and mark its status clearly so it is not silently skipped.

## Plug in findings, trails and missed audits

From your findings register or Continual Improvement Plan, overwrite **Priority rationale** and **Sample prior coverage** with live references. Look for:

- Open nonconformities, by control and entity.
- Outstanding audit trails (points not yet verified by an auditor).
- Audits that were missed, deferred, put on hold, or whose report was never issued.
- Findings closed pending re-test, closed only “to a degree”, or closed administratively.
- Controls with no evidence of ever having been audited in the current cycle.

Use your own identifiers. The sample uses F-001-style codes only as placeholders.

## Plug in maturity

Copy the CIP maturity rating (or your equivalent 1–5 scale) into **CIP maturity rating**. If a control is not rated, record “Not rated” rather than leaving the cell blank.

Any control rated **2 or below** should be High, or should move up one tier if it is not already High.

## Re-apply the priority rules

Use the rules in the [method](method.md). The highest matching tier wins. Then set the cycle flags:

- High: this year, next year, and the year after.
- Medium: this year, plus one later year (the sample staggers these by theme).
- Standard: once, in a later year, not in the first year — unless you have a reason to bring it forward (for example a surveillance audit).

Re-score after each audit and at the annual plan review. The plan is allowed to move; record why a row was deferred and re-book it in the same cycle.

## Schedule the first year

Working January to September (or your own window):

1. Place clause 9.2 early, typically January.
2. Place other High-tier work as early as the visit calendar allows.
3. Book physical controls into the agreed site-visit months.
4. Book locally operated non-physical controls in the same month across all entities, remotely where possible.
5. Keep July and August free of international fieldwork, if you are using that constraint.
6. Fill remaining High and Medium rows until each month holds about 13–17 controls.

Use the **Calendar** tab as the load check. Month cells marked X on the Plan tab should agree with the Calendar rows.

## Assign people and set status

Fill **Auditor** and **Auditee** last. Check independence: an auditor must not audit their own work (ISO/IEC 27001:2022 clause 9.2.2). Record competence in your auditor tracking sheet.

Keep **Status** within the drop-down list: Planned, In progress, Complete, Deferred, Cancelled, or Scheduled in later year.

## Agree the plan, then keep it current

Send the plan to your information security board or governance forum for approval. After each audit, update the Control Test Record conclusions, the three-year overview, the CIP, and the next due date for any open trail.

## Connection to the dashboard template

If you also use the [Power BI dashboard template](../index.md), map owners, finding types and control identifiers consistently. The planner is the forward programme; the dashboard shows whether actions are closing on time and which themes may be [risk candidates](../04-risk-candidate-rules.md).

## Using the Control List workbook

The [Control List workbook](downloads.md#control-list-workbook-excel-365) needs Excel for Microsoft 365 or Excel 2021+. The yellow cells are the only ones you type in; everything else recalculates.

1. **Replace Previous Findings.** Delete the synthetic rows and paste your own results: Audit ID, Year, Entity, Site, Audit Title, Control ID, Result (MEETS, OFI, MINNC, TRAIL or MAJNC). Pick the audit title from the drop-down so it matches the standard list. Check that the *In Control List?* column says **Y** on every row.
2. **Check the Control List.** Confirm the Location (Central or Local) for each control. Look at *Suggested priority*; if you need a manual bump, choose a value in *Priority override* and say why in the reason.
3. **Confirm home audits.** Compare *Suggested home audit* with *Home audit (final)* (cells that differ are shaded blue). Clauses go to ISMS audits; local controls go to an audit type with no site, such as *Local IT*.
4. **Set the calendar.** On the Audit Calendar, adjust the month for each audit and site. Keep Entity FR, DE and ES out of July and August, and keep everything within January–September. The Controls column fills itself.
5. **Run the Checks.** Every line should read **OK**. Fix any MISMATCH, FAIL, NOT SCHEDULED or GAP before you share the plan.
6. **Spot-check one control** by hand (see [How it was built](how-it-was-built.md#validation-tests)) and then share the plan for approval.

Re-run steps 1–5 after each audit, or at least at the annual plan review. Because the rotation counts down the list, adding or removing rows can move a few Medium and Low controls between years; that is expected, and the Checks tab confirms that coverage still holds.
