---
name: missing-clause
description: >-
  Review an attached or named agreement for missing clauses and missing material
  elements within existing clauses. Use when the reviewer asks what provisions
  are absent, what the agreement should cover, or what language to add.
argument-hint: "[agreement or attachment] [optional playbook or deal context]"
---

# Missing clauses

Read [review context](../../references/review-context.md) and use the [missing-clause report](../../assets/missing-clause-report.md).

1. Establish the agreement type and scope from the documents. Start with the supplied playbook or deal requirements. Otherwise, consider the mechanisms the transaction needs to work. For example, check acceptance and change control when services include deliverables, use and return of information when confidential material is exchanged, and transition obligations when the deal depends on an ongoing service.
2. Search for each applicable term across the readable contract package. Check for equivalent wording under a different heading, protection split across several provisions, and terms in exhibits or amendments. Flag a **missing clause** when the applicable protection or mechanism is absent from the available agreement and related documents. Flag a **missing element** when a term is present but lacks a material piece, such as a notice method or a deadline. If an unread provision could supply the term, record the item as **unable to verify** and identify what would resolve it.
3. For each finding, explain what is missing, why it matters for this deal, and which requirement or assumption supports it. Cite nearby sections or the related requirement and identify where to insert or amend the language.
4. Propose concise insertion or replacement language where the available terms support it. Identify open deal points as placeholders and note any definitions, cross-references, or schedules that need a conforming edit.

Return a review scoped to the available material. If no gaps are identified, say so for that scope and list any unresolved sources.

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
