# Transactional Analysis

Review an attached agreement for one clause issue or run all three reviews
together. Each review cites the agreement and proposes edits.

| Claude Code command | Use it to |
|---|---|
| `/transactional-analysis:comprehensive-analysis` | Run all three reviews and generate an HTML report with one donut chart per category and suggested improvements for each finding. |
| `/transactional-analysis:missing-clause` | Find missing provisions or missing material elements and propose language to add. |
| `/transactional-analysis:extraneous-clause` | Identify irrelevant, redundant, or obsolete clauses and suggest what to delete, consolidate, or narrow. |
| `/transactional-analysis:pro-party` | Identify who benefits from material asymmetries and suggest how to retain, negotiate, or rebalance them. |
| `/transactional-analysis:clause-remediation` | Apply selected fixes from any of the reviews and return a revised agreement or amendment schedule with a change log. |

With the `claude-for-legal` marketplace added, install the plugin using
`/plugin install transactional-analysis@claude-for-legal`. Attach the agreement
or pass its file path when invoking a skill. Include any related exhibits,
the applicable playbook, and the party you represent when relevant.

For example, attach a vendor agreement and run
`/transactional-analysis:pro-party Review from the customer's perspective`.
The [review reference](./references/review-context.md) and [report templates](./assets/)
are included in the plugin. You can start with the agreement alone.

Each individual review produces one donut chart. The comprehensive review
puts all three charts in one report. Click **High impact**, **Moderate impact**,
or **Low impact** to jump to the corresponding findings and suggested
improvements. Open verification items appear separately from the confirmed
counts. The HTML reports render locally with Python 3 and open in a browser.

To try the plugin from a local checkout, run this from the repository root.

```bash
claude --plugin-dir ./transactional-analysis
```

After reviewing the findings, provide the current agreement and the review
reports to `/transactional-analysis:clause-remediation`. For example,
“Apply M1 and E2, and revise P1 from the Buyer's perspective.” It reconciles
overlapping fixes, preserves the agreement's structure, and records the
changes and open questions. The skill uses the available document tools for
a revised copy, with tracked changes where supported, or supplies an amendment
schedule when native editing is unavailable.
