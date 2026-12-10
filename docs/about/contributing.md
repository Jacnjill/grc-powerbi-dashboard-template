---
comments: true
---

# Contributing and feedback

## Feedback

Use the comments box at the bottom of each page (when enabled) or open an issue or discussion on the [GitHub repository](https://github.com/Jacnjill/grc-powerbi-dashboard-template). Say which page, what you expected and what happened. For a formula problem, include your Excel version and a few rows of anonymised data.

## Rules for content

- **Keep it generic.** No employer, client, site or real people's names. Use HQ, Entity A, Entity B and Entity C, and Owner 01, Owner 02 and so on.
- **Fictional sample data only.** Never commit real findings, evidence or personal data.
- **One method.** Changes to the planning method go on the [method](../plan/method.md) page; alternatives are described as alternatives.
- **Plain English.** Short sentences, present tense, one term per concept (see the [glossary](../start-here/glossary.md)).
- **No dates on pages.** Record dated changes on the [changelog](changelog.md).
- **Keep old URLs working.** If you rename or move a page, add a redirect in `mkdocs.yml`, and copy the old file under `archive/<date>-<change>/` at its original path.

## Changing a download

Downloads are listed once in `downloads.yml`. To add or change one:

1. Change the generator script (in `scripts/`) or the source file.
2. Regenerate (see below).
3. Add or update the entry in `downloads.yml`: source path, description, what it needs, which script builds it, and the page that explains it.
4. Build the site with `python3 -m mkdocs build --strict`. The build fails if a file in the manifest is missing or its page is not in the navigation.

## Regenerating the files

```bash
pip install -r scripts/requirements.txt
python3 scripts/generate_sample_data.py
python3 scripts/generate_control_based_workbook.py --page
python3 scripts/generate_control_list_workbook.py
python3 scripts/generate_internal_audit_plan.py
python3 scripts/generate_findings_tracker.py
python3 scripts/build_audit_template.py --force
```

Then run `git diff` and check the changes. The `.xlsx` and `.docx` files carry build timestamps, so they always show as changed; check the CSV and Markdown files for real differences.

## Building the site

```bash
pip install -r requirements-docs.txt
python3 -m mkdocs serve
```

## Site platform

The site uses MkDocs 1.6 and Material for MkDocs 9, pinned in `requirements-docs.txt`. Material for MkDocs is in maintenance mode, with support planned to end in May 2027. The plan:

1. Stay on the pinned versions while they build cleanly.
2. Before May 2027, test a successor (for example Zensical, from the Material team, which reads `mkdocs.yml`) on a branch.
3. Move when the successor supports the features this site uses: tags, admonitions, Mermaid, snippets, redirects and the build hooks.
