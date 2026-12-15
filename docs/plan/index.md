---
comments: true
purpose: Explain what a control-based internal audit plan is and why it is worth the change.
roles: [auditor, grc, ciso, smb]
inputs: None.
outputs: A shared understanding of the approach before you build a plan.
tools: None.
next: {title: Method, url: method.md}
---

# Concepts

A reusable approach to planning ISO/IEC 27001:2022 internal audits: one row per clause and Annex A control, prioritised by previous results, and scheduled across a three-year cycle.

All sample plans and workbooks are **fictional**. They belong to a made-up organisation called Example Org and must not be used as live evidence.

[2027 audit plan - 15 December 2026](2027-audit-plan.md)

## What a control-based plan is

In many ISMS programmes, the audit schedule is built around departments, processes or sites: "supplier relationships this quarter", "HR next month", "a walk-round of each office in September". Each visit covers a bundle of clauses and controls, and coverage is reconstructed afterwards on a heat map or three-year overview.

A **control-based** plan inverts that. The unit of planning is the requirement itself:

- Every ISO/IEC 27001:2022 clause (4.1–10.2) and every applicable Annex A control has its own line, priority, operation, home audit and month.
- Department, process or site is *where* a control is tested, not the thing being scheduled.
- Fieldwork can still be combined (one site visit can test every physical control due that month), but each control is concluded and reported separately.

The result is a plan in which coverage is provable *before* the year starts, and frequency follows the risk of each control rather than the calendar of each team.

## Why it matters

A department-based plan can look complete and still leave gaps:

- A control that does not sit neatly in a team audit can go untested for a whole cycle.
- Frequency cannot easily rise when a control has an open nonconformity, an overdue trail, or low maturity.
- Overseas visits can bunch into the holiday period, or a certification deadline can arrive before the clauses that need the most attention have been re-tested.
- Leadership can see that "audits happened" without seeing whether the ISMS is actually changing.

ISO/IEC 27001:2022 clause 9.2 requires a programme that takes into account importance, changes and previous results, and that is conducted with objectivity. A control-based plan is a practical way to show that.

## How the planner fits the rest of the kit

The planner produces the forward programme. Each control-audit produces a report; its findings go into the [findings tracker](../track/findings-tracker.md); the [Power BI dashboard](../report/report-pages.md) shows whether they are closing; and the results feed the next year's priorities.

```mermaid
flowchart LR
    A[Previous results] --> B[Plan: priority, home audit, month]
    B --> C[Audit report per control]
    C --> D[Findings tracker]
    D --> E[Dashboard and management review]
    D --> A
```

In words: previous results set the plan; the plan drives one report per control; findings from the reports go into the tracker; the tracker feeds the dashboard and the next plan.

## The pages in this section

| Page | Use it to |
| --- | --- |
| [2027 audit plan - 15 December 2026](2027-audit-plan.md) | Read the proposed 2027 control-based plan: committed work, what waits if time allows, and what is not in 2027. |
| [Method](method.md) | Learn the default rules: priority, rotation, operation, home audit, one month per audit, and when to audit clause 9.2. |
| [Build the plan in Excel](build-the-plan.md) | Replace the sample with your own results, step by step. |
| [Formula reference](formula-reference.md) | Understand every formula in the Control List workbook (the simpler variant). |
| [Worked schedule](worked-schedule.md) | See the finished default plan for 2027–2029 in the browser. |
| [Schedule the year (formulas)](schedule-formulas.md) | Build month-by-month and one-row-per-control schedules with Excel 365 formulas. |
| [Link the plan to the SoA](soa-link-up.md) | Drive the control list from your Statement of Applicability. |
| [Location matrix](location-matrix.md) | See where each control is tested, by location. |
| [Alternative: manual tiered plan](alternative-tiered-plan.md) | Use the hand-built approach instead of formulas. |

This is a planning template, not legal, audit or certification advice. See the [licence](../about/licence.md).
