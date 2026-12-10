---
comments: true
hide:
  - footer
---

# ISO 27001 assurance kit

A free, generic kit for running an **ISO/IEC 27001:2022 internal audit programme** and showing leadership whether it is changing anything. It has two halves that share one data set:

- An **Internal Audit Planner**: a control-based, three-year audit programme in Excel, a Word report template filled by mail merge, and a generic audit process.
- A **Power BI dashboard** design: a source-workbook specification, a star-schema model, Power Query and DAX, a theme and a four-page executive report.

The **findings tracker** joins the two. Audit reports feed it; the dashboard reads it.

All examples belong to a fictional organisation, **Example Org** (entities HQ, Entity A, Entity B and Entity C). Every sample record is marked as fictional. Nothing here is from a real organisation.

## How the pieces fit

```mermaid
flowchart LR
    P[Plan the programme] --> R[Run each audit]
    R --> T[Track findings and risks]
    T --> B[Report to the board]
    T -.next year's priorities.-> P
    D[Build the dashboard] --> B
```

In words: you **plan** a three-year programme from previous results; you **run** one audit per control and issue a report; you **track** its findings, trails and risk candidates in one register; and you **report** progress to leadership through the dashboard. Open findings and trails raise the control's priority in next year's plan.

## Start here

- **New to this?** Read [choose your path](start-here/choose-your-path.md) and pick your role.
- **Want to see it working?** Follow the [worked example](start-here/worked-example.md): one control from plan to dashboard.
- **Small organisation, no Power BI?** Use the [small-business quick start](start-here/smb-quick-start.md).
- **Unfamiliar term?** See the [glossary](start-here/glossary.md).
- **Just want the files?** Go to [downloads](downloads.md).

## What you get

The table below lists the main outputs and where each is explained.

| Area | What you get |
| --- | --- |
| [Plan your audit programme](plan/index.md) | A method, a formula-driven workbook (116 clauses and controls, 2027–2029), Excel 365 schedule formulas, an SoA link-up and a location matrix. |
| [Run an audit](run/audit-process.md) | A process template, a mail-merge report template, an auditee guide, a technical evidence guide, and follow-up, closure and timescale rules. |
| [Track findings and risks](track/findings-tracker.md) | A findings and nonconformity tracker, a code mapping from audit results to dashboard types, risk-candidate rules, a risk workshop pack and a privacy lens. |
| [Report to the board](report/kpis-and-kris.md) | KPI and KRI definitions with owners and thresholds, four report pages, and a management-review pack. |
| [Build the dashboard](dashboard/source-workbook.md) | The source workbook specification, data model, theme and a build checklist. |

The dashboard half is a **design and build kit**, not a pre-built `.pbix`: you build the report in Power BI Desktop from the specification, against the sample data first and then your own.

## Design principles

- **One row per control.** Every clause and Annex A control is planned, tested and concluded on its own.
- **One register.** Findings live in one tracker, with the dashboard's column names, so nothing is re-keyed.
- **Evidence over assertion.** Measures use dates and status, not narrative fields.
- **Promotion, not automation.** Risk-candidate flags are decision support. A person decides what goes on the risk register.
- **Generic and reusable.** Swap names, paths and column maps; leave measures and layouts alone where you can.

## Licence and disclaimer

Code is under the MIT Licence; documentation and templates are under CC BY 4.0. See the [licence](about/licence.md) page.

This kit is a technical starting point. It is not legal, audit or certification advice, and it does not reproduce the ISO/IEC 27001 standard, which you need to buy. Sample data is entirely fictional and must not be used as live evidence.

Questions and suggestions are welcome: see [contributing and feedback](about/contributing.md). Comments on each page are stored as [GitHub Discussions](https://github.com/Jacnjill/grc-powerbi-dashboard-template/discussions) (via giscus).
