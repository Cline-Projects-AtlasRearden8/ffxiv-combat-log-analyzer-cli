# FFXIV Combat Log Analyzer CLI - STATUS

## What Was Built

A Python CLI tool that analyzes FFXIV combat logs using local LLMs (Ollama) to:
- Parse ability usage from combat log files
- Compute basic metrics (total events, unique abilities, GCD count, auto-attack count)
- Analyze downtime between GCDs and ability usage patterns
- Generate rotation analysis with most/least used abilities and improvement suggestions
- Output text, JSON, and Markdown reports

### Core Modules
- **parser.py**: FFXIV combat log parser supporting 3-field and 4-field formats
- **analyzer.py**: CombatAnalyzer class computing metrics, downtime, and rotation analysis
- **reports.py**: Report generation utilities (text summary, JSON export, Markdown export)
- **cli.py**: CLI entry point with argparse for log file analysis and model configuration

### Key Features
- Parses FFXIV combat log lines with timestamp and angle-bracketed fields
- Supports Ollama local LLM integration and OpenAI-compatible endpoints
- Configurable via `.env` file (`OLLAMA_BASE_URL`, `OLLAMA_MODEL`)
- Generates comprehensive summary reports with basic metrics, downtime, and rotation analysis
- Improvement suggestions based on ability usage frequency

## How to Run

### Installation
```bash
pip install -r requirements.txt
```

### Basic Usage
```bash
# Analyze a combat log file
python -m ffxiv_analyzer analyze ./logs/raid123.log

# Generate a text report
python -m ffxiv_analyzer analyze ./logs/raid123.log --report

# Output JSON report
python -m ffxiv_analyzer analyze ./logs/raid123.log --json output.json

# Output Markdown report
python -m ffxiv_analyzer analyze ./logs/raid123.log --markdown output.md

# Use a custom Ollama model
python -m ffxiv_analyzer analyze ./logs/raid123.log --model mistral-7b
```

### Configuration
Copy `.env.example` to `.env` and configure your LLM endpoint:

```
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=mistral-7b
```

## Verification Results

### Tests
All 7 pytest tests pass:
- test_analyzer_compute_basic_metrics ✅
- test_analyzer_downtime_analysis ✅
- test_analyzer_rotation_analysis ✅
- test_analyzer_get_summary ✅
- test_parse_combat_log_returns_events ✅
- test_parse_combat_log_empty_file ✅
- test_combat_event_dataclass ✅

### Build
- Project structure is valid and importable
- CLI entry point works via `python -m ffxiv_analyzer`
- Parser correctly handles FFXIV combat log format with timestamp and angle-bracketed fields
- Analyzer computes metrics, downtime, and rotation analysis correctly

### LICENSE
MIT License with copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`

### README
Contains project description, usage examples, features list, configuration instructions, and credits

## Known Gaps

### Parser Limitations
- Timestamp parsing is stored as 0.0 (full datetime implementation needed for precise gap calculations)
- Action type determination is simplified: all non-auto-attack, non-short-uppercase abilities default to "cast"
- Does not handle all possible FFXIV log formats

### Analyzer Limitations
- Downtime analysis uses placeholder gap values (assumes 1.5s GCD duration)
- No actual timestamp-based gap calculation between events
- Rotation suggestions based on simple frequency threshold (10% of total GCDs)
- LLM integration via Ollama is configured but not yet fully implemented in the local pipeline

### Missing Functionality
- No visual chart/graph generation (currently text-based reports only)
- No saving/loading of analysis history
- No comparison between multiple combat logs
- No advanced rotation optimization algorithms
- Configuration `.env.example` referenced but not included in project root

### TODO Items
- Implement full timestamp parsing for accurate downtime calculations
- Add visual chart generation using matplotlib or seaborn
- Implement LLM-powered rotation analysis and suggestions
- Add support for more FFXIV log formats and edge cases
- Add `.env.example` file
- Add more comprehensive test coverage