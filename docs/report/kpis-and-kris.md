---
comments: true
purpose: Define each leadership measure once, with its threshold, its owner and what to do when it is red.
roles: [ciso, grc, auditor, risk]
inputs: The dashboard model (Fact Findings, Fact Control Maturity and, optionally, Fact Audit Log).
outputs: An agreed KPI and KRI set for the board and the management review.
tools: Power BI Desktop.
downloads: [measures.dax, 09-audit-log.m]
next: {title: Dashboard report pages, url: report-pages.md}
---

# KPIs and KRIs

A **KPI** (key performance indicator) shows whether the ISMS is doing what it should, against a target. A **KRI** (key risk indicator) gives early warning that risk is building up. Every measure below is in [`measures.dax`](../downloads/measures.dax); thresholds are `_Param` measures, so you change them in one place.

This page is the reference for thresholds. The [report pages](report-pages.md) and [theme and style](../dashboard/theme-and-style.md) use the same values. Agree the owners and thresholds at a management review and record them in its minutes.

## Performance (KPIs)

The table lists each KPI, its definition, the default thresholds, a suggested owner and the first thing to do when it is red.

| Measure | Definition | Green / Amber / Red | Owner | If red |
| --- | --- | --- | --- | --- |
| `% Closed On Time` | Closed findings with `Closed_Date` ≤ `Target_Date`, as a share of closed findings with both dates | ≥ 80% / 60–79% / < 60% | CISO | Review overdue items by owner (page 3); check whether targets are realistic; escalate repeat late owners to their line managers |
| `Overdue Findings` | Open or in-progress findings past `Target_Date` | 0 / 1–4 / 5+ | GRC analyst | Chase owners; agree revised dates once, with a reason; report the list to the governance forum |
| `Avg Days To Close` | Mean days from `Raised_Date` to `Closed_Date` for closed findings | ≤ 45 / 46–90 / > 90 | GRC analyst | Look for findings that wait for other teams or suppliers; set CAP due dates earlier |
| `Net Movement In Period` | Findings raised minus findings closed in the selected period | ≤ 0 / — / > 0 for two periods running | CISO | More is being found than fixed: check resourcing, or whether findings are too granular |
| `% Controls Mature` | Control-entity pairs with maturity ≥ 3 | Set a target (for example ≥ 80%) | Control owners | Target improvement plans at the lowest-scoring controls |
| `Owner % On Time` | `% Closed On Time` for one owner | Same as above | Line managers | One-to-one review with the owner |
| `Audit Coverage %` | Control-audits with an issued report, as a share of those planned up to today (Audit Log) | ≥ 90% / 75–89% / < 75% | Internal audit lead | Re-book missed audits in the same cycle; report deferrals and reasons to the governance forum |
| `High Controls Tested This Year` vs `High Controls Planned This Year` | High-priority control-audits with an issued report this year, against those planned | All by year end; on track month by month | Internal audit lead | High controls are the ones with open NCs or trails: move them ahead of Medium and Low work |

The coverage thresholds are proposals: set `Audit Coverage %` thresholds in the visual's conditional formatting, or add `_Param` measures for them.

## Risk (KRIs)

| Measure | Definition | Watch when | Owner | If it fires |
| --- | --- | --- | --- | --- |
| `Entities With Open NC` | Entities with an open NC on the same control | ≥ `_Param Repeat Entity Threshold` (2) | Risk manager | A repeat NC suggests a group-level weakness: consider a risk candidate |
| `Flag Ageing` | Open NCs older than `_Param Persistent Days` (90) | Any | Risk manager | Persistent findings suggest the fix is hard: discuss at the [risk workshop](../track/risk-workshop.md) |
| `Controls Below Target` | Control-entity pairs with maturity ≤ `_Param Low Maturity` (2) | Rising, or any with an open NC (`Flag Low Maturity NC`) | Control owners | Raise the control's audit priority (see [overrides](../plan/method.md#overrides)) |
| `Open Critical`, `Open High` | Open findings at those severities | Any Critical; High above your agreed level | CISO | Confirm containment; consider a risk candidate |
| `Candidate Themes` | Themes where any risk-candidate rule fires | Any new theme | Risk manager | Take to the [risk workshop](../track/risk-workshop.md) |
| `Themes With No Linked Risk` | Candidate themes with no risk-register link | Any | Risk manager | Decide: promote or record why not |
| `Controls Not Yet Tested In Cycle` | Controls in the Audit Log with no issued report in any year so far | Rising late in the cycle | Internal audit lead | Check that the remaining plan still covers them before the cycle ends |
| `Control Audits Behind Plan` | Planned control-audits up to today without an issued report | > 0 for two months running | Internal audit lead | Re-schedule; check auditor capacity |

## Audit coverage measures

The coverage measures need the optional `Fact Audit Log` table:

1. In the [findings tracker](../track/findings-tracker.md), fill the **Audit Log** tab from the plan's Mail Merge Source (one row per control-audit), and fill `Report_Issued` as reports go out.
2. In Power BI, create the `pTrackerPath` and `pAuditLogSheet` parameters (see `01-parameters.m`) and add `powerquery/09-audit-log.m` as a query named `Fact Audit Log`.
3. Relate `Dim Control[Control_ID]` to `Fact Audit Log[Control_ID]` (see the [data model](../dashboard/data-model.md#relationships)). Clause rows have no Dim Control row unless you add them; the coverage measures still count them.
4. Add the measures in the *Audit coverage* folder of `measures.dax`.

Suggested visuals: a card for `Audit Coverage %` on page 1, and a column chart of `Planned Control Audits` and `Control Audits Tested` by month.

!!! note "Not tested in Power BI here"
    The DAX and M for audit coverage follow the same patterns as the rest of the model, but this kit has no published `.pbit`, so they have not been run in Power BI Desktop as part of this release. Check the numbers against the Audit Log in Excel the first time you use them.
