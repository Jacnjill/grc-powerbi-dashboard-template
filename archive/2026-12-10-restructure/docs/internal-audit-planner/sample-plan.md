---
comments: true
---

# Sample plan

The figures on this page come from the fictional [sample workbook](downloads.md) for **Example Org**. They illustrate the [method](method.md). They are not live evidence and they are not from a real organisation.

Example Org is a four-entity professional-services group: **HQ (UK)**, **Entity FR**, **Entity DE** and **Entity ES**. Its previous cycle was planned by department and site. This sample re-cuts the same 116 ISO/IEC 27001:2022 clauses and Annex A controls into a control-based plan for 2027–2029.

All findings use sample identifiers (F-001, F-002, …). Auditor cells are left blank so they can be assigned under clause 9.2.2.

## How the sample was scored

| Tier | Rows | What the sample uses it for | Cycle |
| --- | --- | --- | --- |
| 1 – High | 42 | Open minor NCs (for example F-001 privileged access, F-014 classification), outstanding trails (F-002, F-007, F-011), a deferred asset audit (F-004), an unissued 2025 planning report (F-006), a deferred awareness audit (F-011), findings closed pending re-test (F-025, F-028), a control never audited (A.5.36), and maturity rated 2 on cloud, DLP, cryptography and A.5.36. | 2027, 2028 and 2029 |
| 2 – Medium | 58 | Repeated OFIs or observations, or coverage only once / only in some entities. Clauses 8.2, 8.3, 9.1 and 9.3 are annual even at Medium. | 2027 plus one later year |
| 3 – Standard | 16 | Conformed in the sample prior cycle, no open trail. | Once, in 2028 or 2029 |

All 23 clauses are in 2027, with **9.2 in January**. One hundred rows are tested in 2027; 80 have a 2028 flag and 82 have a 2029 flag, so every line appears at least once.

## January 2027 excerpt

January opens the year with context and leadership clauses, the audit of the audit programme (9.2), and a first group of High-tier controls that can be tested from HQ or remotely.

| Control | Name | Priority | Operation |
| --- | --- | --- | --- |
| 4.1 | Understanding the organisation and its context | 2 – Medium | Central |
| 4.2 | Understanding the needs and expectations of interested parties | 2 – Medium | Central |
| 4.3 | Determining the scope of the ISMS | 2 – Medium | Central |
| 4.4 | Information security management system | 2 – Medium | Central |
| 5.1 | Leadership and commitment | 2 – Medium | Central |
| 5.2 | Policy | 2 – Medium | Central |
| 5.3 | Organisational roles, responsibilities and authorities | 1 – High | Central |
| 9.2 | Internal audit | 1 – High | Central |
| A.5.12 | Classification of information | 1 – High | Local |
| A.5.13 | Labelling of information | 1 – High | Local |
| A.5.23 | Information security for use of cloud services | 1 – High | Central |
| A.5.30 | ICT readiness for business continuity | 1 – High | Central |
| A.5.36 | Compliance with policies, rules and standards for information security | 1 – High | Central |
| A.8.2 | Privileged access rights | 1 – High | Central |
| A.8.8 | Management of technical vulnerabilities | 1 – High | Central |
| A.8.24 | Use of cryptography | 1 – High | Central |

The full 116-row plan, including rationale and cycle flags, is in the workbook.

## 2027 calendar

Each cell is a control-month. Physical controls due at every site visit are counted in each of those months. High-priority physical controls also have an HQ follow-up in March.

| Month | Controls | High | Medium | International entities? | Mode |
| --- | --- | --- | --- | --- | --- |
| Jan 2027 | 16 | 10 | 6 | Yes (remote) | Remote / HQ (UK) desk-based |
| Feb 2027 | 17 | 10 | 7 | Yes (remote) | Remote / HQ (UK) desk-based |
| Mar 2027 | 17 | 16 | 1 | Yes (remote) | HQ (UK) physical follow-up; other work remote |
| Apr 2027 | 17 | 9 | 8 | Yes | Entity FR on-site (physical); other work remote |
| May 2027 | 17 | 8 | 9 | Yes | Entity ES on-site (physical); other work remote |
| Jun 2027 | 17 | 7 | 10 | Yes | Entity DE on-site (physical); other work remote |
| Jul 2027 | 15 | 0 | 15 | No (HQ only) | Remote / HQ (UK) desk-based |
| Aug 2027 | 14 | 0 | 14 | No (HQ only) | Remote / HQ (UK) desk-based |
| Sep 2027 | 15 | 6 | 9 | Yes (remote) | HQ (UK) walk-rounds; local controls remote |

**Total: 145 control-months**, with a monthly load between 14 and 17. July and August contain no Entity FR, Entity DE or Entity ES fieldwork.

Site visits in the sample are: Entity FR in April, Entity ES in May, Entity DE in June, and HQ (UK) walk-rounds in September.

The same plan is also published as a [location matrix](location-matrix.md): one column per clause and Annex A control, and one row per location, with the planned month in each cell.

## What you should change

Overwrite the sample rationales, finding IDs, maturity ratings and entity model before this plan is used for a real programme. The [how to use](how-to-use.md) page lists the steps. To rebuild the fictional workbook after you have edited the generator:

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_internal_audit_plan.py
```
