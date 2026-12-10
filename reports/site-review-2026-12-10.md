# Site review: GRC Power BI dashboard template and Internal Audit Planner

**Date:** 10 December 2026
**Reviewed:** every page in `docs/`, `mkdocs.yml`, `hooks.py`, `overrides/`, `scripts/`, `tools/`, `sample-data/`, the Word and Excel downloads, `archive/` (history only), and the [live site](https://jacnjill.github.io/grc-powerbi-dashboard-template/) on desktop and a 390 px phone, including search, comments and downloads. Baseline: `main` at `f031067`.

## Summary

The Power BI kit (`docs/01`–`06`) is coherent and well specified. The Internal Audit Planner is the more original part, but it grew in daily increments and it shows:

- There are **three fictional plans** with conflicting rules and numbers.
- There are **two report templates** and **two downloads pages**.
- The formulas page targets a workbook layout that **no published workbook has**.
- Dated "what didn't work" notes only make sense to someone who watched the work happen.

The biggest gap is the **link between the planner and the dashboard**. Audits produce `MINNC`/`MAJNC`/`OFI`/`TRAIL`, but the dashboard expects `NC`/`OFI`/`Gap`/`OBS` with a `Critical`–`Low` severity. No page, template or tracker connects the two. Close that gap and reorganise the site around outcomes, and it becomes one end-to-end ISO 27001 assurance kit rather than two kits side by side.

---

## 1. What the site is today

### 1.1 Inventory

| Nav label | Path | Purpose | Observations |
| --- | --- | --- | --- |
| Home | `docs/index.md` | Introduces the dashboard kit, quick start, finding types | The site name and home page describe only the dashboard. The planner gets one paragraph. |
| Source workbook | `docs/01-source-workbook-spec.md` | Four-sheet Excel spec, validation rules, column map | Strong. This is the site's real data contract. |
| Data model | `docs/02-data-model.md` | Star schema, relationships, Power Query steps | Has two diagrams (ASCII and Mermaid). |
| Report pages | `docs/03-report-pages.md` | Four executive report pages plus drill-through | Strong. KPI thresholds are split between this page and `05`. |
| Risk-candidate rules | `docs/04-risk-candidate-rules.md` | When findings become risk candidates; heat map | The best Risk Manager content on the site. |
| Theme and style | `docs/05-theme-and-style.md` | Palette, RAG, typography, report accessibility | Good. |
| Build checklist | `docs/06-build-checklist.md` | Build, QA, publish, reuse | Strong. |
| Planner › Overview | `internal-audit-planner/index.md` | Explains control-based planning | Opens with two bare links, one dated "(9 Dec 2026)". |
| › Method | `…/method.md` | Tiers High/Medium/**Standard**, then a second rule set High/Medium/**Low** | Two methods on one page. |
| › How to use the template | `…/how-to-use.md` | Steps for the original plan, then steps for the Control List workbook | Two procedures for two workbooks. |
| › How it was built | `…/how-it-was-built.md` | Formula-by-formula guide to the Control List workbook | Excellent, but the title describes history rather than purpose. |
| › Control-based schedule | `…/control-based-schedule.md` | Worked 2027–2029 schedule (generated) | The two cross-links at the top were added by hand, so `generate_control_based_workbook.py --page` will delete them. |
| › Audit Schedule (Auto) | `…/audit-schedule-formulas.md` | Excel 365 schedule formulas | Does not match the published workbook (see 1.2). |
| › Audit report template | `…/audit-report-template.md` | Word mail-merge report, one per control, plus a VBA splitter | Has an "Added 10 December 2026" line. The `.docx` files sit in `docs/internal-audit-planner/downloads/`, outside `sample-data/` and `hooks.py`. |
| › Audit template and process | `…/template-and-process.md` | Checklist to convert a department-based report and process | Easily confused with the page above, and describes a *different* template (`Internal_Audit_Report_TEMPLATE.docx`). |
| › Sample plan | `…/sample-plan.md` | Original tiered plan (42/58/16) | Superseded in practice, but nothing says so. |
| › Location matrix | `…/location-matrix.md` | Control × location view | Built from the *original* plan, not the control-based one. |
| › Downloads | `…/downloads.md` | Planner files | Leaves out the two mail-merge `.docx` files. |
| Downloads | `docs/downloads.md` | Dashboard files plus some planner files | Leaves out the Control List and Control-based workbooks and the mail-merge files. The nav shows "Downloads" twice in a row. |

**How the sections connect:** the home page and the planner overview link to each other, and `method.md` and `how-to-use.md` point to `04-risk-candidate-rules.md`. Nothing walks a reader from plan to audit, then to findings, then to the dashboard.

### 1.2 Issues

**Three plans that contradict each other**

| | `Internal_Audit_Plan_SAMPLE.xlsx` | Control List workbook | Control-based workbook |
| --- | --- | --- | --- |
| Tier names | High / Medium / Standard | High / Medium / Low | High / Medium / Low |
| Tier mix | 42 / 58 / 16 | 37 / 38 / 41 | 29 / 59 / 28 |
| Clause 9.2 | **January**, High | Medium | **August**, Medium |
| 9.1, 9.3, 8.3 | Annual (`method.md`) | Rotated | Two years in three |
| Sites | HQ (UK), Entity FR/DE/ES | Adds UK Site A, DE Site 1/2 | "UK + FR/DE/ES"; "Example Site" in the Word example |
| Load | 145 control-months (2027) | 76 / 77 / 75 | 78 / 78 / 77 |

`method.md` puts 9.2 in January "so the audit programme itself is tested first". The worked schedule puts it in August, "once most of the year's audits are done". Both are defensible, but the site should choose a default and explain the alternative.

**Formulas page does not match the workbook.** `audit-schedule-formulas.md` assumes the Control Coverage Plan has a Y/N column plus 12 month columns per year (`I`, `J:U` … `AJ:AU`) holding `1` markers, and takes the audit name from Control List column **N**. In the published `Internal_Audit_Plan_Control_Based_SAMPLE.xlsx`, the Coverage Plan holds month names in `F:H`. Column N there is the *suggested* home audit, and the final one is column **O**. Pasted into the download, the formulas read the wrong columns and return empty or wrong results. The page only works with the owner's private workbook.

**The two report templates disagree:**

- `template-and-process.md` recommends a Control Test Record, Observation as a formal finding type, per-control conclusions and an entity reference format.
- `Control_Based_Audit_Template_ISO27001_2022_DRAFT.docx` has none of the first three, and still addresses "auditees and Department Heads".
- In the example, an empty history renders as "Review open findings from None" and "Previous audit(s): None – None".
- The template's built-in instructions say to merge from the **Audit Schedule** tab, which has no `Audit_ID` column.

**The same concepts have different names:**

| Concept | Names in use |
| --- | --- |
| Finding codes | `NC/OFI/Gap/OBS` (dashboard), `MEETS/OFI/MINNC/TRAIL/MAJNC` (Control List), and Conforms/Observation/OFI/Minor NC/Major NC (report) |
| Operating model | Called "Operation" in one workbook and "Location" in another; the Control List drops Physical |
| Entities | United Kingdom/Spain/France/Germany (dashboard); HQ (UK)/Entity FR/DE/ES (planner) |
| Title style | "Audit Schedule (Auto) - Excel formulas" alongside "Control-based schedule"; "2027-2029" alongside "2027–2029" |

**Dated and diary content:**

- An H2 headed "9 December 2026 – …".
- "(9 Dec 2026)" in link text on two pages.
- "Added 10 December 2026".
- Eleven "What didn't work" admonitions.
- "The newer, formula-driven design" (`downloads.md`).
- A token-scope explanation in `README.md`.
- An API note in `overrides/partials/comments.html`.

**Build and download hygiene:**

- `hooks.py` copies about 20 artefacts from `sample-data/` and `scripts/`, but the mail-merge files bypass it. They are built by `tools/build_audit_template.py`, whose default output folder (`templates/audit-report`) differs from the documented one.
- The two downloads pages have already drifted apart.
- `requirements-docs.txt` is unpinned, and the build now warns that Material for MkDocs reaches end of life in May 2027.
- The deploy workflow is still not installed.

**Feedback:** GitHub Issues are disabled. giscus posts to the Announcements category, and Discussions is empty, so visitors have no obvious route to give feedback.

**What works:**

- `mkdocs build --strict` passes.
- Wide tables scroll inside their containers on mobile, with no page overflow.
- Search and the location-matrix "Show full descriptions" toggle work.
- Every sample is clearly marked as fictional.

---

## 2. Target roles and outcomes

| Role | Top outcomes | Served today by | Missing |
| --- | --- | --- | --- |
| **CISO / Head of Security** | Show the board the ISMS is *improving*; see assurance coverage over the cycle; spot systemic risk; justify audit resource | `index.md`, `03-report-pages.md`, `04-risk-candidate-rules.md` | "Report to the board" guide; coverage KPI (tested vs planned); KPI/KRI definitions; sample board pack; screenshots of a finished report |
| **GRC / Compliance Analyst** | One findings register feeding everything; build and refresh the dashboard; link findings to SoA, risks and owners; prepare 9.3 inputs | `01`, `02`, `06`, `04` | Findings/NC tracker; code mapping from audit to dashboard; SoA link-up; management-review checklist |
| **Internal Auditor / Lead Auditor** | Risk-based three-year programme (9.2.2); schedule the year; plan and record tests per control; issue consistent reports; verify closure | `method.md`, `how-it-was-built.md`, `control-based-schedule.md`, `audit-schedule-formulas.md`, both report pages | One canonical method and workbook; test prompts per control; independence/competence matrix; follow-up and closure procedure; audit-trail log |
| **Control Owner / IT Ops** | Know when and on what they will be audited; prepare evidence; respond to and close findings on time | Nothing aimed at them | Auditee guide; evidence lists by theme; corrective-action plan template; timescales on one page |
| **Risk Manager** | Decide which findings become risks; keep register and findings in step; run the workshop | `04-risk-candidate-rules.md`, page 4 of `03` | Workshop agenda and decision log; worked example of a promoted candidate |
| **Data Protection / Privacy Officer** | See privacy-relevant controls (A.5.33, A.5.34, A.8.10–A.8.12) across entities; evidence accountability | Only indirectly (theme RT-03, "Data Protection" audit) | Privacy lens: control subset, filtered report view, pointers to ISO/IEC 27701 and UK GDPR Arts 5(2) and 32 |
| **Security Engineer** | Know which A.8 controls are High and why; supply evidence efficiently; turn findings into backlog items | `control-based-schedule.md` (A.8 rows) | Evidence guide for A.8; automatable evidence ideas; fields for converting a finding into a ticket |
| **SMB owner / first-time implementer** | Understand what an audit programme is; start small without Power BI; be ready for Stage 2 | Concepts in `internal-audit-planner/index.md` | "Start here" path; single-entity, one-year plan; glossary; what to skip |

I would fold **top management / management-review chair** into the CISO page, and not add a certification-body auditor role.

---

## 3. Recommended information architecture

Rename the site to something like **"ISO 27001 assurance kit: audit planner and Power BI dashboard"**.

```text
Start here          What this kit is · Choose your path (role pages) · Worked example · Glossary
Plan your audit     Concepts · Method · Build the plan in Excel · Formula reference · Schedule the year · Location matrix
programme
Run an audit        Audit process · Audit report template · Auditee guide · Follow-up and closure
Track findings      Findings tracker · Finding codes and mapping · Risk-candidate rules
and risks
Report to the board KPIs and KRIs · Dashboard report pages · Management review pack
Build the dashboard Data model · Theme and style · Build checklist
Templates and downloads
About               Changelog · Licence · Contributing and feedback
```

| Current page | New home | Action |
| --- | --- | --- |
| `index.md` | Start here › What this kit is | **Rewrite** to cover both kits, with a flow diagram. Move finding types to the glossary. |
| `01-source-workbook-spec.md` | Track › Findings tracker | **Rename**; make it the canonical register. |
| `02-data-model.md` | Build › Data model | **Keep**; drop or caption the ASCII diagram. |
| `03-report-pages.md` | Board › Dashboard report pages | **Keep**; move thresholds to the KPI page. |
| `04-risk-candidate-rules.md` | Track › Risk-candidate rules | **Keep**. |
| `05-theme-and-style.md`, `06-build-checklist.md` | Build | **Keep**. |
| `internal-audit-planner/index.md` | Plan › Concepts | **Keep**; remove dated links. |
| `method.md` | Plan › Method | **Merge** into one rule set (High/Medium/Low); state the 9.2 timing choice. |
| `how-to-use.md` | Plan › Build the plan in Excel | **Merge**; keep the Control List steps, and drop or relabel the original-plan steps. |
| `how-it-was-built.md` | Plan › Formula reference | **Rename**. |
| `control-based-schedule.md` | Start here › Worked example (schedule step) | **Keep**; move its links into the generator. |
| `audit-schedule-formulas.md` | Plan › Schedule the year | **Rewrite** against the published workbook; remove dates and diary notes. |
| `audit-report-template.md` + report half of `template-and-process.md` | Run › Audit report template | **Merge** into a single template. |
| Process half of `template-and-process.md` | Run › Audit process | **Split** out. |
| `sample-plan.md` | Archive | **Retire**, or relabel as "Alternative: manual tiered plan". |
| `location-matrix.md` | Plan › Location matrix | **Keep**; regenerate from the control-based plan. |
| Both `downloads.md` pages | Templates and downloads | **Merge**; generate from a manifest. |

---

## 4. Content to add

### Quick wins

1. **Role landing pages**: eight short pages, each with three outcomes and "start with these pages".
2. **Glossary**: Major/Minor NC, OFI, Observation, Gap, audit trail, correction vs corrective action, SoA, home audit, control-month, central/local/physical, risk candidate, KPI vs KRI.
3. **Finding-code mapping**: `MAJNC` → NC + High/Critical, `MINNC` → NC + Medium, `OFI` → OFI, Observation → OBS, and `TRAIL` as a tracked open item rather than a finding. Add the Power Query snippet. This single table joins the two halves of the site.
4. **Timescales page**: correction 1 month, corrective-action plan 30 days, Major 3 months, Minor and OFI 6 months, plus the one-year OFI rule. These currently repeat across three pages and two `.docx` files.
5. **KPI/KRI definitions**: for each leadership measure in `dax/measures.dax`, give the definition, threshold, owner and "what to do if red". Add **audit coverage % (tested vs planned)** and **High controls tested this year**.
6. **Auditee guide** for control owners.
7. **Changelog**, replacing all dated headings.

### Medium builds

1. **End-to-end worked example** from *one* fictional data set:
    1. Control list and SoA.
    2. Three-year coverage plan.
    3. Monthly schedule.
    4. One merged report (for example A.5.15, Local IT, April 2027).
    5. Its findings entered in the tracker.
    6. Those findings appearing on dashboard pages 1 and 4.

    Each step gets a download and a screenshot.
2. **Findings/NC tracker**: extend the Internal Audit Findings sheet with `Audit_ID`, `Result_Code`, `Correction_Due`, `CAP_Due`, `Verified_By`, `Verified_Date`, `Retest_Month` and `Linked_Risk`. Both the mail merge and Power BI then read from this one workbook.
3. **SoA link-up**: a minimal SoA sheet (applicable, justification, status, operation) that drives the Control List, plus a dashboard visual for "applicable controls not tested this cycle".
4. **Follow-up and closure procedure**, with an audit-trail log.
5. **Management review pack**: 9.3 inputs mapped to dashboard visuals.
6. **Risk workshop kit**: agenda, plus a promote/reject decision log.

### Bigger builds

- A published `.pbit` with screenshots, so readers can see the report before building it.
- Privacy lens and ISO/IEC 27701 pointers.
- Auditor competence and independence matrix.
- Evidence library by Annex A theme.
- Single-entity, one-year SMB variant with no Power BI.

---

## 5. UX and quality improvements

**Page template.** Every task page should open with the same block:

1. Purpose
2. Who it's for (role links)
3. Inputs
4. Outputs
5. Tools needed (for example Excel 365)
6. Steps
7. Downloads
8. Next step

Hold it in a snippet so pages cannot drift.

**Naming:**

- Use sentence case for every title and an en dash for ranges.
- Make nav labels match H1s. At the moment the nav says "Audit report template" but the H1 says "Control-based audit report template (Word + Mail Merge)".
- Use one term per concept: Operation = Central/Local/Physical, and tiers = High/Medium/Low.

**Versioning:**

- Add `about/changelog.md` and tag releases.
- Remove `archive/` from `main`, because git history already provides rollback.
- Make the generators own every line of generated pages.
- Add CI that reruns the generators and fails on a diff.

**Downloads:**

- Keep one YAML manifest with file, description, version, required software and source script. Generate the downloads page and the `hooks.py` list from it.
- Move `tools/build_audit_template.py` into `scripts/` and output to `sample-data/`.
- Add file size and "last updated" to each entry.
- Collapse the duplicate raw-URL column.
- Use one naming pattern (`_SAMPLE`/`_TEMPLATE` or `_EXAMPLE`/`_DRAFT`, not both).

**Search:**

- Put synonyms in the glossary (nonconformity, non-conformity, NC; SoA).
- Add role tags.
- At present "GDPR" returns nothing, and "findings tracker" returns 16 loosely related pages.

**Accessibility:**

- Give ASCII diagrams in `02` and `03` a text equivalent.
- Add alt text to future screenshots.
- Put a lead-in sentence before each table.
- Check white-on-`#2E6B8A` table headers in dark mode.
- Keep the matrix's practice of colour plus text.

**Mobile.** Layout is sound. For the 116-row tables, put a summary first and place the full table in a collapsible `???` block.

**Licence:**

- Keep MIT for code, and add CC BY 4.0 for documentation and templates.
- Replace "the repository owner" in `LICENSE` with a name or handle.
- Reuse the location matrix's good note that control titles are short references and the standard must be bought.

**Feedback:**

- Enable Issues, with templates (bug, suggestion, "didn't work in my Excel version").
- Give giscus its own Comments category.
- Add `CONTRIBUTING.md`.

**Build:**

- Install the deploy workflow.
- Pin `mkdocs-material`.
- Add a link checker.
- Plan for Material's end of life.

---

## 6. Risks: keeping it generic

No employer, client or real person names were found in pages, workbooks or document properties (Office metadata shows only "openpyxl", "python-docx" or the template name). Some content does read as if it was taken from a real audit universe:

| Item | Where | Risk | Recommendation |
| --- | --- | --- | --- |
| "Client Onboarding and Access Lockdown", "Client Services Systems", "Asset Management and BYOD", "Problem Management" | `control-based-schedule.md`, `scripts/generate_control_based_workbook.py`, workbook | Specific in-house function names that colleagues could recognise | Rename generically, for example "Customer onboarding and access" or "Endpoint and asset management" |
| HQ (UK) + FR/DE/ES, UK Site A, DE Site 1/2, "professional-services group" | Planner pages, process template | Combined with the audit titles, this could fingerprint an organisation | Use Entity A–D and Site 1–n |
| "Anything RED must be updated…", "auditees and Department Heads", "statement of deadline amendment", HQ018/FR018, 20 working days | Mail-merge `.docx`, `template-and-process.md` | Reads like an in-house template | Rewrite in neutral wording; change the reference example |
| Owner names (J. Bennett, A. Rahman, M. García, R. Okonkwo…) | `sample-data/owners.csv`, `scripts/generate_sample_data.py` | Realistic names could match real colleagues | Use "Owner 01 – Information Security Lead" |
| Dated notes describing an evolving live workbook | `archive/`, `audit-schedule-formulas.md` | Signals the content mirrors a current programme | Remove; rely on git history |

Add a line to `CONTRIBUTING.md`: no real organisation, site, person or finding text in examples.

---

## 7. Phased roadmap

### Phase 1: one week (make it coherent)

- [ ] Genericise audit titles, entities, owner names and template wording; regenerate the samples.
- [ ] Remove dated headings, dated links and "What didn't work" notes; start the changelog.
- [ ] Rewrite `audit-schedule-formulas.md` against the published workbook (Control List column O, Coverage Plan `F:H`) and test it in Excel 365.
- [ ] Fix the mail-merge "None – None" output and its instructions; add a flat `Mail Merge Source` tab with `Audit_ID`.
- [ ] Merge the downloads pages and add the missing files. Move the template builder into `scripts/` and `hooks.py`, and the hand-added links into the generator.
- [ ] Restructure the nav into the section 3 groups and remove the duplicate "Downloads".
- [ ] Add the glossary, finding-code mapping and timescales pages.
- [ ] Enable Issues or a Comments category; pin dependencies; install the deploy workflow.

### Phase 2: one month (serve the roles)

- [ ] Write the role landing pages and the "Choose your path" page.
- [ ] Use one method (High/Medium/Low) with the 9.2 timing documented; retire `sample-plan.md`; regenerate the location matrix from the control-based plan.
- [ ] Merge to one report template, keeping the Control Test Record and Observation; split out the audit process page.
- [ ] Build the findings/NC tracker and SoA sheet; add the KPI/KRI page and coverage measures.
- [ ] Publish the end-to-end worked example.
- [ ] Write the Auditee guide, the follow-up and closure procedure, and the risk workshop kit.
- [ ] Apply the page template, role tags and accessibility fixes; add the CC BY 4.0 licence and `CONTRIBUTING.md`.

### Phase 3: later

- [ ] `.pbit` with screenshots; management review and board pack examples.
- [ ] Privacy lens; Security Engineer evidence library; SMB variant; auditor competence matrix.
- [ ] CI that regenerates artefacts and fails on drift; link checker; migration plan off Material before May 2027; tagged releases.
