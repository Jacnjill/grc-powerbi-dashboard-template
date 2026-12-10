---
comments: true
---

# Glossary

Terms used across the kit, in alphabetical order. Common synonyms are listed so the site search finds them.

**Annex A control**
:   One of the 93 information security controls listed in Annex A of ISO/IEC 27001:2022, numbered A.5.1 to A.8.34 and grouped into four themes: Organisational (A.5), People (A.6), Physical (A.7) and Technological (A.8). The kit writes them with the `A.` prefix, for example `A.8.5`.

**Audit ID**
:   The identifier of one control-audit in the plan: the year and a running number, for example `2027-7`. It links the plan, the report, the findings tracker and the Audit Log.

**Audit programme**
:   The set of audits planned over a period (here, a three-year cycle), as required by clause 9.2.2. Also called the audit plan or audit schedule.

**Audit trail (`TRAIL`)**
:   A topic or related control the auditor could not cover in depth, recorded so it is followed up at a later audit. It is not a finding and is not shown on the dashboard, but it raises the control's priority. Tracked on the Audit Trails tab of the [findings tracker](../track/findings-tracker.md).

**Central, Local, Physical**
:   How a control is operated, and so where it is tested. **Central**: once for the group, tested at HQ. **Local**: in each entity, tested in each. **Physical**: needs a site visit. Called **Operation** in the workbooks. See [method](../plan/method.md#operation-central-local-or-physical).

**Clause**
:   One of the requirements in clauses 4 to 10 of ISO/IEC 27001:2022 (4.1 to 10.2, 23 in total in the kit's list). Every clause is mandatory and is audited at least twice in a three-year cycle in the default method.

**Continual Improvement Plan (CIP)**
:   A common name for the workbook that holds findings, actions and control maturity. The dashboard's [source workbook](../dashboard/source-workbook.md) is modelled on it.

**Control-audit**
:   One control tested in one year. A three-year plan with 116 rows has about 233 control-audits in the sample. Planning load is counted in control-audits (or control-months in the tiered plan), not in audits.

**Control-month**
:   One control tested in one month at one or more locations. Used by the [manual tiered plan](../plan/alternative-tiered-plan.md), where a physical control visited in four months counts four times.

**Corrective action plan (CAP)**
:   The owner's plan for removing the root cause of a nonconformity, due 30 days after the report. See [timescales](../run/timescales.md).

**Correction**
:   An immediate fix for the symptom of a nonconformity (for example, removing a leaver's access), due within 1 month. It is not the same as corrective action, which removes the cause.

**Corrective action**
:   Action to remove the cause of a nonconformity and stop it recurring (clause 10.2). Verified by the auditor before the finding is closed.

**Gap**
:   A dashboard finding type for a required control or process that is missing or incomplete, usually from a gap assessment rather than an audit.

**Home audit**
:   The function-based audit (for example *Supplier Management* or *Local IT*) in which a control is tested. Each control has exactly one in the default method.

**KPI (key performance indicator)**
:   A measure of how well the ISMS is performing against a target, for example *% closed on time*. See [KPIs and KRIs](../report/kpis-and-kris.md).

**KRI (key risk indicator)**
:   A measure that gives early warning that risk is rising, for example *repeat NCs across entities*. See [KPIs and KRIs](../report/kpis-and-kris.md).

**Major nonconformity (`MAJNC`, major NC)**
:   The absence or systemic failure of a control, a situation that raises significant doubt about the ISMS achieving its outcomes, or several related minor NCs. Closed within 3 months. Maps to dashboard type `NC` with severity High (or Critical).

**Management review**
:   The top-management review of the ISMS required by clause 9.3. See the [management review pack](../report/management-review.md).

**`MEETS`**
:   Result code for a control that meets the requirement. Not a finding.

**Minor nonconformity (`MINNC`, minor NC)**
:   A single, isolated failure to meet a requirement that does not significantly affect the ISMS's ability to achieve its outcomes. Closed within 6 months. Maps to dashboard type `NC`, severity Medium.

**Nonconformity (NC, non-conformity)**
:   Non-fulfilment of a requirement (ISO/IEC 27000). Graded as minor or major in the audit report.

**Observation (`OBS`)**
:   A condition that does not breach a requirement yet but could lead to a nonconformity. No formal corrective action; the owner records a response, and it is re-checked at the next audit.

**Opportunity for improvement (`OFI`)**
:   A control that meets the requirement but could be stronger. Closed within 6 months, with a decision recorded if it is still open after a year.

**Operation**
:   See *Central, Local, Physical*.

**Priority (High, Medium, Low)**
:   How often a control is audited in the three-year cycle: High every year, Medium two years in three, Low once. Set from previous results. The [manual tiered plan](../plan/alternative-tiered-plan.md) calls Low "3 – Standard".

**Result code**
:   The single conclusion recorded for each control in an audit report: `MEETS`, `OBS`, `OFI`, `MINNC`, `MAJNC` or `TRAIL`. See [finding codes and mapping](../track/finding-codes.md).

**Risk candidate**
:   A control or risk theme whose findings suggest a systemic, persistent or material problem, and which should be discussed for the risk register. Decision support only. See [risk-candidate rules](../track/risk-candidate-rules.md).

**Rotation**
:   A running count of Medium (or Low) controls, modulo 3, used to spread them evenly across the three years.

**Severity**
:   The dashboard's grading of a finding: Critical, High, Medium or Low.

**Statement of Applicability (SoA)**
:   The document required by clause 6.1.3 d) that lists every Annex A control, whether it applies, why, and whether it is implemented. See [link the plan to the SoA](../plan/soa-link-up.md).

**Three-year cycle**
:   The period of a certification (an initial or recertification audit followed by two surveillance audits). The plan covers every applicable clause and control at least once in it.
