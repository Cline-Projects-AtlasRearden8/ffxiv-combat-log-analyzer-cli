Problem: FFXIV raiders and healers cannot easily analyze their combat log data locally without sendingparse logs to third-party web services. A healer on a tight schedule cannot quickly identify downtime between GCDs or spot missed cooldowns without manual spreadsheet work or paid software. For example, a White Mage player wants to review last night's raid parse to reduce mana downtime by 15% but finds existing tools either require Windows (ACT) or upload sensitive fight data to external APIs.

Who: FFXIV endgame players (raiders, savages, extreme trials) who maintain logs via the in-game log feature or ACT integration, primarily those on macOS/Linux who cannot use the Windows-exclusive Advanced Combat Tracker. Target demographic: players aged 18-40 who are serious about optimization but prefer open-source, local-first tools.

Today: They cope by manually importing .log files into spreadsheets, using ACT on Windows via virtual machines, or uploading logs to web parsers like arrr.ee or third-party sites. These workarounds are painful: VMs consume resources, web uploads expose fight mechanics and group composition to strangers, and spreadsheet analysis takes 2+ hours per raid for a single metric.

Alternatives: 
1. FFXIV-Act (Advanced Combat Tracker) - Windows-only paid software ($20+), requires Windows VM or dual-boot, no native macOS/Linux support, closed source. 
2. arrr.ee web parser - online service that requires uploading log files, raises privacy concerns for group content, limited custom analysis, dependency on internet connectivity.

Why this wins: A cross-platform Python CLI that processes FFXIV combat logs entirely locally using Ollama-hosted LLMs. No data leaves the user's machine. Provides ability-usage heatmaps, downtime analysis, rotation gap detection, and personalized improvement suggestions via natural language prompts. Configurable OpenAI-compatible endpoints let users switch between Ollama, OpenRouter, or actual OpenAI. MIT License means no corporate lock-in. Works on the user's existing hardware without VM costs or subscription fees.

VERDICT: BUILD