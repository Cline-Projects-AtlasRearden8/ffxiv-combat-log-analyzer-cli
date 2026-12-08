"""FFXIV combat log visual reports."""

import json
from typing import Dict, Any, Optional
from .analyzer import CombatAnalyzer


def format_table(data: Dict[str, Any], headers: list) -> str:
    """Format a dictionary as a simple table string."""
    lines = [ " | ".join(headers) ]
    lines.append("-" * 50)
    for key, value in data.items():
        lines.append(f"{key}: {value}")
    return "\n".join(lines)


def generate_summary_report(analyzer: CombatAnalyzer) -> str:
    """Generate a text summary report from combat analysis."""
    summary = analyzer.get_summary()
    parts = []

    parts.append("=" * 60)
    parts.append("FFXIV COMBAT LOG ANALYSIS REPORT")
    parts.append("=" * 60)

    parts.append("\n--- BASIC METRICS ---")
    basic = summary["basic_metrics"]
    parts.append(format_table(basic, ["Metric", "Value"]))

    parts.append("\n--- DOWNTIME ANALYSIS ---")
    downtime = summary["downtime"]
    parts.append(format_table(downtime, ["Metric", "Value"]))

    parts.append("\n--- ROTATION ANALYSIS ---")
    rotation = summary["rotation"]
    parts.append(format_table(
        {"Most Used Ability": rotation["most_used"],
         "Least Used Ability": rotation["least_used"]},
        ["Metric", "Value"]
    ))

    if rotation["suggestions"]:
        parts.append("\n--- SUGGESTIONS ---")
        for suggestion in rotation["suggestions"]:
            parts.append(f"• {suggestion}")

    parts.append("=" * 60)
    return "\n".join(parts)


def generate_json_report(analyzer: CombatAnalyzer, output_path: str) -> None:
    """Generate a JSON report file with full analysis data."""
    summary = analyzer.get_summary()
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)


def export_markdown_report(analyzer: CombatAnalyzer, output_path: str) -> None:
    """Export analysis as Markdown file."""
    report = generate_summary_report(analyzer)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)