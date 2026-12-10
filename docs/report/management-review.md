---
comments: true
purpose: Prepare the clause 9.3 management review from the dashboard, the tracker and the plan.
roles: [ciso, grc, risk]
inputs: The dashboard, the findings tracker, the audit plan and the risk register.
outputs: A short management-review pack and minuted decisions.
tools: Power BI (or Excel), and your slide or document tool.
downloads: [Findings_Tracker_TEMPLATE.xlsx]
next: {title: Source workbook specification, url: ../dashboard/source-workbook.md}
---

# Management review pack

Clause 9.3 lists what top management must consider. Most of it is already in the dashboard, the tracker and the plan. The table maps each input to where it comes from.

## Inputs and sources

| Clause 9.3.2 input | Where to get it | Visual or measure |
| --- | --- | --- |
| a) Status of actions from previous reviews | Previous minutes | Action list (outside the dashboard) |
| b) Changes in external and internal issues | Context register (clause 4) | Narrative |
| c) Changes in interested parties' needs | Interested-party register | Narrative |
| d) 1. Nonconformities and corrective actions | Tracker; dashboard page 2 | `Open NC`, `Closed NC`, `Overdue Findings`, `% Closed On Time` |
| d) 2. Monitoring and measurement results | Dashboard page 1; [KPIs and KRIs](kpis-and-kris.md) | The KPI cards with RAG status |
| d) 3. Audit results | Plan; tracker Audit Log | `Audit Coverage %`, `High Controls Tested This Year`, results by audit |
| d) 4. Fulfilment of information security objectives | Objectives register | Narrative, or measures you add |
| e) Feedback from interested parties | Complaints, customer audits | Narrative |
| f) Risk assessment and status of the risk treatment plan | Risk register; dashboard page 4 | `Candidate Themes`, `Themes With No Linked Risk`, risk workshop decision log |
| g) Opportunities for continual improvement | Tracker | Open OFIs by theme (page 2) |

## A one-page board summary

For the board or executive committee, keep it to one page:

1. **Headline**: are findings closing on time? (`% Closed On Time` with its RAG, and the trend.)
2. **Coverage**: how much of this year's plan has been tested, and are all High controls on track?
3. **Top three themes**: from page 4, the themes with the highest heat-map score, with their linked risks.
4. **Overdue and escalated**: the count by entity, and any finding overdue by more than 60 days (`_Param Overdue Escalation Days`).
5. **Decisions needed**: resources, risk acceptances, changes to the audit plan (for example the [clause 9.2 timing](../plan/method.md#when-to-audit-clause-92)).

Export the dashboard pages to PDF with the *As at* date visible, so the pack is dated.

## Outputs to minute

Clause 9.3.3 requires decisions on continual-improvement opportunities and any changes to the ISMS. Minute at least:

- Approval of the next year's audit plan, and any changes to priorities or timing.
- Agreed KPI thresholds and owners (if changed).
- Risk-candidate decisions referred from the risk workshop.
- Resources agreed for overdue or systemic findings.

!!! note "Examples"
    The kit does not include a filled-in sample board pack or screenshots of the finished dashboard. Build the report from the [report pages](report-pages.md) specification using the sample data to produce your own.
