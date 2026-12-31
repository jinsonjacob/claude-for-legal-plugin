---
name: comprehensive-analysis
description: >-
  Review an agreement for missing clauses, extraneous clauses, and terms that
  favor one party in one pass. Use when the reviewer asks for comprehensive
  transactional analysis, all three clause checks, or an issue dashboard with
  proposed improvements.
argument-hint: "[agreement or attachment] [optional playbook or party]"
---

# Comprehensive transactional analysis

Use the [shared review context](../../references/review-context.md) to identify
the agreement, available documents, comparison basis, and reviewing party.
Read the agreement package once and use the same scope and assumptions for all
three reviews. Ask for a readable agreement if none is available. If the user's
side is unknown, review the allocation from both sides.

## Run all three reviews

Apply each existing skill's workflow to the same agreement package. Collect the
results for the combined report.

1. [Missing clause](../missing-clause/SKILL.md). Find absent protections or
   incomplete provisions and propose additions or replacements.
2. [Extraneous clause](../extraneous-clause/SKILL.md). Find irrelevant,
   redundant, or superseded language and propose deletions, consolidations,
   or narrower wording.
3. [Pro-party](../pro-party/SKILL.md). Identify the party favored by each
   material asymmetry and offer edits or negotiation options.

Use one finding per distinct issue within a category. A section can appear
under more than one category if each finding describes a distinct problem.
When related findings call for the same edit, cross-reference the related
section or finding and make the proposals consistent. For every finding, cite
the agreement location or related provision, describe the practical effect,
and give a concrete improvement. Use exact excerpts when they clarify the
evidence. Record questions that depend on unavailable provisions or unresolved
facts as open verification items in the relevant category.

## Build the report

Read the [impact and report guidance](references/report-guidance.md).
Classify confirmed findings by practical impact using that reference. Prepare
the report JSON in a private scratch location and choose the user's requested
destination or an unused `transactional-analysis-report.html` in the session's
output directory. Run the bundled renderer with Python 3.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/render_report.py" "<review.json>" "<report.html>"
```

Return the HTML report and a short summary of confirmed counts, priority
improvements, and unresolved items. Each category gets its own donut showing
confirmed findings by impact. Each impact label jumps to its findings.
Check that the counts match the findings and
that each finding has an improvement. If HTML generation is unavailable,
return the three categories with the same impact counts, findings, and
improvements inline.
