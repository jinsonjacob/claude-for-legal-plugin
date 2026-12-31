---
name: pro-party
description: >-
  Review an attached or named agreement for clauses that materially favor one
  party. Use when the reviewer asks who benefits, which terms are one-sided,
  or how to rebalance or negotiate asymmetric terms.
argument-hint: "[agreement or attachment] [optional party to represent]"
---

# Pro-party clauses

Read [review context](../../references/review-context.md) and use the [pro-party report](../../assets/pro-party-report.md).

1. Identify each party's role from the agreement. Use the reviewing party the user names. When the reviewer has not chosen a side, review both sides and offer balanced language. If the user requests party-specific negotiating advice but their role is ambiguous, ask which party they represent.
2. Look for asymmetric rights, obligations, discretion, cost, or exposure. Compare operative clauses and their exceptions side by side. Examples include unilateral renewal or amendment, different termination or cure rights, indemnity scope, caps and carve-outs, IP or data-use rights, and access to remedies. Trace related provisions that offset or amplify the asymmetry, including separate caps or objections elsewhere in the package.
3. For each material imbalance, cite the relevant provisions, name the favored and burdened parties using the agreement's roles, and explain the practical consequence. Note any documented business rationale or protection elsewhere that changes the assessment. An allocation can be deliberate and still worth surfacing.
4. Recommend an appropriate response for the stated perspective. For a term adverse to the reviewer, propose a targeted edit, such as notice and an objection right, an objective trigger, a narrower carve-out, or reciprocal treatment where the parties' roles are comparable. For a term that benefits the reviewer, explain when to retain it and what a narrower fallback would preserve. If no side is stated, propose a balanced alternative. Mark deal inputs that require confirmation and include draft language when feasible.

Return a review of material asymmetries in the available documents. If no such clauses are found, state the scope of that result.

## Chart report

Use the [impact and report guidance](references/report-guidance.md) to prepare
this skill's review JSON in a private scratch location. Render a single-chart
HTML report to the requested location or an unused `pro-party-report.html` in the
session's output directory.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/render_report.py" "<review.json>" "<report.html>"
```

Return the HTML report and a short summary. Its High, Moderate, and Low impact
labels jump to their findings and suggested improvements. If HTML generation is
unavailable, return the same counts and findings inline using the report template.
