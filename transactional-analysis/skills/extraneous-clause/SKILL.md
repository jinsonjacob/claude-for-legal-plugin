---
name: extraneous-clause
description: >-
  Review an attached or named agreement for extraneous clauses, including
  irrelevant template language, obsolete provisions, and redundant text.
  Use when the reviewer asks what to remove, consolidate, or clarify.
argument-hint: "[agreement or attachment] [optional playbook or deal context]"
---

# Extraneous clauses

Read [review context](../../references/review-context.md) and use the [extraneous-clause report](../../assets/extraneous-clause-report.md).

1. Identify the deal scope, documents that govern it, and any related or contingent obligations. Look for leftover language from another transaction, legacy terms superseded by an amendment, duplicate clauses with the same effect, unused definitions, and provisions that depend on a feature or service outside the deal scope.
2. Before suggesting removal, trace definitions and references to and from the clause. Compare the scope, triggers, exceptions, survival, and remedies of provisions that appear to overlap. A parallel clause may cover a different party, asset, or event. Check whether exclusions, savings provisions, or schedules rely on it. If an unavailable document could justify the clause, identify the dependency and request confirmation.
3. For each finding, cite the section and short excerpt. Explain why the clause appears extraneous in this transaction, identify any operative function to preserve, and propose a specific action.
4. Recommend deletion when the clause serves no identified function, consolidation when another provision can carry the necessary terms, or narrowing when part of the clause still applies. Include replacement wording where useful and list any affected references or definitions. If the answer turns on an open fact, state the proposed action conditional on that fact.

Return only findings about deal relevance, redundancy, or obsolete text. If no candidates are found, report that result for the material reviewed.

## Chart report

Use the [impact and report guidance](references/report-guidance.md) to prepare
this skill's review JSON in a private scratch location. Render a single-chart
HTML report to the requested location or an unused `extraneous-clause-report.html` in the
session's output directory.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/render_report.py" "<review.json>" "<report.html>"
```

Return the HTML report and a short summary. Its High, Moderate, and Low impact
labels jump to their findings and suggested improvements. If HTML generation is
unavailable, return the same counts and findings inline using the report template.
