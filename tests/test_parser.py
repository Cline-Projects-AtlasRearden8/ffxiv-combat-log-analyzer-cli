"""Parser tests for FFXIV Combat Log Analyzer."""

import pytest
import sys
import os

# Add the project root to path
PROJECT_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, PROJECT_ROOT)

from ffxiv_analyzer.parser import parse_combat_log, CombatEvent


def test_parse_combat_log_returns_events():
    """Test that parse_combat_log returns a list of CombatEvent objects."""
    # Create a minimal test log file
    test_log = """
[2024.01.01 12:34:56.789] <Player> <*> <Fire> <Enemy>
[2024.01.01 12:34:57.123] <Player> <*> <Thunder> <Enemy>
[2024.01.01 12:34:57.500] <Player> <*> <Cure> <Player>
"""
    # Write temporary test file
    test_path = "/tmp/test_combat_log.log"
    with open(test_path, "w") as f:
        f.write(test_log)

    try:
        events = parse_combat_log(test_path)
        assert isinstance(events, list)
        assert len(events) > 0
        assert isinstance(events[0], CombatEvent)
        assert events[0].ability == "Fire"
        assert events[0].action_type == "cast"
    finally:
        if os.path.exists(test_path):
            os.remove(test_path)


def test_parse_combat_log_empty_file():
    """Test parsing an empty log file returns empty list."""
    test_path = "/tmp/test_empty_log.log"
    with open(test_path, "w") as f:
        f.write("")

    try:
        events = parse_combat_log(test_path)
        assert events == []
    finally:
        if os.path.exists(test_path):
            os.remove(test_path)


def test_combat_event_dataclass():
    """Test CombatEvent dataclass fields."""
    event = CombatEvent(
        timestamp=1234567890.0,
        actor="Player",
        ability="Fire",
        target="Enemy",
        action_type="cast",
        success=True,
    )
    assert event.actor == "Player"
    assert event.ability == "Fire"
    assert event.target == "Enemy"
    assert event.action_type == "cast"
    assert event.success is True