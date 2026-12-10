---
comments: true
purpose: Follow one control, A.5.24, from the plan to the dashboard, using one fictional data set.
roles: [grc, auditor, ciso, smb]
inputs: The sample files listed below.
outputs: An understanding of how every part of the kit connects.
tools: Excel; Word to open the report; Power BI Desktop for the last step (optional).
downloads: [Internal_Audit_Plan_Control_Based_SAMPLE.xlsx, Control_Based_Audit_Template_EXAMPLE_2027-7.docx, Findings_Tracker_TEMPLATE.xlsx, Continual_Improvement_Plan_SAMPLE.xlsx]
next: {title: Choose your path, url: choose-your-path.md}
---

# Worked example: one control from plan to dashboard

This page follows **A.5.24 Information security incident management planning and preparation** through every step of the kit, for the fictional Example Org. Every number below comes from the sample files, so you can open them and check.

The steps are: SoA and control list, three-year coverage plan, monthly schedule, the audit report, the findings tracker, the dashboard, and back into next year's plan.

## 1. Control list and SoA

In the [findings tracker](../downloads/Findings_Tracker_TEMPLATE.xlsx), the **SoA** tab says A.5.24 is applicable ("Required by risk assessment"), implemented, and operated **Local**: each entity keeps its own incident plan. Its home audit is **Data Protection** and its next audit is **Jan 2027**.

The same row in the [plan workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx)'s **Control List** has Operation = Local and Home audit (final) = Data Protection. The [SoA link-up](../plan/soa-link-up.md) page explains how the two stay in step.

## 2. Priority and the three-year coverage plan

The **Previous Findings** tab has three results for A.5.24:

| Audit ID | Year | Entity | Audit | Result |
| --- | --- | --- | --- | --- |
| EX-24-004 | 2024 | EC | Data Protection | `OFI` |
| EX-25-004 | 2025 | EC | Data Protection | `OFI` |
| EX-26-002 | 2026 | EB | Data Protection | `MEETS` |

No NC or trail, but two OFIs, so the [method](../plan/method.md#priority-from-previous-results) makes it **Medium**: audited two years in three. Its rotation number puts it in **2027 and 2028**. The **Control Coverage Plan** row shows `Jan` under 2027 and 2028, and blank under 2029.

## 3. Monthly schedule

The **Audit Schedule** gives the Data Protection audit one month, **January**, because it has four High controls and runs in every entity (overseas fieldwork is allowed in January). In January 2027 it tests seven controls, including A.5.24, at HQ and Entities A, B and C. The full schedule is on the [worked schedule](../plan/worked-schedule.md) page; the [schedule formulas](../plan/schedule-formulas.md) build the month view.

## 4. The audit report

The **Mail Merge Source** tab gives the control-audit the ID **2027-7**. Merging that row into the [report template](../run/audit-report-template.md) produces the [example report](../downloads/Control_Based_Audit_Template_EXAMPLE_2027-7.docx): the header shows the control, theme, home audit, entities, January 2027, and the previous audits EX-24-004, EX-25-004 and EX-26-002.

In this fictional audit the auditor concludes:

- Entity B's incident playbook still lists two former contacts: a **minor nonconformity** (`MINNC`).
- The annual exercise has used the same ransomware scenario twice: an **OFI**.
- At Entity C one person holds every incident role: an **observation** (`OBS`).
- Incident logs referred to a supplier-managed security operations centre whose response times were not checked: an **audit trail** (`TRAIL`) to follow up in the Supplier Management audit in April.

## 5. The findings tracker

The auditor (or GRC analyst) enters the results in the [findings tracker](../track/findings-tracker.md). The [finding-code mapping](../track/finding-codes.md) turns each result code into the dashboard's type and severity, and the [timescales](../run/timescales.md) set the dates from the report date (29 January 2027).

| Finding ID | Result code | Type | Severity | Entity | Owner | Correction due | CAP due | Target date | Linked risk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IA-2027-001 | `MINNC` | NC | Medium | Entity B | Owner 08 | 28 Feb 2027 | 28 Feb 2027 | 29 Jul 2027 | R-014 |
| IA-2027-002 | `OFI` | OFI | Low | HQ | Owner 01 | — | — | 29 Jul 2027 | — |
| IA-2027-003 | `OBS` | OBS | Low | Entity C | Owner 04 | — | — | — | — |

The trail goes on the **Audit Trails** tab as TR-2027-001 (related control A.5.26, follow up in the Supplier Management audit, April 2027). It is not a finding. The **Audit Log** row for 2027-7 gets Report_Issued = 29 Jan 2027 and Overall_Result = `MINNC`, which counts the control-audit as tested.

The tracker also holds two other January findings, so you can see a major NC (IA-2027-004, A.5.12 classification at Entity A) and a closed, verified minor NC (IA-2027-005, A.5.31).

## 6. The dashboard

The tracker's **Internal Audit Findings** tab uses the dashboard's column names. To see these findings in a dashboard built from the [build checklist](../dashboard/build-checklist.md), either point `pWorkbookPath` at the tracker, or paste the rows into the Internal Audit Findings tab of the [dashboard sample workbook](../downloads/Continual_Improvement_Plan_SAMPLE.xlsx) (extra columns are ignored).

- **Page 1, Executive Summary**: IA-2027-001 counts in *Open findings*. If it is still open after 29 July 2027 it also counts in *Overdue findings* and pulls down *% closed on time*.
- **Page 2, Findings by Type**: one NC, one OFI and one OBS on A.5.24, across three entities.
- **Page 4, Risk Heat Map**: all three sit under theme **RT-06 Incident response and resilience**. With open OFIs and observations elsewhere in that theme, the cluster rule can flag RT-06 as a [risk candidate](../track/risk-candidate-rules.md). Because IA-2027-001 already has `Linked_Risk` = R-014, the candidate shows as *Already on register*, and the [risk workshop](../track/risk-workshop.md) checks that R-014's treatment is moving.
- With the optional **Audit Log** loaded, *Audit Coverage %* counts 2027-7 as tested. See [KPIs and KRIs](../report/kpis-and-kris.md).

## 7. Back into the plan

At the annual plan review, add the 2027 results to **Previous Findings**. A.5.24 now has a `MINNC`, so its priority becomes **High** and it is audited every year until the NC is closed and re-tested. The Data Protection audit in January 2028 re-tests it (the tracker's *Retest_Month* is Jan 2028), and the auditor verifies the fix before the finding is closed (see [follow-up and closure](../run/follow-up-and-closure.md)).

!!! note "Screenshots"
    This kit does not yet include screenshots of a finished Power BI report or a published `.pbit` file. Build the report from the [report pages](../report/report-pages.md) specification to see these steps on screen.
