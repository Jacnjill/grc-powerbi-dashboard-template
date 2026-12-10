# Contributing

Thank you for helping improve the ISO 27001 assurance kit. The full guide is on the documentation site: [Contributing and feedback](https://jacnjill.github.io/grc-powerbi-dashboard-template/about/contributing/).

In short:

- **Keep it generic.** No employer, client, site or real people's names. Use HQ, Entity A, Entity B and Entity C, and Owner 01, Owner 02 and so on. Sample data is fictional only.
- **Change the generator, not the output.** Sample files and some pages (for example `docs/plan/worked-schedule.md`) are written by the scripts in `scripts/`. Regenerate them and commit the results.
- **List downloads once.** Every downloadable file is listed in `downloads.yml`, with its description, what it needs, the script that builds it and the page that explains it.
- **Keep old URLs working.** If you move or rename a page, add a redirect under `redirect_maps` in `mkdocs.yml`, and copy the old file under `archive/<date>-<change>/` at its original path.
- **Record dated changes** in `docs/about/changelog.md`, not on the pages.
- **Build strictly** before you push:

```bash
pip install -r requirements-docs.txt
python3 -m mkdocs build --strict
```
