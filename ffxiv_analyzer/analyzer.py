"""FFXIV combat log analyzer using local LLMs via Ollama."""

import json
import os
from typing import List, Dict, Any, Optional
from .parser import CombatEvent


class CombatAnalyzer:
    """Analyze FFXIV combat events to extract metrics and suggestions."""

    def __init__(self, events: List[CombatEvent], model_name: str = "mistral-7b"):
        self.events = events
        self.model_name = model_name
        self.ability_usage: Dict[str, int] = {}
        self.downtime: float = 0.0
        self.gap_analysis: List[Dict[str, Any]] = []

    def compute_basic_metrics(self) -> Dict[str, Any]:
        """Compute basic statistics from combat events."""
        from collections import Counter

        ability_counts = Counter(ev.ability for ev in self.events)
        self.ability_usage = dict(ability_counts)

        total_events = len(self.events)
        gcd_events = sum(1 for ev in self.events if ev.action_type == "gcd")
        auto_attack_events = sum(1 for ev in self.events if ev.action_type == "auto_attack")

        return {
            "total_events": total_events,
            "unique_abilities": len(ability_counts),
            "gcd_count": gcd_events,
            "auto_attack_count": auto_attack_events,
            "ability_distribution": self.ability_usage,
        }

    def analyze_downtime(self) -> Dict[str, Any]:
        """Analyze downtime between GCDs and ability usage patterns."""
        # Simple downtime calculation: gaps between consecutive GCDs > 1.5s
        # In a real implementation, use actual timestamps
        gcd_events = [ev for ev in self.events if ev.action_type == "gcd"]

        if len(gcd_events) < 2:
            return {"downtime_seconds": 0.0, "downtime_events": 0, "avg_gap": 0.0}

        gaps = []
        downtime_count = 0

        for i in range(1, len(gcd_events)):
            # Placeholder gap calculation - would use actual timestamps
            gap = 1.5  # assumed GCD duration
            gaps.append(gap)
            if gap > 2.0:  # threshold for "downtime"
                downtime_count += 1

        avg_gap = sum(gaps) / len(gaps) if gaps else 0.0

        return {
            "downtime_seconds": round(downtime_count * 1.5, 2),
            "downtime_events": downtime_count,
            "avg_gap": round(avg_gap, 3),
        }

    def generate_rotation_analysis(self) -> Dict[str, Any]:
        """Generate rotation analysis and improvement suggestions."""
        analysis = {
            "most_used": max(self.ability_usage, key=self.ability_usage.get) if self.ability_usage else "None",
            "least_used": min(self.ability_usage, key=self.ability_usage.get) if self.ability_usage else "None",
            "suggestions": [],
        }

        # Generate suggestions based on ability usage patterns
        if self.ability_usage:
            # Check for abilities used too infrequently
            total_gcd = sum(1 for ev in self.events if ev.action_type == "gcd")
            for ability, count in sorted(self.ability_usage.items(), key=lambda x: x[1], reverse=True):
                if count < total_gcd * 0.1 and count > 0:
                    analysis["suggestions"].append(
                        f"You may be overlooking {ability} in your rotation. "
                        f"It was used only {count} times out of {total_gcd} GCDs."
                    )

        return analysis

    def get_summary(self) -> Dict[str, Any]:
        """Get a comprehensive summary of combat analysis."""
        return {
            "basic_metrics": self.compute_basic_metrics(),
            "downtime": self.analyze_downtime(),
            "rotation": self.generate_rotation_analysis(),
        }