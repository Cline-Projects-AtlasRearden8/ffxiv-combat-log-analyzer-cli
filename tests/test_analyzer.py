"""Analyzer tests for FFXIV Combat Log Analyzer."""

import pytest
import sys
import os

# Add the project root to path
PROJECT_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, PROJECT_ROOT)

from ffxiv_analyzer.parser import parse_combat_log, CombatEvent
from ffxiv_analyzer.analyzer import CombatAnalyzer


def test_analyzer_compute_basic_metrics():
    """Test basic metrics computation."""
    test_log = """
[2024.01.01 12:34:56.789] <Player> <*> <Fire> <Enemy>
[2024.01.01 12:34:57.123] <Player> <*> <Thunder> <Enemy>
[2024.01.01 12:34:57.500] <Player> <*> <Cure> <Player>
"""
    test_path = "/tmp/test_analyzer_log.log"
    with open(test_path, "w") as f:
        f.write(test_log)

    try:
        events = parse_combat_log(test_path)
        analyzer = CombatAnalyzer(events)
        metrics = analyzer.compute_basic_metrics()

        assert "total_events" in metrics
        assert "unique_abilities" in metrics
        assert "gcd_count" in metrics
        assert "auto_attack_count" in metrics
        assert "ability_distribution" in metrics
        assert metrics["total_events"] == 3
        assert metrics["unique_abilities"] == 3
    finally:
        if os.path.exists(test_path):
            os.remove(test_path)


def test_analyzer_downtime_analysis():
    """Test downtime analysis."""
    test_log = """
[2024.01.01 12:34:56.789] <Player> <*> <Fire> <Enemy>
[2024.01.01 12:34:57.123] <Player> <*> <Thunder> <Enemy>
[2024.01.01 12:34:57.500] <Player> <*> <Cure> <Player>
"""
    test_path = "/tmp/test_downtime_log.log"
    with open(test_path, "w") as f:
        f.write(test_log)

    try:
        events = parse_combat_log(test_path)
        analyzer = CombatAnalyzer(events)
        downtime = analyzer.analyze_downtime()

        assert "downtime_seconds" in downtime
        assert "downtime_events" in downtime
        assert "avg_gap" in downtime
    finally:
        if os.path.exists(test_path):
            os.remove(test_path)


def test_analyzer_rotation_analysis():
    """Test rotation analysis and suggestions."""
    test_log = """
[2024.01.01 12:34:56.789] <Player> <*> <Fire> <Enemy>
[2024.01.01 12:34:57.123] <Player> <*> <Fire> <Enemy>
[2024.01.01 12:34:57.500] <Player> <*> <Fire> <Enemy>
"""
    test_path = "/tmp/test_rotation_log.log"
    with open(test_path, "w") as f:
        f.write(test_log)

    try:
        events = parse_combat_log(test_path)
        analyzer = CombatAnalyzer(events)
        analysis = analyzer.generate_rotation_analysis()

        assert "most_used" in analysis
        assert "least_used" in analysis
        assert "suggestions" in analysis
    finally:
        if os.path.exists(test_path):
            os.remove(test_path)


def test_analyzer_get_summary():
    """Test comprehensive summary generation."""
    test_log = """
[2024.01.01 12:34:56.789] <Player> <*> <Fire> <Enemy>
[2024.01.01 12:34:57.123] <Player> <*> <Thunder> <Enemy>
"""
    test_path = "/tmp/test_summary_log.log"
    with open(test_path, "w") as f:
        f.write(test_log)

    try:
        events = parse_combat_log(test_path)
        analyzer = CombatAnalyzer(events)
        summary = analyzer.get_summary()

        assert "basic_metrics" in summary
        assert "downtime" in summary
        assert "rotation" in summary
    finally:
        if os.path.exists(test_path):
            os.remove(test_path)