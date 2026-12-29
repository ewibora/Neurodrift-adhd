# Neurodrift-ADHD🧠
This is a project for Cross-subject attention drift benchmark and closed-loop simulator built for reproducible ADHD based BCI evaluation.

## The question I'm trying to answer:
A model can learn to spot drifting attention from brain signals (EEG).
But what happens when it meets a **new subject** it has never seen? Where does it fail?
And if a program could notice the drift and change the pace, would that work better than using one fixed rule for everyone?

## Core Concept
When EEG-based attention decoders are transferred to unseen subjects, where do they break and can a lightweight closed-loop pacing policy reduce error bursts compared to static thresholds?

## What I'm planning to do
1. Test a simple model on public EEG data, leaving one person out each time
   (called Leave-One-Subject-Out, or LOSO)
2. Look at who it fails on, and try to understand why
3. Build a small web demo that replays data and adjusts the pacing

## Folders
- `data/` — Public EEG datasets (gitignored)
- `src/` — Data loader, Leave-One-Subject-Out (LOSO) baseline, and closed-loop replay simulator
- `results/` — Cross-subject metrics, failure plots, and latency logs

## A note on "ADHD"
ADHD is what got this project its direction, but this is **not** a diagnosis or treatment tool. The dataset I'm currently looking at comes from adult
drivers, so my results won't say anything about ADHD itself

## Status
Day 1: Repository setup & environment verification.
