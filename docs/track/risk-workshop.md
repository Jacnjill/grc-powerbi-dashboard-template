---
comments: true
purpose: Run a short, repeatable workshop that decides which risk candidates go on the risk register.
roles: [risk, ciso, grc]
inputs: Report page 4 (risk candidates), the findings tracker and the risk register.
outputs: A decision log, new or updated risks, and links back to the findings.
tools: Power BI (or the tracker), and your risk register.
downloads: [Findings_Tracker_TEMPLATE.xlsx]
next: {title: Privacy lens, url: privacy-lens.md}
---

# Risk workshop

The dashboard flags **risk candidates**; people decide. This pack makes that decision quick and recorded. Run it quarterly, or before each management review.

## Before the workshop

The GRC analyst prepares:

1. An export of report page 4's candidate table: theme or control, candidate score, the criteria that fired, open findings, and any linked risk.
2. For each candidate, the findings behind it (from the tracker), with entity, age and owner.
3. The current entries in the risk register for the same themes.

Circulate it two working days ahead.

## Agenda (60 minutes)

| Time | Item | Lead |
| --- | --- | --- |
| 5 min | Purpose, and decisions from the last workshop | Risk manager |
| 10 min | **Already on the register**: candidates with a linked risk. Is the treatment moving? Are flags still firing? | Risk owners |
| 30 min | **New candidates**, highest score first. For each: what is the systemic issue, and does it meet the [criteria](risk-candidate-rules.md)? Decide: promote, reject, or watch. | Risk manager |
| 10 min | **Tuning**: are the thresholds too tight or too loose? (see [tuning the rules](risk-candidate-rules.md#tuning-the-rules)) | GRC analyst |
| 5 min | Actions and owners | Risk manager |

Attendees: risk manager (chair), CISO or deputy, GRC analyst, the internal audit lead, and the owners of the themes on the list.

## Decision log

Keep one row per candidate per workshop, in a tab next to your risk register or in the tracker. The columns:

| Column | Example |
| --- | --- |
| Workshop date | 15 Apr 2027 |
| Candidate (theme or control) | RT-06 Incident response and resilience |
| Score and criteria | 55: cluster of OFIs and OBS; open NC at Entity B |
| Findings | IA-2027-001, IA-2027-002, IA-2027-003 |
| Decision | Promote / Reject / Watch / Already on register |
| Reason | Already on register as R-014; treatment on track |
| Risk ID | R-014 |
| Risk owner | Owner 01 |
| Next review | Next workshop |

## After the workshop

- For each promoted candidate, follow [promoting a candidate](risk-candidate-rules.md#promoting-a-candidate-governance): owner, likelihood and impact, treatment, due date.
- Write the risk ID into `Linked_Risk` in the tracker and on the Control Maturity sheet, so the candidate shows as *Already on register* next time.
- Leave the findings open: they close on their own evidence.
- Report the number of new, rejected and watched candidates to the management review.
