# Transactional review report data

The renderer accepts one UTF-8 JSON object. Use the same agreement scope for
all categories. Enter one row for each distinct confirmed issue. Recommendations
can include conditional terms and placeholders for unresolved deal inputs.

## Impact

- **High** — material effect on core obligations, exposure, rights, or remedies.
- **Moderate** — meaningful operational or negotiation effect that warrants a change.
- **Low** — limited drafting or administrative effect.

Use `high`, `moderate`, or `low` for each finding. Impact describes the
transactional consequence. If the existence of a finding depends on an unread
document or an unresolved fact, put it in `unresolved`. It will display beside
its category and will stay out of the chart count.

## JSON example

All top-level fields are required. For a comprehensive report, include all
three keys in `reviews` as shown below. For an individual report, include
only that skill’s key. Use empty arrays when there are no findings or open
verification items.

```json
{
  "agreement": "Example services agreement, draft v2",
  "scope": "Main agreement and Schedule A reviewed. Exhibit B unavailable.",
  "basis": "Reviewer-supplied services checklist and agreement terms.",
  "perspective": "Customer",
  "reviews": {
    "missing-clause": {
      "findings": [
        {
          "title": "No acceptance procedure for deliverables",
          "impact": "moderate",
          "source": "Section 3 and Schedule A; services checklist item 4",
          "effect": "The parties have no agreed window for accepting or rejecting a deliverable.",
          "improvement": "Add an acceptance procedure after section 3. Specify the review window, objective criteria, a rejection notice, and a cure process."
        }
      ],
      "unresolved": []
    },
    "extraneous-clause": {
      "findings": [],
      "unresolved": ["Confirm whether Exhibit B uses the definition of Hosted Service."]
    },
    "pro-party": {
      "findings": [],
      "unresolved": []
    }
  }
}
```

For a pro-party finding, identify who benefits and who bears the burden in
`effect`. For an extraneous clause, name the language to remove or revise in
`improvement`. For a missing clause, identify the insertion point and provide
proposed terms. Keep source locators readable and include short excerpts when
they help the reviewer verify the finding.
