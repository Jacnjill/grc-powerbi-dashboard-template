---
comments: true
purpose: Give the privacy officer a view of the controls that protect personal data, across entities, from the same plan and register.
roles: [privacy, grc, ciso]
inputs: The plan, the findings tracker and the dashboard.
outputs: A privacy control set, a filtered dashboard view and evidence of accountability.
tools: Excel; Power BI Desktop for the filtered page (optional).
downloads: [Findings_Tracker_TEMPLATE.xlsx, Internal_Audit_Plan_Control_Based_SAMPLE.xlsx]
next: {title: KPIs and KRIs, url: ../report/kpis-and-kris.md}
---

# Privacy lens

ISO/IEC 27001 is not a privacy standard, but many of its controls protect personal data. The internal audit programme is good evidence that those controls are tested, which supports the accountability principle in data-protection law (for example GDPR Article 5(2) and security of processing in Article 32, or the equivalent in your jurisdiction).

This page picks out the privacy-relevant controls, shows how to see them in one view, and points to the privacy standards.

## The privacy control set

The table lists the controls most privacy officers want to follow, with their place in the fictional sample plan. Most sit under risk theme **RT-03 Data protection and confidentiality**.

| Control | Name | Why it matters for privacy | Sample priority | Home audit | Sample months (2027 / 2028 / 2029) |
| --- | --- | --- | --- | --- | --- |
| A.5.34 | Privacy and protection of PII | The core privacy control: identify and meet PII obligations | High | Data Protection | Jan / Jan / Jan |
| A.5.33 | Protection of records | Retention and integrity of records, including personal data | High | Data Protection | Jan / Jan / Jan |
| A.5.31 | Legal, statutory, regulatory and contractual requirements | The register of data-protection obligations | Medium | Data Protection | Jan / — / Jan |
| A.5.12, A.5.13 | Classification and labelling | Personal data is identified and handled by class | High | Data Protection | Jan / Jan / Jan |
| A.5.14 | Information transfer | Transfers of personal data, including outside the organisation | Low | Information Classification | Mar / — / — |
| A.5.19, A.5.20 | Supplier relationships and agreements | Processors and their contract terms | Medium (A.5.19), High (A.5.20) | Supplier Management | A.5.19: — / Apr / Apr; A.5.20: Apr each year |
| A.5.24, A.5.26 | Incident planning and response | Personal-data breach handling and notification | Medium | Data Protection, Local IT | See the [worked schedule](../plan/worked-schedule.md) |
| A.6.6 | Confidentiality agreements | Staff and contractor confidentiality | Low | HR Security | — / Jun / — |
| A.8.10 | Information deletion | Deleting personal data when no longer needed | High | Local IT | Apr / Apr / Apr |
| A.8.11 | Data masking | Pseudonymisation and masking | Medium | Local IT | Apr / Apr / — |
| A.8.12 | Data leakage prevention | Preventing unauthorised disclosure | High | Asset and Endpoint Management | Feb / Feb / Feb |
| A.8.24 | Use of cryptography | Encryption of personal data | High | Software Engineering | Aug / Aug / Aug |

If a privacy-relevant control is only Low in your plan but processes high-risk personal data, use a [priority override](../plan/method.md#overrides) and record the reason.

## A filtered view

**In the tracker:** filter the Internal Audit Findings tab on `Risk_Theme_ID` = `RT-03`, or on the control IDs above.

**In Power BI:** duplicate the Findings by Type page, name it *Privacy*, and add a page-level filter on `Dim Control[Control_ID]` for the controls above (or on `Dim Risk Theme[Risk_Theme_ID]` = `RT-03`). Keep the Entity slicer: it shows which entities have open privacy-relevant findings. Optionally add a calculated column on Dim Control:

```dax
Is Privacy Relevant =
Dim Control[Control_ID] IN {
    "A.5.12", "A.5.13", "A.5.14", "A.5.19", "A.5.20", "A.5.24", "A.5.26",
    "A.5.31", "A.5.33", "A.5.34", "A.6.6", "A.8.10", "A.8.11", "A.8.12", "A.8.24"
}
```

## Pointers to privacy standards and law

- **ISO/IEC 27701** extends an ISMS into a privacy information management system. If you use it, add its controls as extra rows in the plan's Control List and SoA, with their own home audit.
- **ISO/IEC 29100** sets out privacy principles and terminology.
- **Data-protection law**: under the GDPR (and laws modelled on it), accountability (Article 5(2)), security of processing (Article 32), processor contracts (Article 28) and breach notification (Articles 33 and 34) map closely to the controls above.

This page is not legal advice. Confirm your obligations with your legal adviser.
