# Neurodrift-ADHD🧠
This is a project for Cross-subject attention drift benchmark and closed-loop simulator built for reproducible ADHD based BCI evaluation.

## Core Concept
When EEG-based attention decoders are transferred to unseen subjects, where do they break and can a lightweight closed-loop pacing policy reduce error bursts compared to static thresholds?

## Planned Structure
- `data/` — Public EEG datasets (gitignored)
- `src/` — Data loader, Leave-One-Subject-Out (LOSO) baseline, and closed-loop replay simulator
- `results/` — Cross-subject metrics, failure plots, and latency logs

## Status
Day 1: Repository setup & environment verification.
