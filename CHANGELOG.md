# Changelog

All notable changes to **Gemini Notebook Learning Studio** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-24

### Added
- **`domain-research-learning-studio` Core Orchestrator Skill (`v1.0.0`)**:
  - End-to-end 5-phase workflow turning any unfamiliar topic into primary-source research, a dedicated `[KB]` Google Gemini Notebook (NotebookLM), prompt-optimized generation across all **11 Studio learning modalities** (`Sites`, `Slide Deck`, `Audio Overview`, `Video Overview`, `Mind Map`, `Infographic`, `Comics`, `Reports`, `Data Table`, `Flashcards`, `Quiz`), and a unified local offline-ready interactive HTML study desk.
  - **`scripts/bootstrap_deps.py`**: Zero-dependency Python 3.10+ environment auditor and self-contained companion skill installer (`prompt-optimizer`, `veo-3-prompter`, `cinematic-video-prompt`, `frontend-design`) with automatic multi-agent directory symlinking (`~/.agents/skills/`, `.gemini`, `.claude`, `.codex`, `.cursor`, `.config/opencode`, `.openclaw`).
  - **`scripts/run_studio_pipeline.py`**: Parallel wave dispatcher and local artifact exporter supporting `--dry-run`, `--resume`, and structured `studio_manifest.json` tracking via `nlm` CLI (`v0.21.0+`).
  - **`scripts/build_learning_portal.py`**: Pure Python stdlib HTML/CSS/JS compiler producing a 4-stage progressive-mastery Editorial Study Desk with sticky Audio Overview podcast bar, interactive SVG tree mind map, zoomable infographic/comics lightboxes, 70ch monograph reader with sticky TOC, live-filterable CSV comparison tables, 3D flip flashcards, instant-scoring mastery quizzes, light/night themes, and URL deep-linking (`?section=...&visTab=...&theme=night`).
- **`frontend-design` Companion Skill**:
  - Lightweight editorial UI design guardrail ensuring human-crafted typography, cohesive color tokens, clear spatial hierarchy, and anti-AI-slop visual restraint.
- **Universal Installer & Bilingual Documentation**:
  - Added `./install.sh`, English `README.md`, Simplified Chinese `README.zh-CN.md`, animated Study Desk walkthrough (`docs/assets/demo-portal.gif`), and regression evaluation prompts (`evals/evals.json`).
