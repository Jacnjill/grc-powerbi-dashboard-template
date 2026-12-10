---
comments: true
purpose: Set the rules that turn previous audit results into a three-year, control-based audit programme.
roles: [auditor, grc, ciso]
inputs: Previous audit results by control, your Statement of Applicability and the entities in scope.
outputs: A priority, a frequency, a home audit and a month for every clause and Annex A control.
tools: None to read it; Excel for Microsoft 365 or Excel 2021+ to apply it with the workbook.
downloads: [Internal_Audit_Plan_Control_Based_SAMPLE.xlsx]
next: {title: Build the plan in Excel, url: build-the-plan.md}
---

# Method

This is the **default method** for the kit. The [control-based workbook](../downloads/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx) applies it with formulas, and the [worked schedule](worked-schedule.md) shows the result. The numbers are parameters you can change; keep the idea of one row per clause and Annex A control.

The method has six steps: score a priority, set the frequency, spread the load with a rotation, give each control a home audit, give each audit a month, and check the result.

## Priority from previous results

Each control's priority comes from its results in the previous cycle (the **Previous Findings** tab, one row per control tested per audit).

| Priority | When it applies | Audits in a three-year cycle |
| --- | --- | --- |
| **High** | At least one minor nonconformity (`MINNC`), major nonconformity (`MAJNC`) or open audit trail (`TRAIL`). | Every year (3) |
| **Medium** | No NC or trail, but at least one opportunity for improvement (`OFI`). All ISO/IEC 27001 clauses (4.1–10.2) are at least Medium. | Two years in three (2) |
| **Low** | No NC, trail or OFI. | Once (1) |

The result codes are defined in the [glossary](../start-here/glossary.md) and mapped to dashboard finding types on [finding codes and mapping](../track/finding-codes.md).

### Overrides

A **Priority override** column lets you raise (or, rarely, lower) a control by hand. When you set one, record why in the reason column. Good reasons to raise a control to High:

- An audit that was missed, deferred or put on hold, or whose report was never issued.
- A finding closed pending re-test, or closed administratively.
- A control that has never been audited in the current cycle (unless the Statement of Applicability excludes it).
- Low maturity: a Continual Improvement Plan rating of **2 or below** on a 1–5 scale.
- A certification-body finding, a significant incident, or a major change to the control.

Nothing else changes the priority automatically. Notes carried forward from old audits are read by the auditor, not counted.

## Rotation

Medium and Low controls are spread evenly across the three years with a rotation number: a running count of Medium (or Low) rows so far, taken modulo 3.

| Rotation | Medium is audited in | Low is audited in |
| --- | --- | --- |
| 1 | 2027 and 2028 | 2027 |
| 2 | 2028 and 2029 | 2028 |
| 0 | 2027 and 2029 | 2029 |

High controls ignore the rotation and are audited every year. Because the count runs down the list, roughly a third of each tier starts in each year, so the yearly load stays level: **78 / 78 / 77** control-audits in the sample (29 High, 59 Medium, 28 Low).

## Operation: Central, Local or Physical

Mark each control as one of:

- **Central**: operated once for the group (typically policy, platform or ISMS process). Test it once, at headquarters, and record that the other entities rely on that test.
- **Local**: operated or evidenced in each entity (access administration, HR, supplier contracts, local information stores). Test it in every in-scope entity in the same month, remotely where possible.
- **Physical**: needs someone on site (entry, offices, utilities, equipment). Test it on site visits.

This is a planning assumption, not a Statement of Applicability. Confirm it against how the control actually runs and which entities are in the ISMS scope. The [SoA link-up](soa-link-up.md) page shows how to drive it from your SoA.

## Home audits

Each control gets one **home audit**: the function-based audit (Supplier Management, Physical Security, Local IT, ISMS: Context…) in which it is tested. The workbook *suggests* one, the audit title that tested the control most often in Previous Findings (a vote), and you confirm the final choice from a drop-down. Two rules apply:

- **Clauses** always go to an ISMS audit, never to a topic audit that happened to sample them. The default workbook has one ISMS audit per clause group (Clause 4, 5, 6, 7, 8, 9, 9.2 and 10).
- **Local and physical controls** go to an audit *type* with no site in its name (for example *Local IT*, *Physical Security*, *HR Security*), so the same audit runs at every site or entity.

The control is still concluded and reported on its own. The home audit only decides *when and with whom* it is tested.

## One month per audit

The **Audit Schedule** tab gives each home audit one month, used in every year of the cycle. Scheduling rules in the sample:

- Fieldwork runs **January to September**, leaving the last quarter for reports, follow-up, the management review and the next plan review.
- Audits with the most **High** controls go first, in **January to April**.
- **No overseas-entity fieldwork in July or August** (holiday months). Audits that are HQ-only fill those months.
- The ISMS clause audits run in clause order, from Context (Clause 4) in January to Improvement (Clause 10) in September.
- Keep the monthly load roughly level. In the sample each month has 5–12 control-audits.

Treat the July–August constraint and the window as parameters. If your organisation has no overseas entities, drop the constraint.

### When to audit clause 9.2

Clause 9.2 (internal audit) tests the audit programme itself. There are two defensible choices:

| Option | When | Why | Watch out for |
| --- | --- | --- | --- |
| **Default: late in the year** | August (sample) | The auditor can see most of the year's programme delivered: reports issued, findings followed up, coverage against plan. The test has real evidence. | The programme design is not tested until it has run for most of a year. Make sure the annual plan review (Q4) also checks the design. |
| **Alternative: early in the year** | January | Tests the programme design (risk basis, independence, competence) before it runs, so problems are fixed early. Used by the [manual tiered plan](alternative-tiered-plan.md). | Evidence of delivery is from the previous year, so it overlaps with the previous year's review. |

Whichever you choose, the auditor of 9.2 must be independent of the audit programme they are testing (for example, the CISO or an external reviewer, not the audit lead). Many teams pair the 9.2 audit with 9.3 (management review) so both use the same coverage evidence.

## Checks

The **Checks** tab and the coverage summary should show **OK** or zero on every line:

- The NC/trail total on the Control List equals the count of `MINNC` + `MAJNC` + `TRAIL` in Previous Findings, and the same for OFIs. This catches findings logged against a control ID that is not on the list.
- 116 lines; every home audit is a valid title; every due control has a month.
- No overseas-entity fieldwork in July or August, and nothing outside January–September.
- No control left unaudited across the three years, and every High control due every year.

## What the method does not do

It does not assign auditors. Leave that until the plan is stable, then apply clause 9.2.2: auditors do not audit their own work. The [audit process](../run/audit-process.md#auditor-competence-and-independence) page has a competence and independence matrix.

It does not close findings or raise risks. A cluster of High controls on one theme is a prompt to look at the [risk-candidate rules](../track/risk-candidate-rules.md), not an automatic entry in the risk register.

## Alternatives

The kit keeps two other ways of building a plan. Use one only if the default does not fit.

| | Default: control-based workbook | Control List workbook | Manual tiered plan |
| --- | --- | --- | --- |
| Tiers | High / Medium / Low | High / Medium / Low | 1 – High / 2 – Medium / 3 – Standard (Standard = Low) |
| Priority from | Formulas on previous results | Formulas on previous results | Hand scoring from findings, trails, missed audits and maturity |
| Scheduling | One month per audit (Audit Schedule) | Per audit, per site, per year (Audit Calendar) | Each control booked into visit months by hand |
| Clause 9.2 | August | Rotated with other clauses | January |
| Operation | Central / Local / Physical | Central / Local (physical counts as Local) | Central / Local / Physical |
| Best for | Most programmes | Programmes that visit sites on different months | Teams that want full manual control, or no formulas |
| Read more | [Worked schedule](worked-schedule.md) | [Formula reference](formula-reference.md) | [Alternative: manual tiered plan](alternative-tiered-plan.md) |
