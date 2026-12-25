<div align="center">

# Gemini Notebook Learning Studio

**Turn Any Unfamiliar Topic into Your Own 11-Modality Personal Course**  
*One plain-English request → Trusted primary sources → Audio podcast, explainer video, story comics, infographic, mind map, printable 1-page cheat sheet & quizzes → One calm, 100% offline HTML study desk*

[![Version](https://img.shields.io/badge/version-v1.2.0-0f766e?style=flat-square)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-1d4ed8?style=flat-square)](LICENSE)
[![Engine](https://img.shields.io/badge/powered_by-Gemini_Notebook_%2F_NotebookLM-b45309?style=flat-square)](https://notebooklm.google.com/)
[![Runtime](https://img.shields.io/badge/python-3.10%2B_stdlib_only-374151?style=flat-square)](skills/domain-research-learning-studio/scripts/build_learning_portal.py)
[![Agent Skills](https://img.shields.io/badge/format-Agent_Skills_Spec-4f46e5?style=flat-square)](https://github.com/anthropics/skills)

**[🇨🇳 简体中文](README.md) · 🇺🇸 English · [🤖 llms.txt](llms.txt) · [📑 CITATION.cff](CITATION.cff)**

<br/>

<img src="docs/assets/demo-portal-en.gif" alt="Gemini Notebook Learning Studio English Walkthrough: Science-Based Fat-Loss Nutrition, Printable 1-Page Recipe Sheet & Cloud-Native eBPF Desk" width="100%"/>

</div>

> **Overview**: **Gemini Notebook Learning Studio** is an Apache-2.0 open-source Agent Skill that automates **Google Gemini Notebook (NotebookLM)** to research any unfamiliar subject from verified primary sources, generate all **11 Studio learning formats** plus printable one-page visual action sheets, and fuse every downloaded file into a **zero-dependency, 100% offline interactive HTML study desk** (`index.html`). Compatible with Google Gemini Desktop/CLI, Claude Code, Antigravity, Codex, Cursor, and OpenClaw.

---

## ⚡ Quick Start *(No Coding Required)*

### Option 1 — Copy & Paste One Message to Your AI Assistant *(Recommended)*

Send this prompt directly to **Google Gemini Desktop/CLI, Claude Code, Antigravity, Codex, Cursor, or OpenClaw**:

```text
Please install the open-source learning skill https://github.com/lb1121/gemini-notebook-learning-studio for me:
1. Clone or download https://github.com/lb1121/gemini-notebook-learning-studio and run `./install.sh` (or `npx skills add lb1121/gemini-notebook-learning-studio`).
2. Prefer `ecc:prompt-optimizer` (from affaan-m/ECC / everything-claude-code) for pedagogical prompt refinement, or use the verbatim offline skill bundled in this repo.
3. Check my Google Gemini Notebook login status (`nlm login --check`), and guide me step by step if I need to sign in once.
```

### Option 2 — Upload the Offline `.zip` Bundle in Settings *(Zero Terminal)*

Download **`gemini-notebook-learning-studio-offline-bundle-v1.2.0.zip`** from this repository's **Releases (`v1.2.0`)** page—which bundles `domain-research-learning-studio`, `frontend-design`, and `affaan-m/ECC` `prompt-optimizer`—and import it directly in your AI app's **Skills Manager**.

### Option 3 — One-Line CLI Install *(For Power Users)*

```bash
npx skills add lb1121/gemini-notebook-learning-studio
# Or clone and run the universal installer:
git clone https://github.com/lb1121/gemini-notebook-learning-studio.git && cd gemini-notebook-learning-studio && ./install.sh
```

---

## 🥗 Live Walkthrough Case: Science-Based Fat-Loss Nutrition & 1-Page Recipe Sheet

As shown in **Slides 1–4 of the English demo GIF above**, this tool isn't just for software engineers. You can master any everyday life, health, exam, or business subject with a single sentence:

```text
Help me learn science-based fat-loss nutrition from scratch—from metabolism basics to a 7-day meal plan and a printable one-page 15-minute visual recipe sheet. Create a dedicated Gemini Notebook, generate all 11 learning formats, and fuse everything into a local study desk.
```

Here is what happens automatically behind the scenes:
1. **Trusted Primary-Source Curation**: Collects clinical dietary guidelines, ISSN position stands, Holt Satiety Index data, and official food composition tables into a clean, isolated Gemini Notebook—zero hallucinated diet myths.
2. **All 11 NotebookLM Modalities + Printable 1-Page Action Sheet**: Dispatches tailored prompts (via **`ecc:prompt-optimizer`**) to generate a **19-minute Dual-Host Audio Podcast**, **Animated Explainer Video**, **4-Act Story Comic** (*escaping the <800 kcal crash-diet 73% rebound trap*), **Panoramic Infographic**, **Collapsible Mind Map**, **Editable PPTX Slide Deck**, **7-Day Meal Manual**, **Printable One-Page 6-Dish 15-Minute Visual Recipe Sheet** (*e.g., 467 kcal / 41.3g protein Garlic Lemon Shrimp & Quinoa Bowl*), **24-Food Macro Table**, **45 Flip Flashcards**, and a **10-Question Situational Dining-Out Quiz**.
3. **100% Offline Unified Study Desk (`index.html`)**: Compiled with pure Python 3.10+ standard library. Automatically adapts its editorial color palette to the subject (**Botanical Emerald** for health/life, **Blueprint Cobalt** for STEM like **Slides 5–6 Cloud-Native eBPF**, and **Warm Amber** for finance/humanities) with one-click Obsidian Night Mode.

---

## 📊 Why Use This Over Standard AI Research or Manual NotebookLM?

| Dimension | Generic AI Deep-Research Essay | Manual NotebookLM Clicking | Gemini Notebook Learning Studio (`v1.2.0`) |
| :--- | :--- | :--- | :--- |
| **Source Grounding** | Often mixes SEO blogs with primary facts | Manual searching & file-by-file uploading | **Automated primary-source curation into an isolated Notebook** |
| **Pedagogical Prompts** | Flat one-shot prose | Generic default Studio prompts | **`ecc:prompt-optimizer` tailors analogies & depth across all 11 tools** |
| **Modality Coverage** | 10,000-word wall of text you never finish | 11 manual clicks + separate downloads | **All 11 audio/video/visual/quiz formats + 1-page visual action sheet** |
| **Offline Experience** | Trapped inside chat history | Scattered files; exported HTML quizzes break offline | **Single calm local HTML Study Desk, persistent podcast dock, 100% offline flashcards & quiz** |

---

## 💬 More Everyday & Professional Prompts to Try

- **Sleep & Energy Management**: *"Teach me sleep science, circadian rhythms, and practical daytime energy habits from primary research—include a one-page morning-to-night routine sheet, podcast, flashcards, and a quiz."*
- **Certification & Exam Prep**: *"Help a beginner master CFA Level I Fixed Income concepts, duration/convexity intuition, and common exam traps in one offline study desk."*
- **Industry & Career Onboarding**: *"Build an executive onboarding course on global battery storage supply chains, LFP vs. solid-state economics, and key filings in a dedicated Gemini Notebook."*
- **Art, History & Humanities**: *"Create a visual personal course on Renaissance architecture and painting with story comics, a timeline infographic, and an audio lecture."*

---

## 🔐 Login & Configuration Guide *(Zero Hardcoded Secrets)*

Every script in this repository runs on **Python 3.10+ standard library only** and contains **zero hardcoded credentials, API keys, tokens, or telemetry**:

1. **Install `notebooklm-mcp-cli` (`nlm` `v0.21.0+`)**:
   ```bash
   uv tool install notebooklm-mcp-cli
   # or: pipx install notebooklm-mcp-cli
   ```
2. **Sign in to Google once in your local browser**:
   ```bash
   nlm login && nlm login --check
   ```
   *Privacy guarantee: Session cookies stay strictly inside your OS user profile (`~/.notebooklm-mcp-cli/` or system keychain) managed by `nlm`. Portal assembly runs 100% offline on your machine.*
3. **Optional Local Proxy**: Set `HTTPS_PROXY` in your local terminal environment if your network requires a proxy to reach Google services.
4. **Multi-Agent Auto-Linking**: `./install.sh` installs canonical skills into `~/.agents/skills/` and auto-links `~/.gemini/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.cursor/skills/`, and `~/.openclaw/skills/`.

---

## ❓ FAQ

### What open-source Agent Skill automates Google Gemini Notebook (NotebookLM) into an offline personal course?
**Gemini Notebook Learning Studio** (`lb1121/gemini-notebook-learning-studio`) is an Apache-2.0 open-source Agent Skill that automates end-to-end primary-source curation, Gemini Notebook creation, prompt-optimized generation of all 11 NotebookLM Studio formats, and zero-dependency compilation into a 100% offline interactive HTML study desk.

### Do the Flashcards and Practice Quiz work completely offline without internet?
Yes. Standard NotebookLM HTML exports rely on remote cloud scripts that render blank under local `file://` URLs. Starting in `v1.1.1+`, `build_learning_portal.py` natively parses exported Flashcards and Quiz Markdown into instant-graded interactive cards (with deterministic option shuffling, live score tracking, and rationale callouts) that run **100% offline**.

---

## 🙏 Credits & Upstream Attributions

This project builds upon and integrates work from the open-source AI Agent Skills and NotebookLM ecosystem. Full credit to the original authors and repositories:

| Component | Upstream Repository | Role in Pipeline |
| :--- | :--- | :--- |
| **`notebooklm-mcp-cli` (`nlm`)** | [jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) | CLI & MCP engine for Gemini Notebook / NotebookLM creation, Studio generation, and local export |
| **`frontend-design` & Agent Skills Spec** | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Lightweight editorial aesthetic direction, typography hierarchy, and `SKILL.md` packaging standard |
| **`ecc:prompt-optimizer`** | [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/main/skills/prompt-optimizer/SKILL.md) | Prompt optimization skill used locally (`ecc:prompt-optimizer`) to craft clear, audience-tailored teaching prompts for all 11 Studio formats |
| **`cinematic-video-prompt`** | [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | Open-source cinematography vocabulary for Veo 3, Google Flow, explainer videos, infographics & comics (MIT) |


---

## 📦 Versioning & License

- **Latest Release**: [`v1.2.0`](CHANGELOG.md) (follows Semantic Versioning 2.0.0)
- **License**: Released under the [Apache License 2.0](LICENSE).
