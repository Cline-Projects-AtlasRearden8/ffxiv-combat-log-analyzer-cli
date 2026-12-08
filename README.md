# FFXIV Combat Log Analyzer CLI

Analyze FFXIV combat logs locally using local LLMs (Ollama) to parse ability usage, downtime, and performance metrics. Generates visual reports, rotation analysis, and improvement suggestions.

## Usage

```bash
# Install dependencies
pip install -r requirements.txt

# Run the analyzer on a combat log
python -m ffxiv_analyzer analyze ./logs/raid123.log

# Generate a rotation report with suggestions
python -m ffxiv_analyzer report ./logs/raid123.log --type rotation

# Use a custom Ollama model
python -m ffxiv_analyzer analyze ./logs/raid123.log --model mistral7b

# See all options
python -m ffxiv_analyzer --help
```

## Features

- **Ability usage parsing**: Extracts and counts ability usage from FFXIV combat logs
- **Downtime analysis**: Identifies GCD gaps and downtime between abilities
- **Rotation analysis**: Evaluates ability sequencing and suggests optimizations
- **Local LLM processing**: Powered by Ollama or any OpenAI-compatible endpoint
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Privacy-first**: No data leaves your machine

## Configuration

Copy `.env.example` to `.env` and configure your LLM endpoint:

```
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=mistral-7b
```

## Credits

Copyright (c) 2026 Asdale Dynamics, LLC. This project is maintained by Asdale Dynamics, LLC.