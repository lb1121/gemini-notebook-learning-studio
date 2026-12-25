# Changelog

## [1.2.0] - 2026-12-25
### Added
- **Chinese-Default Homepage (`README.md`) & Paired English Edition (`README.en.md`)**: Switched `README.md` to Simplified Chinese default with an instant top switcher and 3-line English semantic anchor for bilingual search engines, paired with `docs/assets/demo-portal-zh.gif` and `docs/assets/demo-portal-en.gif` showcasing the universal **Science-Based Fat-Loss Nutrition & Printable 1-Page 6-Dish Visual Recipe** case study alongside **Cloud-Native eBPF**.
- **Full SEO & Generative Engine Optimization (GEO) Suite**: Added `llms.txt`, `llms-full.txt`, `CITATION.cff` (CFF v1.2.0), `docs/assets/social-preview-1280x640.png`, and bilingual GitHub Pages (`docs/index.html` & `docs/en/index.html`) with `SoftwareSourceCode` JSON-LD, `hreflang`, and AI search crawler `robots.txt`.


All notable changes to **Gemini Notebook Learning Studio** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-24

### Added
- **`domain-research-learning-studio` Core Workflow (`v1.0.0`)**:
  - End-to-end learning studio workflow built for students, professionals, researchers, creators, and lifelong learners (no coding background required): gathers trusted primary sources into a dedicated Google Gemini Notebook (NotebookLM), tailors prompts via **`ecc:prompt-optimizer`** (`affaan-m/everything-claude-code`) across all **11 Studio learning formats** (`Sites`, `Slide Deck`, `Audio Overview`, `Video Overview`, `Mind Map`, `Infographic`, `Comics`, `Reports`, `Data Table`, `Flashcards`, `Quiz`), and compiles everything into one calm, offline-ready local study desk (`index.html`).
  - **`scripts/bootstrap_deps.py`**: Checks Python 3.10+, `nlm` (`notebooklm-mcp-cli`), sign-in status, and companion skills (with automatic linking across `~/.agents/skills/`, `.gemini`, `.claude`, `.codex`, `.cursor`, `.config/opencode`, and `.openclaw`).
  - **`scripts/run_studio_pipeline.py`**: Triggers and downloads all 11 Studio learning formats locally via `nlm`.
  - **`scripts/build_learning_portal.py`**: Zero-extra-dependency builder producing a 4-stage study desk with a persistent podcast bar, interactive mind map, zoomable infographic, side-outlined reading reports, searchable comparison table, flip flashcards, practice quiz, and light/night reading modes.
- **`frontend-design` Companion Skill**:
  - Clean editorial typography and color rules for comfortable long-form reading.
- **Universal Installer & Bilingual Guides**:
  - Added `./install.sh`, accessible English `README.md`, Simplified Chinese `README.zh-CN.md`, animated Study Desk preview (`docs/assets/demo-portal.gif`), and regression prompts (`evals/evals.json`).
