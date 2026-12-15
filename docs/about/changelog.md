---
comments: true
---

# Changelog

Dated changes to the kit, newest first. Pages themselves carry no dates; this page is the record.

## 2026-12-15 – 2027 control-based audit plan

- Added the [2027 audit plan - 15 December 2026](../plan/2027-audit-plan.md): the proposed committed plan, the list that waits until 2028 if hours are not added, and the controls not in 2027.

## 2026-12-10 – restructure (version 2.0)

The site was reorganised around the audit workflow (plan, run, track, report, build) following a full site review.

- **New structure and navigation.** Start here, Plan your audit programme, Run an audit, Track findings and risks, Report to the board, Build the dashboard, Downloads and About. Old URLs redirect to the new pages (mkdocs-redirects, pinned).
- **One canonical method.** Priority from previous results, three-year rotation, one home audit and one month per audit, with the Control List workbook and the manual tiered plan described as alternatives. Clause 9.2 timing explained (August by default, January as the alternative).
- **New pages.** Choose your path, role pages, a worked example from plan to dashboard, a small-business quick start, a glossary, link the plan to the SoA, timescales, follow-up and closure, auditee guide, technical evidence guide, findings tracker, finding codes and mapping, risk workshop, privacy lens, KPIs and KRIs, and the management review pack.
- **Schedule formulas.** The owner's Y/N + 12-month grid formulas are kept as Variant B, alongside a Variant A for the published sample workbook. Every formula has its own copyable block; troubleshooting notes are in collapsible blocks.
- **Audit report template.** The template page and the "template and process" page were merged; the process is now its own page.
- **Downloads.** One manifest (`downloads.yml`) drives the Downloads page, the per-page download lists and the build checks.
- **Findings tracker.** The correction due date now applies to nonconformities only.
- **Generic content.** Entities are HQ, Entity A, Entity B and Entity C; no employer, client, site or personal names.
- **Licence.** Code under MIT; documentation and templates under CC BY 4.0.
- **Rollback.** The state before this change is tagged `pre-review-restructure-2026-12-10`. Every retired, renamed or merged file is copied under `archive/2026-12-10-restructure/` at its original path.

## 2026-12-10 – audit report template

- Added the control-based Word mail-merge audit report template, with a draft and a filled example (audit 2027-7), and the mail-merge and macro instructions.

## 2026-12-09 – schedule formulas

- Added the Excel formulas for the "Audit Schedule (Auto)" month view.
- Added the one-row-per-control "Audit Schedule 2027-2029" formulas (years stacked), for the Y/N + 12-month grid layout.
- Added the worked control-based schedule page and workbook.

## 2026-12-08 – control-based plan

- Added the control-based example workbook, the formula reference ("how it was built") and updates to the method and how-to pages.

## 2026-12-02 – location matrix

- Added the clause and Annex A location matrix, with selectable short and full headers.

## 2026-12-01 – Internal Audit Planner

- Added the Internal Audit Planner section and the anonymised sample plan.

## 2026-11-11 – first release

- First release of the ISO 27001 continual-improvement Power BI dashboard template: source workbook specification, data model, report pages, risk-candidate rules, theme and build checklist.

## Platform notes

- The site is built with MkDocs and Material for MkDocs. Material for MkDocs is in maintenance mode and its maintainers plan to end support in May 2027. The versions are pinned in `requirements-docs.txt`; see [contributing](contributing.md#site-platform) for the plan.
