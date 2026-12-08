"""FFXIV Combat Log Analyzer CLI entry point."""

import argparse
import sys
from .parser import parse_combat_log
from .analyzer import CombatAnalyzer
from .reports import generate_summary_report, export_markdown_report


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Analyze FFXIV combat logs using local LLMs (Ollama)"
    )
    parser.add_argument(
        "log_file",
        help="Path to FFXIV combat log file (.log)",
    )
    parser.add_argument(
        "--model", "-m",
        default="mistral-7b",
        help="Ollama model name (default: mistral-7b)",
    )
    parser.add_argument(
        "--report", "-r",
        action="store_true",
        help="Generate text report",
    )
    parser.add_argument(
        "--json", "-j",
        metavar="FILE",
        help="Output JSON report to file",
    )
    parser.add_argument(
        "--markdown", "-d",
        metavar="FILE",
        help="Output Markdown report to file",
    )
    parser.add_argument(
        "--brief",
        action="store_true",
        help="Show brief summary only",
    )

    args = parser.parse_args()

    # Parse the combat log
    try:
        events = parse_combat_log(args.log_file)
    except FileNotFoundError:
        print(f"Error: File not found: {args.log_file}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error parsing log file: {e}", file=sys.stderr)
        sys.exit(1)

    # Create analyzer with the specified model
    analyzer = CombatAnalyzer(events, model_name=args.model)

    # Compute metrics
    summary = analyzer.get_summary()

    # Output results
    if args.brief:
        print_brief_summary(summary)
    else:
        print_full_summary(summary)

    # Generate reports if requested
    if args.report:
        report = generate_summary_report(analyzer)
        print("\n" + report)

    if args.json:
        generate_json_report(analyzer, args.json)
        print(f"\nJSON report written to: {args.json}")

    if args.markdown:
        export_markdown_report(analyzer, args.markdown)
        print(f"Markdown report written to: {args.markdown}")


def print_full_summary(summary: Dict[str, Any]) -> None:
    """Print a full text summary of combat analysis."""
    print("\n=== FFXIV COMBAT LOG ANALYSIS ===\n")

    print("\n--- Basic Metrics ---")
    basic = summary["basic_metrics"]
    print(f"Total events: {basic['total_events']}")
    print(f"Unique abilities used: {basic['unique_abilities']}")
    print(f"GCD abilities: {basic['gcd_count']}")
    print(f"Auto-attacks: {basic['auto_attack_count']}")
    print(f"\nAbility distribution:")
    for ability, count in sorted(basic["ability_distribution"].items(),
                                   key=lambda x: x[1], reverse=True)[:10]:
        print(f"  - {ability}: {count}")

    print("\n--- Downtime Analysis ---")
    downtime = summary["downtime"]
    print(f"Downtime events: {downtime['downtime_events']}")
    print(f"Avg gap (seconds): {downtime['avg_gap_seconds']}")
    print(f"Estimated downtime (seconds): {downtime['downtime_seconds']}")

    print("\n--- Rotation Analysis ---")
    rotation = summary["rotation"]
    print(f"Most used ability: {rotation['most_used']}")
    print(f"Least used ability: {rotation['least_used']}")
    if rotation["suggestions"]:
        print("\nSuggestions:")
        for s in rotation["suggestions"]:
            print(f"  • {s}")


def print_brief_summary(summary: Dict[str, Any]) -> None:
    """Print a brief text summary of combat analysis."""
    basic = summary["basic_metrics"]
    downtime = summary["downtime"]
    rotation = summary["rotation"]

    print(f"Events: {basic['total_events']} | Abilities: {basic['unique_abilities']} | "
          f"Downtime events: {downtime['downtime_events']} | "
          f"Most used: {rotation['most_used']}")


if __name__ == "__main__":
    main()