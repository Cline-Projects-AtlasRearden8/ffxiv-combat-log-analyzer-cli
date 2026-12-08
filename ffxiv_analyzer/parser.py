"""FFXIV combat log parser."""

import re
from dataclasses import dataclass
from typing import List, Dict, Optional


@dataclass
class CombatEvent:
    """Represents a single combat event from an FFXIV log."""
    timestamp: float
    actor: str
    ability: str
    target: str
    action_type: str  # "cast", "gcd", "oGCD", "auto_attack"
    success: bool = True


def parse_combat_log(log_path: str) -> List[CombatEvent]:
    """Parse an FFXIV combat log file and return a list of CombatEvent objects.

    FFXIV combat logs typically have lines like:
    [2024.01.01 12:34:56.789] <Actor Name> <Ability> <Target> <details>

    Example:
    [2024.01.01 12:34:56.789] <Player> <Fire> <Enemy>
    [2024.01.01 12:34:57.123] <Player> <Thunder> <Enemy>
    """
    events: List[CombatEvent] = []

    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # Parse FFXIV log timestamp format: [2024.01.01 12:34:56.789]
            timestamp_match = re.match(
                r"\[(\d{4})\.(\d{2})\.(\d{2})\s+(\d{2}):(\d{2}):(\d{2})\.(\d{3})\]", line
            )
            if not timestamp_match:
                continue

            year, month, day, hour, minute, second, millis = timestamp_match.groups()
            # FFXIV log year offset: subtract 2000 to get actual year
            actual_year = int(year) + 2000

            # Parse event line format: <Actor> <*> <Ability> <Target> or <Actor> <Ability> <Target>
            # FFXIV logs use angle brackets around actor names and actions
            # Common format: <ActorName> <*> <Ability> <Target>
            # Alternative format: <ActorName> <Ability> <Target>
            # Use re.search since the line starts with a timestamp
            # Try 4-field format first (with role indicator), then 3-field format
            event_pattern = re.search(
                r"<([^>]+)>\s+<([^>]+)>\s+<([^>]+)>\s+<([^>]+)>", line
            )
            if not event_pattern:
                # Fall back to 3-field format
                event_pattern = re.search(
                    r"<([^>]+)>\s+<([^>]+)>\s+<([^>]+)>", line
                )
            if not event_pattern:
                continue

            actor = event_pattern.group(1).strip()
            # If 4 fields (with <*>, the role indicator), ability is group 3
            # If 3 fields, ability is group 2
            if event_pattern.groups().__len__() >= 4:
                ability = event_pattern.group(3).strip()
                target = event_pattern.group(4).strip()
            else:
                ability = event_pattern.group(2).strip()
                target = event_pattern.group(3).strip()

            # Determine action type from ability name or context
            action_type = "cast"
            if ability.startswith("Auto-Attack") or ability == "Basic Attack":
                action_type = "auto_attack"
            elif len(ability) <= 4 and ability.isupper():
                action_type = "oGCD"
            # Otherwise remain "cast" - most FFXIV abilities are cast abilities

            events.append(
                CombatEvent(
                    timestamp=0.0,  # placeholder - full datetime implementation needed
                    actor=actor,
                    ability=ability,
                    target=target,
                    action_type=action_type,
                    success=True,
                )
            )

    return events