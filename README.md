# ISO 27001 assurance kit (GRC Power BI dashboard template)

A reusable kit for an **ISO 27001 internal audit programme and an executive continual-improvement dashboard**: plan the audits in Excel, run them with Word templates, track findings in one workbook, and report to leadership in Power BI.

**Documentation site:** [https://jacnjill.github.io/grc-powerbi-dashboard-template/](https://jacnjill.github.io/grc-powerbi-dashboard-template/)

This repository is a **design and build kit**, not a pre-built `.pbix`. It gives you:

- A source workbook specification and a column-mapping table to complete against your own headings
- A star-schema data model and example Power Query (M) scripts
- A full DAX measure set
- A four-page report specification
- Configurable risk-candidate rules and a heat-map method
- An executive colour theme, including a valid Power BI theme file
- Fictional sample data so you can prototype before connecting a live workbook
- A step-by-step Desktop build, publishing and reuse checklist
- A control-based Internal Audit Planner, with a fictional sample plan, location matrix, calendar and Word templates

All examples are generic (HQ, Entity A, Entity B, Entity C, Owner 01 and so on). There is no client or organisation-specific content. Every sample record is clearly marked as fictional.

## Quick start

Start at **[Choose your path](https://jacnjill.github.io/grc-powerbi-dashboard-template/start-here/choose-your-path/)** on the documentation site, or follow the [worked example](https://jacnjill.github.io/grc-powerbi-dashboard-template/start-here/worked-example/) from plan to dashboard. Every file is listed, with what it needs and the page that explains it, on [Downloads](https://jacnjill.github.io/grc-powerbi-dashboard-template/downloads/).

For the dashboard:

1. Open `sample-data/Continual_Improvement_Plan_SAMPLE.xlsx` to see the expected shape (fictional data only).
2. Fill in the column-mapping table in `docs/dashboard/source-workbook.md` against your real workbook.
3. In Power BI Desktop, create the parameters from `powerquery/01-parameters.m`, then add the other queries in `powerquery/`.
4. Paste the measures from `dax/measures.dax` into the model.
5. Import `theme/powerbi-theme.json` (**View → Browse for themes**).
6. Build the report pages from `docs/report/report-pages.md`.
7. Work through `docs/dashboard/build-checklist.md` before publishing.

For the internal audit programme, start with `sample-data/internal-audit-planner/Internal_Audit_Plan_Control_Based_SAMPLE.xlsx` and the [Plan your audit programme](https://jacnjill.github.io/grc-powerbi-dashboard-template/plan/) section.

If your column names differ, keep the mapping table as the single source of truth and rename columns in Power Query. Leave the DAX names and page specifications unchanged where you can.

## Repository map

| Path | Purpose |
| --- | --- |
| `docs/` | Documentation, published as the GitHub Pages site |
| `docs/start-here/`, `docs/roles/` | Orientation: choose your path, worked example, glossary, one page per role |
| `docs/plan/` | Audit programme: method, building the plan in Excel, schedule formulas, SoA link-up, location matrix |
| `docs/run/` | Running an audit: process, report template, auditee and technical evidence guides, follow-up, timescales |
| `docs/track/` | Findings tracker, finding codes, risk-candidate rules, risk workshop, privacy lens |
| `docs/report/` | KPIs and KRIs, report pages, management review pack |
| `docs/dashboard/` | Source workbook specification, data model, theme and build checklist |
| `downloads.yml` | The single list of downloadable files (drives the Downloads page and build checks) |
| `hooks.py` | MkDocs build hooks (downloads, "At a glance" blocks, role tags, legacy URLs) |
| `powerquery/` | Power Query (M) scripts |
| `dax/measures.dax` | Full measure set with comments |
| `theme/powerbi-theme.json` | Importable Power BI theme |
| `sample-data/` | Fictional sample workbooks, CSVs, findings tracker and Word templates |
| `scripts/` | Generators for every sample file |
| `archive/` | Copies of retired or moved files, kept for rollback |

## What the dashboard is for

Leadership should be able to see, at a glance:

- How many findings are open, overdue and closed on time
- Where findings sit by type (nonconformity, opportunity for improvement, gap, observation), severity and entity
- Whether named owners are closing actions to target — a direct measure of whether change is actually happening
- Which strategic risk themes are accumulating findings, and which are credible **candidates** for the risk register
- How control maturity compares across entities, and where low maturity coincides with open nonconformities

ISO 27001 asks whether a process exists. This dashboard is designed to show whether the process is changing anything.

## Design principles

- **Generic and reusable.** Swap the workbook path, sheet names and column map. Leave measures and page layouts alone where possible.
- **Star schema.** Fact tables connect through shared dimensions (Date, Control, Entity, Owner, Risk Theme). Do not relate the two fact tables to each other.
- **Evidence over assertion.** Measures prefer dates and status over narrative fields.
- **Promotion, not automation.** Risk-candidate flags are decision support. A person still decides whether to raise an item on the risk register.

## Finding types (abbreviations)

| Code | Meaning |
| --- | --- |
| NC | Nonconformity — a control or requirement is not met |
| OFI | Opportunity for improvement — the control works, but could be stronger |
| Gap | A required control or process is missing or incomplete |
| OBS | Observation — a noteworthy point that is not (yet) an NC or OFI |

These codes are the dashboard default. The audit report uses result codes (MAJNC, MINNC, OFI, OBS, TRAIL, MEETS); the [finding codes](https://jacnjill.github.io/grc-powerbi-dashboard-template/track/finding-codes/) page maps them to these types. If your workbook uses other labels, map them in Power Query so the measures keep working.

## Documentation site

The Markdown in `docs/` is built with MkDocs and Material for MkDocs, and published to GitHub Pages from the `gh-pages` branch. Each page can have a comment box (giscus) that stores comments as [Discussions](https://github.com/Jacnjill/grc-powerbi-dashboard-template/discussions) in this repository.

To preview the site locally:

```bash
pip install -r requirements-docs.txt
python3 -m mkdocs serve
```

To publish:

```bash
python3 -m mkdocs build --strict
python3 -m mkdocs gh-deploy --force
```

`github-actions-docs.yml` is an optional workflow that builds the site with `--strict`, checks that the generated CSV and Markdown files are up to date, and deploys to GitHub Pages. To use it, copy it to `.github/workflows/docs.yml` and set the Pages **Source** to **GitHub Actions** in the repository settings.

See [Contributing](CONTRIBUTING.md) for how to change pages and downloads.

## Prerequisites

- Power BI Desktop (current monthly release)
- The source Excel workbook, or the sample file in `sample-data/`
- Permission to publish to a Power BI workspace, if you intend to share the report

Python 3 with `openpyxl` (and `python-docx` for the audit planner templates) is optional and is only needed if you want to regenerate the sample files.

## Licence and disclaimer

Code (scripts, Power Query, DAX, theme JSON and site configuration) is released under the MIT Licence (see `LICENSE`). Documentation and templates are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

This kit is a technical starting point for a management-system dashboard and internal audit programme. It is not legal, audit or certification advice. Sample data is entirely fictional and must not be used as live evidence. ISO/IEC 27001 is copyright ISO and IEC; buy the standard to use it.
