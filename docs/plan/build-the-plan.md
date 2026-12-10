---
comments: true
purpose: Replace the sample data in the default workbook with your own programme, step by step.
roles: [auditor, grc]
inputs: Your Statement of Applicability, previous audit results by control, and your list of audits and entities.
outputs: An approved three-year plan, a schedule and a mail-merge source for the reports.
tools: Excel for Microsoft 365 or Excel 2021+.
downloads: [Internal_Audit_Plan_Control_Based_SAMPLE.xlsx]
next: {title: Formula reference, url: formula-reference.md}
---

# Build the plan in Excel

Work from a copy of the [control-based workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx) and keep the original as a reference. Pale yellow cells are inputs; everything else recalculates. The rules behind each step are on the [method](method.md) page.

There are eight steps: confirm the control list, replace previous results, check priorities, confirm home audits, set months, run the checks, assign auditors and approve, then prepare the mail merge.

## 1. Confirm the control list and operation

Start with your Statement of Applicability (SoA) and ISMS scope. The [SoA link-up](soa-link-up.md) page shows how to keep the two in step.

- Keep all 23 clauses (4.1–10.2). Add or remove Annex A rows only to match what is applicable.
- On the **Control List** tab, set **Operation** (column E) to Central, Local or Physical for each row.
- If a control is excluded, either remove the row and record the exclusion in the SoA, or keep it and mark it clearly so it is not silently skipped.

## 2. Replace Previous Findings

Delete the fictional rows on **Previous Findings** and paste your own: Audit ID, Year, Entity, Site, Audit Title, Control ID and Result (`MEETS`, `OFI`, `MINNC`, `TRAIL` or `MAJNC`). One row is one control tested in one audit.

- Pick the audit title from the drop-down so it matches the standard list.
- Check that the *In Control List?* column says **Y** on every row. An **N** means the control ID is mistyped or not on the list.
- If your old reports used different words, map them first with the [finding codes](../track/finding-codes.md) table.

## 3. Check priorities

On the Control List, look at **Suggested priority** (column H). If you need a manual change, choose a value in **Priority override** (column I) and give the reason in column T. Typical reasons are listed under [overrides](method.md#overrides): missed audits, re-tests, low maturity, certification-body points.

## 4. Confirm home audits

Compare **Suggested home audit** (column N) with **Home audit (final)** (column O). Clauses go to the ISMS audits; local and physical controls go to an audit type with no site in its name, such as *Local IT* or *Physical Security*.

## 5. Set the month for each audit

On the **Audit Schedule** tab, set one month per audit in column B. The **Rule check** column flags any audit outside January–September and any audit that includes overseas entities in July or August. Use the 2027–2029 columns to keep the monthly load level.

## 6. Run the checks

Every line on the **Checks** tab should read **OK**, and the **Control Coverage Plan** should show no `NOT SCHEDULED`, `NEVER AUDITED` or `HIGH MISSING A YEAR`. Fix any MISMATCH or FAIL before you share the plan. Then spot-check one control by hand (see [formula reference: validation tests](formula-reference.md#validation-tests)).

## 7. Assign auditors and approve

Add auditors last, using the [competence and independence matrix](../run/audit-process.md#auditor-competence-and-independence). An auditor must not audit their own work (clause 9.2.2). Send the plan to your governance forum for approval.

## 8. Prepare the schedule and the mail merge

- Build the month-by-month and one-row-per-control views with the [schedule formulas](schedule-formulas.md).
- Refresh the **Mail Merge Source** tab and its `Audit_ID`s as described on the [audit report template](../run/audit-report-template.md#prepare-the-data-source) page.
- Copy the rows into the **Audit Log** tab of the [findings tracker](../track/findings-tracker.md).

## Keep it current

Re-run steps 2–6 after each audit, or at least at the annual plan review. Because the rotation counts down the list, adding or removing rows can move a few Medium and Low controls between years. That is expected; the Checks tab confirms that coverage still holds.

## Alternative: Control List workbook

The [Control List workbook](../downloads/Internal_Audit_Plan_Control_List_SAMPLE.xlsx) uses the same priority, rotation and home-audit rules, with an **Audit Calendar** (one row per audit, per site, per year) instead of one month per audit. Steps 1–4 and 6 are the same. For step 5, set each audit's month and site on the Audit Calendar; its **Controls** column fills itself. Every formula is explained on the [formula reference](formula-reference.md).

## Alternative: manual tiered plan

The [manual tiered plan](alternative-tiered-plan.md) has no formulas. To adapt it:

1. Confirm the control list, Operation and **Entities in scope** against your SoA.
2. Overwrite **Priority rationale** and **Sample prior coverage** with live references: open NCs, outstanding trails, missed or deferred audits, findings closed pending re-test, controls never audited.
3. Copy your maturity rating into **CIP maturity rating**. Write "Not rated" rather than leaving a blank. A control rated 2 or below should be High.
4. Apply the tiers: High every year; Medium this year plus one later year; Standard (= Low) once, in a later year.
5. Book months January–September: physical controls into site-visit months, local controls in the same month across entities, and no overseas fieldwork in July or August. Use the **Calendar** tab to keep each month at about 13–17 control-months.
6. Fill **Auditor** and **Auditee** last, keep **Status** to the drop-down values, and send the plan for approval.
