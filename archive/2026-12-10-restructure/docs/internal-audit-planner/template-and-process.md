---
comments: true
---

# Audit template and process checklist

A department-shaped report and process will fight a control-based plan. The checklist below is the set of generic changes to make before you run the first cycle. Ready-to-edit Word files are on the [downloads](downloads.md) page; every bracketed field is a placeholder.

These are recommendations, not certification advice. Keep your own document control, legal review and management approval.

## Audit report template

Use [Internal_Audit_Report_TEMPLATE.docx](../downloads/Internal_Audit_Report_TEMPLATE.docx). The important changes are:

1. **Scope is worded around controls, not a department.** Replace “assessing the current status of [Area] within the [Team], based in [Location]” with wording such as: this audit assessed the design and operating effectiveness of the following ISO/IEC 27001:2022 clause(s) or Annex A control(s), as applied at [entity / site(s)], for the period [dates]. Each clause or control is concluded individually in the Control Test Record.
2. **Add a Control Test Record.** One line per clause or control, with columns for test performed, sample (population and size), evidence (name, system or repository reference, and version), conclusion, and finding or trail reference. Complete the test, population and sample *before* fieldwork.
3. **Conclusions are per control.** The allowed values are Conforms, Observation, OFI, Minor NC and Major NC, so a three-year overview and CIP maturity can be updated line by line.
4. **Add an Entity / site field** to the report header, and a reference format such as [Entity code][three-digit number] (for example HQ018, FR018).
5. **Add Observation as a formal finding type.** Definition: a condition that does not currently breach a requirement but could lead to nonconformity if not addressed. No formal corrective action is required; the owner records a response, and the point is re-checked at the next audit of the control.
6. **Use one minor NC definition**, aligned with the process: a single, isolated failure to meet a requirement that does not significantly affect the ability of the ISMS to achieve its intended outcomes.
7. **Give every audit trail an owner and a home.** Record owner, target date, where it is logged (CIP or plan comments), and the month in which it will be re-tested. Close a trail only when the auditor has verified the evidence.
8. **Include clause 6.3** in any appendix that lists clause 6 (Planning of changes is easy to omit).
9. **Set report timescales** in the template, not only in custom and practice: issue the report within an agreed number of working days (the sample uses 20); correction within 1 month; corrective action plan within 30 days of the report; Major NC closed within 3 months; Minor NC and OFI within 6 months.

## Internal audit process

Use [Internal_Audit_Process_TEMPLATE.docx](../downloads/Internal_Audit_Process_TEMPLATE.docx). The important changes are:

1. **Planning (step 1.1) is control-based.** Every clause and every applicable Annex A control is scheduled independently. Frequency follows the [priority rules](method.md). International (non-headquarters) fieldwork is not scheduled in July or August, unless you have formally dropped that constraint. Any audit that is moved or put on hold is re-booked in the same cycle, with the reason recorded.
2. **Auditor selection (step 1.3) is explicit**, as ISO/IEC 27001:2022 clause 9.2.2 requires: auditors are selected for objectivity and impartiality and do not audit their own work or area of responsibility. Competence is recorded in an auditor tracking sheet.
3. **Evidence work starts with a test plan.** For each control, the auditor defines the test, population and sample before fieldwork and records the result in the Control Test Record.
4. **Reporting (step 3) names the reference format and the issue timescale**, and requires evidence to be referenced by name, system or repository, and version.
5. **Finding classification is aligned** with the report template, including the Observation type and the single minor NC definition above.
6. **Closure is earned, not administrative.** A finding is closed only after the auditor has verified effectiveness. Findings closed “to a degree”, or because the auditee has left the organisation, are flagged and re-tested at the next scheduled audit of the control. Audit trails have a named owner and are re-tested at that next audit.
7. **Timescales in the process match the template:** Major 3 months, Minor 6 months, OFI 6 months, with the one-year rule for unresolved OFIs.

## Suggested colour key for a three-year overview

If you keep a heatmap or overview alongside the plan:

| Colour | Meaning |
| --- | --- |
| Green | Conforms |
| Yellow | Observation, OFI or gap |
| Orange | Minor nonconformity |
| Red | Major nonconformity |
| Purple | Outstanding audit trail |

## What to leave as your own decision

- The report issue timescale (20 working days is a proposal).
- Whether Observation is a formal finding type, or remains a narrative note.
- Who owns an audit trail after the report is issued (auditor, auditee, or the information security function) — but *someone* named must own it.
- Whether the first cycle covers all three years, or only the first year as a trial, with 2028 and 2029 flags held as a forecast.
