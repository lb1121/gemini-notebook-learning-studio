<div align="center">

# Gemini Notebook Learning Studio

**Master Any Unfamiliar Domain with Google Gemini Notebook (NotebookLM)**  
*One topic prompt → Primary-source research → All 11 Studio teaching modalities → One unified local interactive study desk*

[![Version](https://img.shields.io/badge/version-v1.0.0-0f766e?style=flat-square)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-1d4ed8?style=flat-square)](LICENSE)
[![Engine](https://img.shields.io/badge/powered_by-Gemini_Notebook_%2F_NotebookLM-b45309?style=flat-square)](https://notebooklm.google.com/)
[![Runtime](https://img.shields.io/badge/python-3.10%2B_stdlib_only-374151?style=flat-square)](skills/domain-research-learning-studio/scripts/build_learning_portal.py)
[![Agent Skills](https://img.shields.io/badge/format-Agent_Skills_Spec-4f46e5?style=flat-square)](https://github.com/anthropics/skills)

**[English](README.md) · [简体中文](README.zh-CN.md)**

<br/>

<img src="docs/assets/demo-portal.gif" alt="Gemini Notebook Learning Studio Interactive Demo" width="100%"/>

</div>

---

## ⚡ Quick Start

### Option 1 — One-Click Install via AI Agent Prompt *(Recommended)*

Copy and paste this single prompt into **Google Gemini Desktop, Claude Code, Codex CLI, Antigravity, Cursor, OpenCode, or OpenClaw**:

```text
Install the open-source skill repository https://github.com/lb1121/gemini-notebook-learning-studio for me:
1. Clone https://github.com/lb1121/gemini-notebook-learning-studio into a temporary directory and run `./install.sh` (or run `npx skills add lb1121/gemini-notebook-learning-studio`).
2. Run `python3 ~/.agents/skills/domain-research-learning-studio/scripts/bootstrap_deps.py --install` to verify `nlm` CLI and auto-install companion prompt skills across my local agent skill directories.
3. Check `nlm login --check` and tell me if I need to run `nlm login` once in my terminal.
```

### Option 2 — Terminal One-Liner

```bash
# Via the Agent Skills CLI
npx skills add lb1121/gemini-notebook-learning-studio

# Or via Git + universal installer (auto-links Gemini, Claude Code, Codex, Cursor, OpenCode & OpenClaw)
git clone https://github.com/lb1121/gemini-notebook-learning-studio.git
cd gemini-notebook-learning-studio && ./install.sh
```

### Option 3 — GUI `.zip` Import (Gemini Desktop / Web Skills Manager)

Download **`domain-research-learning-studio-v1.0.0.zip`** and **`frontend-design-v1.0.0.zip`** from [**Releases**](https://github.com/lb1121/gemini-notebook-learning-studio/releases/tag/v1.0.0) and import them directly in your agent's Skills Manager UI.

---

## ✨ Why Gemini Notebook Learning Studio?

Most "deep research" workflows dump a 10,000-word wall of Markdown that you bookmark and never finish reading. Meanwhile, Google **Gemini Notebook (NotebookLM)** offers extraordinary multi-modal synthesis tools—podcasts, explainer videos, mind maps, flashcards, slides, comics—but orchestrating prompts across 11 separate Studio tools and jumping between scattered browser tabs breaks deep study flow.

**`domain-research-learning-studio`** turns your AI coding/research agent into an end-to-end **Personal Curriculum Architect**:

1. **Triangulated Primary Research → Dedicated `[KB]` Notebook**: Harvests authoritative standards, papers, official docs, and engineering post-mortems, synthesizes an architecture monograph, and ingests every verified source into a clean, isolated Gemini Notebook.
2. **Prompt-Optimized Subagent Swarm for All 11 Studio Modalities**: Crafts pedagogical, anti-slop prompts (via bundled `prompt-optimizer`, `veo-3-prompter`, and `cinematic-video-prompt`) and dispatches parallel subagents to generate every NotebookLM Studio learning format.
3. **Zero-Server Unified Study Desk (`index.html`)**: Exports all generated assets locally and fuses them into an editorial-grade, offline-capable HTML study desk styled with `frontend-design`—complete with a persistent sticky Audio Overview bar, interactive SVG mind map, zoomable lightboxes, 70ch monograph reader, live-filterable comparison tables, 3D flip flashcards, and instant-scoring mastery quizzes.

| Stage | Cognitive Goal | Studio Modalities Fused Locally |
| :--- | :--- | :--- |
| **01 · Mental Model** | Grasp the 30,000-ft system map in 15 minutes | **Audio Overview** (sticky player) · **Video Overview** · **Slide Deck** · **Sites** |
| **02 · Visual Deconstruction** | Trace boundaries, data flows & trade-offs visually | **Infographic** · **Comics** · **Interactive JSON Mind Map** |
| **03 · Deep Reading & Data** | Study engineering trade-offs & production specs | **Monograph Reports** (`70ch` + sticky TOC) · **Filterable Data Table** (CSV) |
| **04 · Active Recall** | Prove mastery before closing the desk | **3D Flip Flashcards** · **Instant-Explanation Quiz** + Mastery Progress Bar |

---

## 🔐 Login & Configuration Guide

No API keys or hardcoded secrets are stored anywhere in this repository. Before running your first learning studio pipeline, complete these local authentication steps once:

### 1. Install `notebooklm-mcp-cli` (`nlm`)

If you use Google Gemini Desktop with the built-in `@Gemini Notebook` extension alongside local CLI export, install `nlm` (`v0.21.0+`) via `uv` or `pipx`:

```bash
uv tool install notebooklm-mcp-cli
# or: pipx install notebooklm-mcp-cli
```

### 2. Authenticate Your Google Account (`nlm login`)

Run interactive browser login once so `nlm` can create notebooks, trigger Studio artifacts, and download exports to your local study portal:

```bash
nlm login
nlm login --check
```

> **Privacy Note**: Authentication cookies/tokens are stored strictly in your local OS user profile (`~/.notebooklm-mcp-cli/` or OS keychain) by `nlm` and are never read, logged, or uploaded by this skill.

### 3. Optional Network Proxy Configuration

If your workstation accesses Google services through a local HTTP/HTTPS proxy, export standard proxy environment variables in your shell before invoking `nlm`:

```bash
export HTTPS_PROXY="http://127.0.0.1:<your_proxy_port>"
export HTTP_PROXY="http://127.0.0.1:<your_proxy_port>"
```

### 4. Multi-Agent Skill Discovery Paths

Running `./install.sh` (or `bootstrap_deps.py --install`) installs the canonical skill files under `~/.agents/skills/` and automatically symlinks them into any detected local agent directories:

- **Canonical SSOT**: `~/.agents/skills/`
- **Auto-linked Harnesses**: `~/.gemini/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.cursor/skills/`, `~/.config/opencode/skills/`, `~/.openclaw/skills/`

---

## 🚀 Start Learning Any Domain in One Prompt

Once installed, trigger the full workflow naturally in chat:

```text
Use domain-research-learning-studio to help me master Linux eBPF kernel programmability and zero-instrumentation observability from scratch. Curate primary sources into a new Gemini Notebook, generate all 11 Studio learning artifacts via subagents, and assemble a local interactive study portal under ./ebpf-learning-studio.
```

Other example topics:
- *"Use `domain-research-learning-studio` to build a complete learning studio on ** Rust Async Runtime Internals (Tokio, Mio, Pin/Waker, io_uring)** tailored for a backend Go engineer."*
- *"Use `domain-research-learning-studio` to research **Modern Quantitative Market Microstructure & Limit Order Book Modeling**, create a dedicated Gemini Notebook, generate the full 11-item Studio suite, and fuse everything into a local HTML study desk."*

You can also run the local zero-dependency CLI utilities directly:

```bash
# Audit CLI dependencies, companion skills, and login readiness
python3 skills/domain-research-learning-studio/scripts/bootstrap_deps.py --check

# Assemble or rebuild a local interactive HTML study desk from any exported artifact directory
python3 skills/domain-research-learning-studio/scripts/build_learning_portal.py \
  --workspace ./my-topic-studio \
  --title "Cloud-Native eBPF Kernel Observability" \
  --subtitle "From Verifier Mechanics to Zero-Instrumentation Production Tracing" \
  --notebook-url "https://notebooklm.google.com/notebook/<your-notebook-id>"
```

---

## 🗂️ Repository Structure

```text
gemini-notebook-learning-studio/
├── README.md                                        # English documentation
├── README.zh-CN.md                                  # Simplified Chinese documentation
├── install.sh                                       # One-step multi-agent skill installer
├── VERSION                                          # Semantic version (1.0.0)
├── CHANGELOG.md                                     # Release history
├── LICENSE                                          # Apache-2.0 License
├── docs/assets/
│   ├── demo-portal.gif                              # 5-stage interactive Study Desk walkthrough
│   └── hero-study-desk.png                          # High-DPI Study Desk preview
└── skills/
    ├── domain-research-learning-studio/             # Primary orchestrator & portal builder skill
    │   ├── SKILL.md
    │   ├── assets/companion_skills_bundle.json      # Self-bootstrapping companion prompt skills
    │   ├── evals/evals.json                         # Trigger & pipeline regression evals
    │   ├── references/
    │   │   ├── dependency-and-harness-guide.md      # Auth, MCP/CLI dual-path & recovery guide
    │   │   └── subagent-studio-prompts.md           # Pedagogical prompt templates for all 11 tools
    │   └── scripts/
    │       ├── bootstrap_deps.py                    # Dependency auditor & companion skill installer
    │       ├── run_studio_pipeline.py               # Parallel Studio artifact dispatcher & exporter
    │       └── build_learning_portal.py             # Zero-dependency HTML/CSS/JS Study Desk compiler
    └── frontend-design/                             # Companion editorial UI & anti-AI-slop design skill
        └── SKILL.md
```

---

## 🙏 Credits & Upstream Attributions

This project builds upon and integrates work from the open-source AI Agent Skills and NotebookLM ecosystem. Full credit to the original authors and repositories:

| Component | Upstream Repository | Role in Pipeline |
| :--- | :--- | :--- |
| **`notebooklm-mcp-cli` (`nlm`)** | [jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) | CLI & MCP engine for Gemini Notebook / NotebookLM creation, Studio generation, and local export |
| **`frontend-design` & Agent Skills Spec** | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Lightweight editorial aesthetic direction, typography hierarchy, and `SKILL.md` packaging standard |
| **`prompt-optimizer`** | [getsentry/skills](https://github.com/getsentry/skills/tree/main/skills/prompt-optimizer) | Iterative prompt refinement for structured NotebookLM Reports, Sites, Slides, Flashcards & Quizzes |
| **`veo-3-prompter`** | [pexoai/pexo-skills](https://github.com/pexoai/pexo-skills) | Visual pacing and multimodal storyboard prompting for Video Overview synthesis |
| **`cinematic-video-prompt`** | [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | Camera framing, lighting, and visual composition vocabulary for Infographic, Comics & Video prompts |

---

## 📦 Versioning & License

- **Current Release**: [`v1.0.0`](CHANGELOG.md) (follows [Semantic Versioning 2.0.0](https://semver.org/))
- **License**: Released under the [Apache License 2.0](LICENSE).
