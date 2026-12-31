#!/usr/bin/env python3
"""Render the comprehensive review as a self-contained HTML report."""

import argparse
from collections import Counter
from html import escape
import json
from pathlib import Path
from string import Template


CATEGORIES = {
    "missing-clause": "Missing clauses",
    "extraneous-clause": "Extraneous clauses",
    "pro-party": "Pro-party clauses",
}
IMPACT_COLORS = {"high": "#9d2941", "moderate": "#a65b00", "low": "#17685c"}
FINDING_FIELDS = ("title", "impact", "source", "effect", "improvement")
TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "comprehensive-report.html"


def text_field(obj, key, location):
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{location}.{key} must be non-empty text")
    return value.strip()


def read_review(reviews, category):
    review = reviews[category]
    location = f"reviews.{category}"
    if not isinstance(review, dict):
        raise ValueError(f"{location} must be an object")
    findings = review.get("findings")
    unresolved = review.get("unresolved")
    if not isinstance(findings, list) or any(not isinstance(item, dict) for item in findings):
        raise ValueError(f"{location}.findings must be an array of objects")
    if not isinstance(unresolved, list) or any(
        not isinstance(item, str) or not item.strip() for item in unresolved
    ):
        raise ValueError(f"{location}.unresolved must be an array of non-empty strings")

    validated = []
    for index, item in enumerate(findings):
        item_location = f"{location}.findings[{index}]"
        finding = {key: text_field(item, key, item_location) for key in FINDING_FIELDS}
        if finding["impact"] not in IMPACT_COLORS:
            raise ValueError(f"{item_location}.impact must be high, moderate, or low")
        validated.append(finding)

    impact_order = {impact: index for index, impact in enumerate(IMPACT_COLORS)}
    validated.sort(key=lambda finding: impact_order[finding["impact"]])
    return validated, [item.strip() for item in unresolved]


def render_chart(title, findings, unresolved_count):
    counts = Counter(finding["impact"] for finding in findings)
    total = len(findings)
    position = 0
    segments = []
    legend = []
    for impact, color in IMPACT_COLORS.items():
        count = counts[impact]
        if count:
            start = position / total * 100
            position += count
            end = position / total * 100
            segments.append(f"{color} {start:.6f}% {end:.6f}%")
        legend.append(
            f'<li><span aria-hidden="true" class="swatch" style="background:{color}"></span>'
            f'{impact.capitalize()} impact <strong>{count}</strong></li>'
        )

    fill = f"conic-gradient({', '.join(segments)})" if total else "#d5e0df"
    return (
        f'<section class="chart"><h2>{title}</h2>'
        f'<div class="donut" aria-hidden="true" style="background:{fill}"><span>{total}</span></div>'
        f'<p class="summary-note">Confirmed findings <strong>{total}</strong></p>'
        f'<ul class="legend">{"".join(legend)}</ul>'
        f'<p class="summary-note">Open verification items <strong>{unresolved_count}</strong></p></section>'
    )


def render_findings(title, findings, unresolved):
    cards = []
    for finding in findings:
        item = {key: escape(value) for key, value in finding.items()}
        cards.append(
            f'<article class="finding"><h3>{item["title"]}</h3>'
            f'<p><strong>Impact</strong> {item["impact"].capitalize()}</p>'
            f'<p><strong>Source</strong> {item["source"]}</p>'
            f'<p><strong>Practical effect</strong> {item["effect"]}</p>'
            f'<p><strong>Suggested improvement</strong> {item["improvement"]}</p></article>'
        )
    content = "".join(cards) or "<p>No confirmed findings in the material reviewed.</p>"
    if unresolved:
        questions = "".join(f"<li>{escape(item)}</li>" for item in unresolved)
        content += f'<div class="unresolved"><h3>Open verification items</h3><ul>{questions}</ul></div>'
    return f'<section class="findings"><h2>{title}</h2>{content}</section>'


def render_report(report):
    if not isinstance(report, dict):
        raise ValueError("report must be a JSON object")
    metadata = {
        field: escape(text_field(report, field, "report"))
        for field in ("agreement", "scope", "basis", "perspective")
    }
    reviews = report.get("reviews")
    if not isinstance(reviews, dict) or reviews.keys() != CATEGORIES.keys():
        raise ValueError(f"reviews must contain exactly: {', '.join(CATEGORIES)}")

    charts = []
    sections = []
    for category, title in CATEGORIES.items():
        findings, unresolved = read_review(reviews, category)
        charts.append(render_chart(title, findings, len(unresolved)))
        sections.append(render_findings(title, findings, unresolved))
    return Template(TEMPLATE.read_text(encoding="utf-8")).substitute(
        **metadata, charts="\n".join(charts), sections="\n".join(sections)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path, help="review JSON")
    parser.add_argument("output", type=Path, help="new HTML report path")
    args = parser.parse_args()

    try:
        report = json.loads(args.review.read_text(encoding="utf-8"))
        html = render_report(report)
        with args.output.open("x", encoding="utf-8") as output:
            output.write(html)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
