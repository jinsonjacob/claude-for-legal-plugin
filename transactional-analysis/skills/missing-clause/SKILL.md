---
name: missing-clause
description: >-
  Review an attached or named agreement for missing clauses and missing material
  elements within existing clauses. Prioritize gaps with a practical deal
  consequence and propose usable amendments. Use to find missing terms or
  compare missing-clause reviews.
argument-hint: "[agreement or attachment] [optional playbook or deal context]"
---

# Missing clauses

Read [review context](../../references/review-context.md) and use the [missing-clause report](../../assets/missing-clause-report.md).

1. Establish the agreement type and scope from the documents. Start with the supplied playbook or deal requirements. Otherwise, consider the mechanisms the transaction needs to work. For example, check acceptance and change control when services include deliverables, use and return of information when confidential material is exchanged, and transition obligations when the deal depends on an ongoing service.
2. Search for each applicable term across the readable contract package. Check for equivalent wording under a different heading, protection split across several provisions, and terms in exhibits or amendments. Flag a **missing clause** when the applicable protection or mechanism is absent from the available agreement and related documents. Flag a **missing element** when a term is present but lacks a material piece, such as a notice method or a deadline. If an unread provision could supply the term, record the item as **unable to verify** and identify what would resolve it.
3. Prioritize by what could happen in this transaction if the gap stays open. Identify who is affected and when. Lead with gaps that could block closing, impair a material right or remedy, or change who bears a significant cost. Group issues when they describe the same consequence and are addressed by the same fix. Keep issues separate when either gap would still matter after fixing the other.
4. For each finding, cite the relevant section or requirement, explain the consequence, and propose a concrete insertion or replacement using the agreement's defined terms. Name where it goes, who must act, and the trigger, timing, or evidence where relevant. Mark open deal points as placeholders and identify necessary conforming edits. If the fix depends on a commercial choice, state the decision and give options appropriate to the stated perspective.

Lead the summary with the most material findings and the edits or decisions
they call for. Report counts after grouping overlapping findings. Separately
list unresolved questions that could affect the review. If no gaps are
identified, state the scope reviewed and any unavailable sources.

## Compare reviews

When the user supplies multiple missing-clause reports for comparison, align
their findings by underlying issue. Use counts as a summary of coverage and
base the comparison on material issues and the usability of the fixes. Check
each material finding against the same agreement, version, and any playbook
if available.
If you only have the reports, attribute their claims and flag what the contract
would need to confirm. Separate issues both reports found, material issues
unique to one report, and differences in grouping or impact. Compare whether
each proposed fix addresses the consequence, can be located in the agreement,
and gives draft wording or a specific decision with the facts needed to make it.
Use the [impact and report guidance](references/report-guidance.md) to resolve
classification questions. Give the comparison directly unless the user also
asks for a new missing-clause review.

## Chart report

Use the [impact and report guidance](references/report-guidance.md) to prepare
this skill's review JSON in a private scratch location. Render a single-chart
HTML report to the requested location or an unused `missing-clause-report.html` in the
session's output directory.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/render_report.py" "<review.json>" "<report.html>"
```

Return the HTML report and a short summary. Its High, Moderate, and Low impact
labels jump to their findings and suggested improvements. If HTML generation is
unavailable, return the same counts and findings inline using the report template.
