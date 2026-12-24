<div align="center">

# Gemini Notebook Learning Studio

**Turn Any Unfamiliar Topic into Your Own Personal Course**  
*One simple request → Trusted research → Podcasts, videos, slides, comics, mind maps & quizzes → One calm, offline study desk*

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

### Option 1 — Ask Your AI Assistant to Install It *(Easiest, No Coding Needed)*

Copy and paste this message into **Google Gemini Desktop, Claude, Antigravity, Codex, Cursor, or OpenClaw**:

```text
Please install the open-source learning skill https://github.com/lb1121/gemini-notebook-learning-studio for me:
1. Download or clone https://github.com/lb1121/gemini-notebook-learning-studio and run `./install.sh` (or `npx skills add lb1121/gemini-notebook-learning-studio`).
2. Prefer `ecc:prompt-optimizer` (from affaan-m/ECC / everything-claude-code) for prompt refinement when installed locally, or keep the bundled fallback ready across my local skill folders.
3. Check if my Google Gemini Notebook login (`nlm login --check`) is active, and guide me clearly if I need to sign in once.
```

### Option 2 — Upload the `.zip` File in Settings *(Zero Terminal)*

Download **`domain-research-learning-studio-v1.0.0.zip`** and **`frontend-design-v1.0.0.zip`** from [**Releases**](https://github.com/lb1121/gemini-notebook-learning-studio/releases/tag/v1.0.0), then upload them directly in your AI app's **Skills Manager**.

### Option 3 — One-Line Command *(For Power Users)*

```bash
# Quick install via skills CLI
npx skills add lb1121/gemini-notebook-learning-studio

# Or clone and run the universal installer
git clone https://github.com/lb1121/gemini-notebook-learning-studio.git
cd gemini-notebook-learning-studio && ./install.sh
```

---

## 🎓 Who Is This For?

You don't need to be a programmer to learn deeply. **Gemini Notebook Learning Studio** is built for **anyone who wants to understand a complex topic quickly and enjoyably**:

- **Students & Exam Prep**: Turn a dense syllabus or research field into structured lectures, flashcards, and practice quizzes.
- **Professionals Switching Fields**: Get up to speed on a new industry, market, regulation, or business framework before a big meeting or interview.
- **Researchers, Writers & Creators**: Gather reliable primary sources into one private notebook and explore ideas through mind maps, visual infographics, and podcasts.
- **Curious Lifelong Learners**: Master psychology, history, nutrition, investing, design, science, or any personal obsession—without drowning in 40 open browser tabs.

---

## ✨ How It Turns One Topic into a Complete Course

Most AI tools give you a giant wall of text you save and never finish reading. **Google Gemini Notebook (NotebookLM)** already creates incredible podcasts, videos, slides, comics, and quizzes—this skill organizes the whole process automatically so you can **focus purely on learning**:

1. **Gather Trusted Sources**: Finds authoritative guides, research papers, official documents, and real-world case studies, saving them into a clean, dedicated Gemini Notebook so your notes never get mixed up.
2. **Create All 11 Learning Formats in Your Style**: Uses tailored teaching prompts (preferring **`ecc:prompt-optimizer`** locally) to match your background and explain tricky ideas with familiar analogies.
3. **Bring Everything Together in One Calm Study Desk**: Saves every learning asset locally and builds a clean, distraction-free webpage (`index.html`) that works right on your computer—complete with light and night reading modes.

| Learning Stage | What You Gain | Formats Included in Your Study Desk |
| :--- | :--- | :--- |
| **1 · Big Picture First** | Build intuition in 15 minutes | **Audio Podcast** (keeps playing as you browse) · **Explainer Video** · **Slide Deck** · **Interactive Guide** |
| **2 · See How It Connects** | Understand concepts visually at a glance | **Infographic** · **Story Comics** · **Interactive Mind Map** |
| **3 · Read & Compare Deeply** | Explore details, trade-offs & key facts | **Structured Reading Reports** (with side outline) · **Searchable Comparison Table** |
| **4 · Test What You Learned** | Lock ideas into long-term memory | **Flip Flashcards** · **Practice Quiz** with clear explanations |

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

## 💬 Example Prompts to Start Learning Anything

Just talk naturally once it's installed:

- *"Use `domain-research-learning-studio` to help me learn **behavioral economics and everyday decision-making** from scratch. Build a dedicated Gemini Notebook, create all 11 learning formats, and put everything into a local study desk."*
- *"Use `domain-research-learning-studio` to teach me **sleep science, circadian rhythms, and practical energy management** with clear everyday examples, podcasts, flashcards, and a quiz."*
- *"Use `domain-research-learning-studio` to create a complete visual study guide on **Renaissance art and architectural history**—no prior background needed."*
- *"Use `domain-research-learning-studio` to help me understand **personal investing fundamentals and global macro indicators** and organize all sources into one notebook."*

You can also run the local zero-dependency CLI utilities directly:

```bash
# Audit CLI dependencies, companion skills, and login readiness
python3 skills/domain-research-learning-studio/scripts/bootstrap_deps.py --check

# Assemble or rebuild a local interactive HTML study desk from any exported artifact directory
python3 skills/domain-research-learning-studio/scripts/build_learning_portal.py \
  --workspace ./my-topic-studio \
  --title "Behavioral Economics & Decision-Making" \
  --subtitle "From Core Biases to Better Everyday Choices" \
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
| **`ecc:prompt-optimizer`** | [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/main/skills/prompt-optimizer/SKILL.md) | Prompt optimization skill used locally (`ecc:prompt-optimizer`) to craft clear, audience-tailored teaching prompts for all 11 Studio formats |
| **`veo-3-prompter`** | [pexoai/pexo-skills](https://github.com/pexoai/pexo-skills) | Visual pacing and multimodal storyboard prompting for Video Overview synthesis |
| **`cinematic-video-prompt`** | [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | Camera framing, lighting, and visual composition vocabulary for Infographic, Comics & Video prompts |

---

## 📦 Versioning & License

- **Current Release**: [`v1.0.0`](CHANGELOG.md) (follows [Semantic Versioning 2.0.0](https://semver.org/))
- **License**: Released under the [Apache License 2.0](LICENSE).
