---
comments: true
---

# Method

The rules below are the defaults used in the sample plan. Treat the numeric thresholds and the July/August constraint as parameters you can change; keep the idea of one row per control.

## Priority tiers and frequency

Score each clause and each applicable Annex A control against your findings register, audit trails, missed or deferred audits, and Continual Improvement Plan (CIP) maturity. The highest matching tier wins.

| Tier | When it applies | Frequency in a three-year cycle |
| --- | --- | --- |
| **1 – High** | An open nonconformity; an outstanding audit trail; an audit that did not take place, was put on hold, or whose report was never issued; a control that has never been audited (unless it is excluded in the Statement of Applicability); a finding closed pending re-test; or CIP maturity of **2 or below**. | Every year. |
| **2 – Medium** | Repeated observations or opportunities for improvement; or thin prior coverage (tested only once, or only in some entities). | Twice in the cycle — the first year, plus one later year. |
| **3 – Standard** | Requirements were met in the previous cycle, with no open trail and no re-test flag. | Once in the cycle, in a later year. |

In the sample, all **23 clauses** are audited in the first year, and clause **9.2** is placed in January, so the audit programme itself is tested first. Core monitoring clauses 8.2, 8.3, 9.1 and 9.3 are treated as annual even when they only reach Medium.

When you plug in live maturity data, any control rated 2 or below should move up one tier if it is not already High. Re-score after each audit and at the annual plan review.

A suggested stagger for the Medium second visit, used in the sample, is: People, Physical and Technological controls in the second year; Clauses and Organisational controls in the third year. Swap this if it better matches your certification timetable.

## Central versus local testing

Mark each control as one of:

- **Central** — operated once for the group (typically policy, platform or ISMS process). Test it once, at headquarters, and record that the test is relied on by the other entities.
- **Local** — operated, or evidenced, in each entity (access administration, HR, supplier contracts, classification in local stores, and similar). Test it in every in-scope entity in the same month, remotely where possible.
- **Physical** — needs a presence at the site (entry, offices, utilities, equipment). Test it during planned site visits.

This is a planning assumption, not a Statement of Applicability. Confirm it against how the control actually runs, and against which entities are in the ISMS scope.

## Scheduling constraints

The sample uses a January-to-September window in the first year of the cycle, leaving the last quarter for report close-out, follow-up and the next annual plan review.

Two further constraints are built in, because they are common in a multi-country programme:

- **No international fieldwork in July or August.** Those months are reserved for headquarters / home-entity work that can be done at the desk or remotely.
- **Physical controls follow a visit calendar**, so each entity is visited once in the spring or early summer, and headquarters walk-rounds sit in September. High-priority physical findings at headquarters can also be re-tested in a short follow-up earlier in the year (March in the sample).

You can change the visit months. Do not put Entity FR, Entity DE or Entity ES fieldwork into July or August unless you have consciously dropped that constraint.

## The three-year cycle and load balancing

Every applicable clause and control must appear at least once in the cycle. High-tier rows appear in all three years. Medium-tier rows appear in the first year and once more. Standard-tier rows appear only in the second or third year.

Count **control-months**, not just rows. A physical control due in four visit months counts four times. Aim for a balanced monthly load of about **13 to 17** controls. In the sample this produces a first year of 145 control-months, with July and August slightly lighter because they are headquarters-only.

The [Calendar](sample-plan.md#2027-calendar) tab is the check: if a month exceeds 17, move non-physical work; if international work has drifted into July or August, move it.

## What the method does not do

It does not assign auditors. Leave that until the plan is stable, then apply ISO/IEC 27001:2022 clause 9.2.2 — auditors do not audit their own work.

It does not close findings or raise risks. A cluster of High-tier controls on one theme is a prompt to look at the [risk-candidate rules](../04-risk-candidate-rules.md) in the dashboard template, not an automatic posting to the risk register.

## Control List design (Excel 365 workbook)

The [Control List workbook](downloads.md#control-list-workbook-excel-365) applies the same idea — one row per clause and Annex A control — with a simpler, fully formula-driven rule set. Use it when you want the plan to recalculate itself as soon as you add a previous finding. Every formula is explained on the [How it was built](how-it-was-built.md) page.

### Priority from previous findings

| Suggested priority | When it applies | Audits in 2027–2029 |
| --- | --- | --- |
| **High** | The control has at least one minor NC, major NC or outstanding audit trail in Previous Findings. | Every year (3) |
| **Medium** | No NC or trail, but at least one OFI — or the line is an ISO 27001 clause (clauses are never below Medium). | Twice (2) |
| **Low** | No NC, trail or OFI. | Once (1) |

A **Priority override** column lets you bump a control by hand — for example after a certification-body point. When an override is set, the *Priority reason* column prompts you to record why. Nothing else changes the priority automatically; notes carried forward from old audits are read by the auditor, not counted.

### Rotation

Medium and Low controls are spread evenly across the three years with a rotation number: a running count of Medium (or Low) rows so far, taken modulo 3.

| Rotation | Medium is audited in | Low is audited in |
| --- | --- | --- |
| 1 | 2027 and 2028 | 2027 |
| 2 | 2028 and 2029 | 2028 |
| 0 | 2027 and 2029 | 2029 |

High controls ignore the rotation and are audited every year. Because the count runs down the list, roughly a third of each tier starts in each year, so the yearly load stays level (76 / 77 / 75 control-audits in the sample).

### Home audits keep the familiar grouping

Each control gets a **home audit**: the function-based audit (Supplier Management, Physical Security, Local IT, ISMS Management…) in which it is tested. The workbook *suggests* one — the audit title that tested the control most often in Previous Findings, like a vote — and you confirm the final choice from a drop-down. Two rules apply:

- **Clauses** always go to an ISMS audit (ISMS Management, or ISMS Performance and Improvement), never to a topic audit that happened to sample them.
- **Local controls** get an audit *type* with no site in its name (for example *Local IT*, *Physical Security*, *HR Security*), so they appear in every site's or entity's audit automatically.

The control is still concluded and reported on its own; the home audit simply decides *when and with whom* it is tested.

### Audit Calendar

The calendar has one row per audit, per site or entity, per year (Year, Month, Audit Title, Site). Its **Controls** column is a formula that lists every control whose home audit matches the title and which is due that year. Rules:

- Fieldwork runs **January to September** only.
- **No fieldwork at Entity FR, Entity DE or Entity ES in July or August.** Headquarters work fills those months.
- One standard title per audit — the calendar and the home-audit drop-down use the same list, so no row goes blank because of a spelling difference.

### Checks

The Checks tab should show **OK** on every line:

- NC/trail total on the Control List equals the count of MINNC + MAJNC + TRAIL in Previous Findings, and the same for OFIs (catches findings logged against a control ID that is not on the list).
- 116 lines; every home audit is a valid title; every control due in a year has a calendar row for its home audit that year.
- No international fieldwork in July or August, and nothing outside January–September.
- Control Coverage Plan: no **NOT SCHEDULED** rows and no **GAP** rows (years covered below the number required for the priority).
