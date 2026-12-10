---
comments: true
purpose: Run a first internal audit programme for one organisation, in one year, with a spreadsheet and Word only.
roles: [smb, grc, auditor]
inputs: Your Statement of Applicability and ISMS scope.
outputs: A one-year audit plan, one report per control and a findings register, ready for the certification audit.
tools: Excel (any recent version) and Word. No Power BI.
downloads: [Internal_Audit_Plan_Control_Based_SAMPLE.xlsx, Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx, Findings_Tracker_TEMPLATE.xlsx]
next: {title: Glossary, url: glossary.md}
---

# Small-business quick start

Most of this kit is built for a group with several entities and a three-year cycle. If you are one organisation preparing for your first certification, you can use a much smaller slice of it.

Clause 9.2 needs an internal audit programme that covers the ISMS before the certification body's Stage 2 audit. For a first certification, plan to audit **every clause and every applicable Annex A control once** in the year before Stage 2. The three-year rotation starts after certification.

## Steps

1. **List what you will audit.** Take the Control List tab of the [plan workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx). Keep the 23 clauses. Delete the Annex A rows your [SoA](../plan/soa-link-up.md) marks as not applicable. Set every Operation to **Central** (one organisation, one test).
2. **Skip the priority formulas for year one.** With no previous audits, every control is Low or Medium anyway. Give every row the same priority and ignore the rotation.
3. **Group controls into a few audits.** Six to eight audits are enough for most small organisations, for example: ISMS clauses (4–10), Organisational controls, People and HR, Physical, Technical (A.8), Suppliers and cloud. Put the result in **Home audit (final)**.
4. **Give each audit a month.** Spread them over six to nine months before Stage 2. Audit the ISMS clauses early enough to fix what you find, and schedule clause 9.2 last, so it can review the whole year's programme (see [when to audit clause 9.2](../plan/method.md#when-to-audit-clause-92)).
5. **Find an independent auditor.** In a small team, nobody may audit their own work (clause 9.2.2). Swap areas between two people, or use an external auditor for the areas you run yourself.
6. **Write one report per control,** or one report per audit with a Control Test Record line per control. Use the [report template](../run/audit-report-template.md); for a small programme you can fill it in by hand instead of mail merge.
7. **Log findings** in the Internal Audit Findings tab of the [findings tracker](../downloads/Findings_Tracker_TEMPLATE.xlsx), and close them only after you have checked the fix (see [follow-up and closure](../run/follow-up-and-closure.md)).
8. **Take the results to the management review** (clause 9.3). The [management review pack](../report/management-review.md) lists the inputs; a few counts from the tracker are enough.

## What you can skip for now

| Skip | Until |
| --- | --- |
| The Power BI dashboard | You have more findings than a spreadsheet filter can handle, or several entities |
| The three-year rotation and priority formulas | After certification, when you have a year of results |
| The location matrix | You have more than one site |
| Risk-candidate scoring | You have enough findings to see patterns; until then, discuss open NCs at the management review |
| KRIs | You have a full year of data |

## What the certification body will look for

- A programme that covers the ISMS scope, with a basis for its frequency (clause 9.2.2).
- Auditors who did not audit their own work.
- Reports that show what was tested, what evidence was seen, and the result.
- Nonconformities with corrections, root causes and corrective actions (clause 10.2), and evidence that you checked they worked.
- The audit results as an input to the management review (clause 9.3).
