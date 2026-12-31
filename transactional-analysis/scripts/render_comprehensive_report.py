#!/usr/bin/env python3
"""Render a transactional review as a self-contained HTML report."""

import argparse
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

    grouped = {impact: [] for impact in IMPACT_COLORS}
    for index, item in enumerate(findings):
        item_location = f"{location}.findings[{index}]"
        finding = {key: text_field(item, key, item_location) for key in FINDING_FIELDS}
        impact = finding["impact"]
        if impact not in grouped:
            raise ValueError(f"{item_location}.impact must be high, moderate, or low")
        grouped[impact].append(finding)

    return grouped, [item.strip() for item in unresolved]


def render_chart(category, title, grouped, unresolved_count):
    total = sum(len(findings) for findings in grouped.values())
    position = 0
    segments = []
    legend = []
    for impact, color in IMPACT_COLORS.items():
        count = len(grouped[impact])
        if count:
            start = position / total * 100
            position += count
            end = position / total * 100
            segments.append(f"{color} {start:.6f}% {end:.6f}%")
        legend.append(
            f'<li><a href="#{category}-{impact}">'
            f'<span aria-hidden="true" class="swatch" style="background:{color}"></span>'
            f'{impact.capitalize()} impact <strong>{count}</strong></a></li>'
        )

    fill = f"conic-gradient({', '.join(segments)})" if total else "#d5e0df"
    return (
        f'<section class="chart"><h2>{title}</h2>'
        f'<div class="donut" aria-hidden="true" style="background:{fill}"><span>{total}</span></div>'
        f'<p class="summary-note">Confirmed findings <strong>{total}</strong></p>'
        f'<ul class="legend">{"".join(legend)}</ul>'
        f'<p class="summary-note">Open verification items <strong>{unresolved_count}</strong></p></section>'
    )


def render_finding(finding):
    item = {key: escape(value) for key, value in finding.items()}
    return (
        f'<article class="finding"><h4>{item["title"]}</h4>'
        f'<p><strong>Source</strong> {item["source"]}</p>'
        f'<p><strong>Practical effect</strong> {item["effect"]}</p>'
        f'<p><strong>Suggested improvement</strong> {item["improvement"]}</p></article>'
    )


def render_findings(category, title, grouped, unresolved):
    groups = []
    for impact, findings in grouped.items():
        content = "".join(map(render_finding, findings))
        if not content:
            content = f"<p>No confirmed {impact}-impact findings.</p>"
        groups.append(
            f'<section class="impact-group" id="{category}-{impact}" tabindex="-1">'
            f'<h3>{impact.capitalize()} impact <span>({len(findings)})</span></h3>'
            f'{content}</section>'
        )
    content = "".join(groups)
    if unresolved:
        questions = "".join(f"<li>{escape(item)}</li>" for item in unresolved)
        content += f'<div class="unresolved"><h3>Open verification items</h3><ul>{questions}</ul></div>'
    return f'<section class="findings"><h2>{title}</h2>{content}</section>'


def render_report(report, category=None):
    if not isinstance(report, dict):
        raise ValueError("report must be a JSON object")
    metadata = {
        field: escape(text_field(report, field, "report"))
        for field in ("agreement", "scope", "basis", "perspective")
    }
    categories = {category: CATEGORIES[category]} if category else CATEGORIES
    reviews = report.get("reviews")
    if not isinstance(reviews, dict) or reviews.keys() != categories.keys():
        raise ValueError(f"reviews must contain exactly: {', '.join(categories)}")

    charts = []
    sections = []
    for key, title in categories.items():
        grouped, unresolved = read_review(reviews, key)
        charts.append(render_chart(key, title, grouped, len(unresolved)))
        sections.append(render_findings(key, title, grouped, unresolved))
    report_title = f"{CATEGORIES[category]} review" if category else "Comprehensive transactional analysis"
    return Template(TEMPLATE.read_text(encoding="utf-8")).substitute(
        **metadata, report_title=report_title, charts="\n".join(charts), sections="\n".join(sections)
    )


def main(category=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path, help="review JSON")
    parser.add_argument("output", type=Path, help="new HTML report path")
    args = parser.parse_args()

    try:
        report = json.loads(args.review.read_text(encoding="utf-8"))
        html = render_report(report, category=category)
        with args.output.open("x", encoding="utf-8") as output:
            output.write(html)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
