---
comments: true
---

# Internal Audit Planner

[Audit Schedule 2027-2029 formulas (9 Dec 2026)](audit-schedule-formulas.md#9-december-2026-audit-schedule-2027-2029-one-row-per-control-years-stacked)

[Audit report template (Word + Mail Merge)](audit-report-template.md)

A reusable, control-based approach to planning ISO/IEC 27001:2022 internal audits — one row per clause and Annex A control, prioritised by risk, and scheduled across a three-year cycle.

The [sample plan](sample-plan.md) and the downloadable workbook are **fictional**. They belong to a made-up organisation called Example Org and must not be used as live evidence.

## What a control-based plan is

In many ISMS programmes, the audit schedule is built around departments, processes or sites: “supplier relationships this quarter”, “HR next month”, “a walk-round of each office in September”. Each visit then covers a bundle of clauses and controls, and coverage is reconstructed afterwards on a heatmap or three-year overview.

A **control-based** plan inverts that. The unit of planning is the requirement itself:

- Every ISO/IEC 27001:2022 clause (4.1–10.2) and every applicable Annex A control has its own line, priority, entities, month and cycle flags.
- Department, process or site is *where* a control is tested, not the thing being scheduled.
- Fieldwork can still be combined — one site visit can test every physical control due that month — but each control is concluded and reported separately.

The result is a plan in which coverage is provable *before* the year starts, and frequency can follow the risk of each control rather than the calendar of each team.

## Why it matters

A department-based plan can look complete and still leave gaps:

- A control that does not sit neatly in a team audit can go untested for a whole cycle.
- Frequency cannot easily rise when a control has an open nonconformity, an overdue trail, or low maturity.
- International visits can bunch into the holiday period, or a certification deadline can arrive before the clauses that need the most attention have been re-tested.
- Leadership can see that “audits happened”, without seeing whether the ISMS is actually changing.

ISO/IEC 27001:2022 clause 9.2 requires a programme that takes into account importance, changes and previous results, and that is conducted with objectivity. A control-based plan is a practical way to show that.

## What you get

- A [method](method.md) for priority tiers, testing once or in every entity, scheduling constraints and load balancing.
- A [step-by-step guide](how-to-use.md) for replacing the sample data with your own findings, maturity ratings and Continual Improvement Plan.
- Recommended changes to a generic [audit report template and process](template-and-process.md), including a per-control test record and an Observation finding type.
- A [worked sample plan](sample-plan.md) for Example Org, with a January excerpt and a 2027 calendar.
- A [location matrix](location-matrix.md): every clause and Annex A control as its own column, and a row for each location where the test is performed.
- A [Control List workbook](how-it-was-built.md) (Excel 365, live formulas) that turns previous findings into priorities, a three-year rotation, home audits and an Audit Calendar, with a plain-English build guide.
- A worked [control-based schedule](control-based-schedule.md): one month per audit, a three-year view of all 116 controls and a coverage summary, readable in the browser and as a [workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx).
- [Audit Schedule (Auto) formulas](audit-schedule-formulas.md): month-by-month formulas for 2027-2029 that read the Control Coverage Plan and list the controls and audits due each month.
- [Audit report template (Word + Mail Merge)](audit-report-template.md): one report per control, filled from a spreadsheet with Word mail merge.
- [Downloads](downloads.md): Excel workbooks, CSV copies, Word templates, and the generator scripts.

This section sits alongside the [Power BI dashboard template](../index.md). The planner produces the forward audit programme; the dashboard shows whether findings from that programme are actually being closed.

## Licence and disclaimer

Released under the [MIT Licence](https://github.com/Jacnjill/grc-powerbi-dashboard-template/blob/main/LICENSE).

This is a planning template, not legal, audit or certification advice. Sample data is entirely fictional and must not be used as live evidence.

Comments on this page are stored as [GitHub Discussions](https://github.com/Jacnjill/grc-powerbi-dashboard-template/discussions) (via giscus).
